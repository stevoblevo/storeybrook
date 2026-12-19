// CDP check + screenshots for morgan-14-table-read-v0.1.html (no deps; uses raw CDP over ws via node --experimental-websocket if available, else fetch /json)
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const FILE = 'file://' + path.join(__dirname, 'morgan-14-table-read-v0.1.html');
const SHOTS = path.join(__dirname, 'shots');
fs.mkdirSync(SHOTS, { recursive: true });
const CHROME = process.env.HOME + '/.cache/ms-playwright/chromium_headless_shell-1194/chrome-linux/headless_shell';

async function main() {
  const chrome = spawn(CHROME, ['--headless', '--disable-gpu', '--no-sandbox', '--remote-debugging-port=9333', '--user-data-dir=/tmp/m14-profile', 'about:blank'], { stdio: 'ignore' });
  const wait = ms => new Promise(r => setTimeout(r, ms));
  let wsUrl;
  for (let i = 0; i < 50; i++) {
    try {
      const r = await fetch('http://127.0.0.1:9333/json/list');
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

  async function run(label, w, h, shotTop, shotSpeak) {
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 2, mobile: w < 600 });
    await send('Page.navigate', { url: 'about:blank' });
    await wait(300);
    await send('Page.navigate', { url: FILE });
    for (let i = 0; i < 40; i++) {
      if (await evl(`document.querySelectorAll('.lineBtn').length===24`).catch(() => false)) break;
      await wait(250);
    }
    await wait(400);
    const shot = async name => {
      const r = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(SHOTS, name), Buffer.from(r.result.data, 'base64'));
    };
    await shot(shotTop);
    check(label + ' title', await evl(`document.title.includes('Morgan 14')`));
    check(label + ' 24 lines', await evl(`document.querySelectorAll('.lineBtn').length===24`));
    check(label + ' 6 seats', await evl(`document.querySelectorAll('.seat').length===6`));
    check(label + ' no external refs', await evl(`![...document.querySelectorAll('[src],[href]')].some(e=>/^(https?:)?\\/\\//.test(e.getAttribute('src')||e.getAttribute('href')||''))`));
    check(label + ' no h-overflow', await evl(`document.documentElement.scrollWidth<=innerWidth+1`));
    check(label + ' targets>=48', await evl(`[...document.querySelectorAll('button')].every(b=>b.getBoundingClientRect().height>=47)`));
    check(label + ' canon strings', await evl(`['LL12','SHELBY COBRAS','Four foot eight','Polyurethane','San Diego'].every(s=>document.body.innerText.includes(s))`));
    // tap a line
    await evl(`document.querySelectorAll('.lineBtn')[4].click()`);
    await wait(150);
    check(label + ' line tap balloon', await evl(`document.getElementById('balloonLine').textContent.includes('Life extension')`));
    check(label + ' speaker halo', await evl(`document.querySelector('.seat.speaking').dataset.seat==='morgan'`));
    check(label + ' count 5/24', await evl(`document.getElementById('count').textContent==='5 / 24'`));
    await shot(shotSpeak);
    // tap a seat (cobra)
    await evl(`document.querySelector('[data-seat="cobra"]').dispatchEvent(new MouseEvent('click',{bubbles:true}))`);
    await wait(150);
    check(label + ' seat tap cobra', await evl(`document.querySelector('.seat.speaking').dataset.seat==='cobra'`));
    // read auto-advance (mute first to avoid headless speech weirdness)
    await evl(`document.getElementById('muteBtn').click()`);
    await evl(`document.getElementById('readBtn').click()`);
    await wait(3400);
    const advanced = await evl(`parseInt(document.getElementById('count').textContent)>7`);
    check(label + ' read advances', advanced);
    // touch script pauses
    await evl(`document.getElementById('script').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))`);
    await wait(100);
    check(label + ' touch pauses', await evl(`document.getElementById('readBtn').textContent.includes('Read')`));
    // prev/next
    const before = await evl(`parseInt(document.getElementById('count').textContent)`);
    await evl(`document.getElementById('nextBtn').click()`);
    check(label + ' next', await evl(`parseInt(document.getElementById('count').textContent)===${before}+1`));
    await evl(`document.getElementById('prevBtn').click()`);
    check(label + ' prev', await evl(`parseInt(document.getElementById('count').textContent)===${before}`));
    check(label + ' meter moves', await evl(`parseFloat(document.getElementById('meterFill').style.width)>0`));
  }

  await run('phone', 412, 915, 'morgan14-phone-top.png', 'morgan14-phone-speaking.png');
  await run('desktop', 1280, 900, 'morgan14-desktop-top.png', 'morgan14-desktop-speaking.png');
  check('zero JS errors', errors.length === 0);
  if (errors.length) console.log('errors:', errors);
  console.log(`RESULT ${pass}/${pass + fail} passed`);
  ws.close(); chrome.kill();
  process.exit(fail ? 1 : 0);
}
main().catch(e => { console.error(e); process.exit(1); });
