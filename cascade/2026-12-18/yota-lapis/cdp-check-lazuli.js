/* Lazuli v0.1 proof: headless Chromium via CDP, phone + desktop. */
const { spawn } = require("child_process");
const fs = require("fs");
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const CHROME = process.env.HOME + "/.cache/ms-playwright/chromium_headless_shell-1194/chrome-linux/headless_shell";
const DIR = process.env.HOME + "/workspace/yota-lapis/";
const FILE = "file://" + DIR + "lazuli-jesus-sitting-v0.1.html";
const SHOTS = DIR + "shots/";
fs.mkdirSync(SHOTS, { recursive: true });
let pass = 0, fail = 0;
function check(label, cond) { if (cond) { pass++; console.log("  PASS " + label); } else { fail++; console.log("  FAIL " + label); } }

async function runAt(width, height, label, port) {
  const proc = spawn(CHROME, ["--no-sandbox", "--disable-gpu", "--mute-audio", "--hide-scrollbars",
    "--remote-debugging-port=" + port,
    "--user-data-dir=" + DIR + "cdp-profile-lazuli-" + label,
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
  check("title", (await ev("document.title")).includes("Lazuli"));
  check("kit stamp", await ev("document.body.innerHTML.includes('Storeybrook v1.1.0')"));
  check("kit components present", await ev("!!document.querySelector('.sb-chip') && !!document.querySelector('.sb-balloon') && !!document.querySelector('.sb-btn')"));
  check("6 moments", (await ev("document.querySelectorAll('.mom').length")) === 6);
  check("4 scene hotspots", (await ev("document.querySelectorAll('.hot').length")) === 4);
  check("no horizontal overflow", await ev("document.documentElement.scrollWidth <= innerWidth + 1"));
  check("targets >=44px", await ev("[...document.querySelectorAll('button')].every(b=>b.getBoundingClientRect().height>=44)"));
  await shot("lazuli-" + label + "-top.png");
  /* moment 1 via list */
  await ev("document.querySelectorAll('.mom')[0].click()");
  await sleep(200);
  check("arrival line", (await ev("document.getElementById('balloon').textContent")).includes("sitting down"));
  /* hotspot: the stone */
  await ev("document.querySelectorAll('.hot')[1].dispatchEvent(new MouseEvent('click',{bubbles:true}))");
  check("stone line", (await ev("document.getElementById('balloon').textContent")).includes("night sky"));
  check("earlier moment marked done", await ev("document.querySelectorAll('.mom')[0].classList.contains('done')"));
  /* next button advances */
  await ev("document.getElementById('nextBtn').click()");
  check("next advances to lamp", (await ev("document.getElementById('balloon').textContent")).includes("lamp"));
  /* keyboard on hotspot */
  await ev("document.querySelectorAll('.hot')[3].dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}))");
  check("keyboard Yota line", (await ev("document.getElementById('balloon').textContent")).includes("clipboard down"));
  /* mute toggle */
  await ev("document.getElementById('muteBtn').click()");
  check("mute on", await ev("document.getElementById('muteBtn').textContent==='Unmute'"));
  await ev("document.getElementById('muteBtn').click()");
  check("mute off", await ev("document.getElementById('muteBtn').textContent==='Mute'"));
  /* sit a while: veil on, tap early exit */
  await ev("document.getElementById('sitBtn').click()");
  await sleep(150);
  check("sit veil on", await ev("document.getElementById('sitveil').classList.contains('on')"));
  await shot("lazuli-" + label + "-sitting.png");
  await ev("document.getElementById('sitveil').click()");
  check("sit veil early exit", await ev("!document.getElementById('sitveil').classList.contains('on')"));
  /* look switch */
  await ev("document.querySelector('[data-look=knight]').click()");
  await sleep(200);
  check("knight look", await ev("document.documentElement.dataset.theme==='knight'"));
  await shot("lazuli-" + label + "-knight.png");
  check("zero JS errors", errs.length === 0);
  if (errs.length) console.log("  ERRORS:", errs.join(" | "));
  ws.close(); proc.kill("SIGKILL");
}
(async () => {
  await runAt(412, 915, "phone", 9411);
  await runAt(1280, 900, "desktop", 9412);
  console.log(`\n${pass}/${pass + fail} checks passed`);
  process.exit(fail ? 1 : 0);
})();
