/* Groshy v0.1 proof: headless Chromium via CDP, phone + desktop. */
const { spawn } = require("child_process");
const fs = require("fs");
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const CHROME = process.env.HOME + "/.cache/ms-playwright/chromium_headless_shell-1194/chrome-linux/headless_shell";
const DIR = process.env.HOME + "/workspace/groshy/";
const FILE = "file://" + DIR + "groshy-v0.1.html";
const SHOTS = DIR + "shots/";
fs.mkdirSync(SHOTS, { recursive: true });
let pass = 0, fail = 0;
function check(label, cond) { if (cond) { pass++; console.log("  PASS " + label); } else { fail++; console.log("  FAIL " + label); } }

async function runAt(width, height, label, port) {
  const proc = spawn(CHROME, ["--no-sandbox", "--disable-gpu", "--mute-audio", "--hide-scrollbars",
    "--remote-debugging-port=" + port,
    "--user-data-dir=" + DIR + "cdp-profile-groshy-" + label,
    `--window-size=${width},${height}`, "about:blank"], { stdio: "ignore" });
  let wsUrl = null;
  for (let i = 0; i < 60; i++) { await sleep(200);
    try { const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const page = list.find((t) => t.type === "page");
      if (page) { wsUrl = page.webSocketDebuggerUrl; break; } } catch (e) {} }
  if (!wsUrl) { console.log("NO WS " + label); proc.kill("SIGKILL"); process.exit(2); }
  const ws = new WebSocket(wsUrl);
  let id = 0; const pending = new Map(); const errs = [];
  ws.onmessage = (ev) => { const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { const p = pending.get(m.id); pending.delete(m.id);
      m.error ? p.rej(new Error(JSON.stringify(m.error))) : p.res(m.result); }
    else if (m.method === "Runtime.exceptionThrown") errs.push("EXC " + JSON.stringify(m.params.exceptionDetails).slice(0, 300));
    else if (m.method === "Runtime.consoleAPICalled" && m.params.type === "error") errs.push("CONSOLE " + JSON.stringify(m.params.args).slice(0, 200)); };
  const send = (method, params) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej });
    ws.send(JSON.stringify({ id: i, method, params: params || {} })); });
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  await send("Page.enable"); await send("Runtime.enable");
  const ev = async (expr) => (await send("Runtime.evaluate", { expression: expr, returnByValue: true })).result.value;
  const shot = async (name) => { const r = await send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(SHOTS + name, Buffer.from(r.data, "base64")); };

  await send("Page.navigate", { url: FILE });
  await sleep(900);
  console.log(label + " " + width + "x" + height);
  check("title GROSHY", (await ev("document.title")).includes("GROSHY"));
  check("Cyrillic ГРОШІ present", await ev("document.body.textContent.includes('ГРОШІ')"));
  check("jersey 17 present", await ev("[...document.querySelectorAll('.jnum')].some(e=>e.textContent.trim()==='17')"));
  check("Dmytro Baranov #27 present", await ev("document.body.textContent.includes('DMYTRO BARANOV') && [...document.querySelectorAll('.jnum')].some(e=>e.textContent.trim()==='27')"));
  check("Bipa Basket Odessa credited", await ev("document.body.textContent.includes('Bipa Basket Odessa')"));
  check("rating scale 114 + more than 14", await ev("document.body.textContent.includes('114') && document.body.textContent.includes('More than 14')"));
  check("Dean Smith + Tiger Woods canon", await ev("document.body.textContent.includes(\"Dean Smith\") && document.body.textContent.includes('Tiger Woods of basketball')"));
  check("Odessa TX landman clerk canon", await ev("document.body.textContent.includes('Odessa, Texas') && document.body.textContent.includes('landman') && document.body.textContent.includes('CLERK COUNTER')"));
  check("no external refs", await ev("![...document.querySelectorAll('link,script[src],img')].length && !document.documentElement.innerHTML.match(/https?:\\/\\//)"));
  check("no horizontal overflow", await ev("document.documentElement.scrollWidth <= innerWidth + 1"));
  check("buttons >=48px tall", await ev("[...document.querySelectorAll('button')].every(b=>b.getBoundingClientRect().height>=48)"));
  await shot("groshy-" + label + "-top.png");
  /* start game */
  await ev("document.getElementById('shootBtn').scrollIntoView()");
  await ev("document.getElementById('shootBtn').click()");
  await sleep(400);
  check("tip-off starts clock", parseFloat(await ev("document.getElementById('clockVal').textContent")) < 30);
  check("shoot button armed", (await ev("document.getElementById('shootBtn').textContent")).includes("SHOOT"));
  /* fire several shots */
  for (let i = 0; i < 6; i++) { await ev("document.getElementById('shootBtn').click()"); await sleep(850); }
  const makes = await ev("document.getElementById('makesVal').textContent");
  check("shots registered (" + makes + ")", parseInt(makes.split("/")[1]) >= 5);
  const score = parseInt(await ev("document.getElementById('scoreVal').textContent"));
  check("score in Groshy >= 0 (" + score + ")", score >= 0);
  check("rating number mirrors score", parseInt(await ev("document.getElementById('ratingNum').textContent")) === score);
  await shot("groshy-" + label + "-game.png");
  /* keyboard space shoots */
  const before = parseInt((await ev("document.getElementById('makesVal').textContent")).split("/")[1]);
  await send("Input.dispatchKeyEvent", { type: "keyDown", key: " ", code: "Space", windowsVirtualKeyCode: 32 });
  await send("Input.dispatchKeyEvent", { type: "keyUp", key: " ", code: "Space", windowsVirtualKeyCode: 32 });
  await sleep(850);
  const after = parseInt((await ev("document.getElementById('makesVal').textContent")).split("/")[1]);
  check("spacebar shoots (" + before + "->" + after + ")", after > before);
  /* reset */
  await ev("document.getElementById('resetBtn').click()");
  await sleep(200);
  check("reset clears score+clock", (await ev("document.getElementById('scoreVal').textContent")) === "0" &&
        (await ev("document.getElementById('clockVal').textContent")) === "30.0");
  check("zero JS errors", errs.length === 0);
  if (errs.length) console.log("    " + errs.join("\n    "));
  ws.close(); proc.kill("SIGKILL");
}

(async () => {
  await runAt(412, 915, "phone", 9331);
  await runAt(1280, 900, "desktop", 9332);
  console.log("\n" + pass + "/" + (pass + fail) + " checks passed");
  process.exit(fail ? 1 : 0);
})();
