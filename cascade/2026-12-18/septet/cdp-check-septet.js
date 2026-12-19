// CDP check + screenshots for septet-v0.1.html (no deps)
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const FILE = 'file://' + path.join(__dirname, 'septet-v0.1.html');
const SHOTS = path.join(__dirname, 'shots');
fs.mkdirSync(SHOTS, { recursive: true });
const CHROME = process.env.HOME + '/.cache/ms-playwright/chromium_headless_shell-1194/chrome-linux/headless_shell';

async function main() {
  const chrome = spawn(CHROME, ['--headless', '--disable-gpu', '--no-sandbox', '--remote-debugging-port=9335', '--user-data-dir=/tmp/septet-profile', 'about:blank'], { stdio: 'ignore' });
  const wait = ms => new Promise(r => setTimeout(r, ms));
  let wsUrl;
  for (let i = 0; i < 50; i++) {
    try {
      const r = await fetch('http://127.0.0.1:9335/json/list');
      const list = await r.json();
      if (list[0]) { wsUrl = list[0].webSocketDebuggerUrl; break; }
    } catch (e) {}
    await wait(200);
  }
  if (!wsUrl) { console.error('no CDP'); chrome.kill(); process.exit(1); }
  const ws = new WebSocket(wsUrl);
  await new Promise(r => ws.onopen = r);
  let id = 0; const pending = new Map(); const errors = [];
  ws.onmessage = ev => {
    const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.text || 'exception');
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text);
  };
  const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
  const evl = async expr => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails));
    return r.result.result.value;
  };
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');

  let pass = 0, fail = 0;
  const check = (name, ok) => { if (ok) { pass++; } else { fail++; console.log('FAIL:', name); } };

  async function run(label, w, h, shotTop, shotAlt) {
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 2, mobile: w < 600 });
    await send('Page.navigate', { url: 'about:blank' });
    await wait(250);
    await send('Page.navigate', { url: FILE });
    for (let i = 0; i < 40; i++) {
      if (await evl(`document.querySelectorAll('.panel').length===7`).catch(() => false)) break;
      await wait(250);
    }
    await wait(700);
    const shot = async name => {
      const r = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(SHOTS, name), Buffer.from(r.result.data, 'base64'));
    };
    await shot(shotTop);
    check(label + ' title', await evl(`document.title.includes('Septet')`));
    check(label + ' 7 panels', await evl(`document.querySelectorAll('.panel').length===7`));
    check(label + ' 5 themes', await evl(`document.querySelectorAll('[data-set-theme]').length===5`));
    check(label + ' canon strings', await evl(`['114','BARANOV','BOFFAF','MORGAN 14','IOTA','37'].every(s=>document.body.innerText.toUpperCase().includes(s))`));
    check(label + ' no overflow', await evl(`document.documentElement.scrollWidth<=window.innerWidth+1`));
    check(label + ' targets 48px', await evl(`[...document.querySelectorAll('button')].every(b=>b.getBoundingClientRect().height>=48)`));
    check(label + ' meter filled', await evl(`document.getElementById('groshyMeter').style.width==='100%'`));
    // switch every theme
    for (const t of ['hypmet','sev','metallic','jam','storeybrook']) {
      await evl(`document.querySelector('[data-set-theme="${t}"]').click()`);
      await wait(120);
      check(label + ' theme ' + t, await evl(`document.body.getAttribute('data-theme')==='${t}'`));
    }
    await evl(`document.querySelector('[data-set-theme="metallic"]').click()`);
    await wait(300);
    await shot(shotAlt);
    // solo a panel
    await evl(`document.querySelectorAll('.panel')[3].click()`);
    await wait(200);
    check(label + ' solo highlights', await evl(`document.querySelectorAll('.panel')[3].classList.contains('playing')`));
    check(label + ' solo caption', await evl(`document.getElementById('nowPlaying').innerText.includes('Sherman')`));
    // play all, then rest
    await evl(`document.getElementById('playAll').click()`);
    await wait(400);
    check(label + ' play starts', await evl(`document.getElementById('playAll').innerText.includes('Rest')`));
    await evl(`document.getElementById('playAll').click()`);
    await wait(200);
    check(label + ' play rests', await evl(`document.getElementById('playAll').innerText.includes('Play the septet')`));
  }

  await run('phone', 412, 915, 'septet-phone-top.png', 'septet-phone-metallic.png');
  await run('desktop', 1280, 900, 'septet-desktop-top.png', 'septet-desktop-metallic.png');
  check('zero JS errors', errors.length === 0);
  if (errors.length) console.log('ERRORS:', errors);
  console.log(`CDP ${pass}/${pass + fail}`);
  ws.close(); chrome.kill();
  process.exit(fail ? 1 : 0);
}
main().catch(e => { console.error(e); process.exit(1); });
