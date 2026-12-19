// CDP click-through for rapp-v0.2.html — phone + desktop, screenshots included.
const {spawn} = require('child_process');
const fs = require('fs');
const SHELL = process.env.HOME + '/.cache/ms-playwright/chromium_headless_shell-1194/chrome-linux/headless_shell';
const PAGE = 'file://' + process.env.HOME + '/workspace/rapp-advance/rapp-v0.2.html';
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function main() {
  const proc = spawn(SHELL, ['--remote-debugging-port=9333', '--no-sandbox', '--disable-gpu', 'about:blank'], {stdio: 'ignore'});
  let targets;
  for (let i = 0; i < 50; i++) {
    try { targets = await (await fetch('http://127.0.0.1:9333/json/list')).json(); break; }
    catch { await sleep(200); }
  }
  const ws = new WebSocket(targets[0].webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  let id = 0; const pending = new Map(); const errors = [];
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.text);
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text);
  };
  const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({id: i, method, params})); });
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
  const ev = async expr => {
    const r = await send('Runtime.evaluate', {expression: expr, returnByValue: true, awaitPromise: true});
    if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails));
    return r.result.result.value;
  };
  const shot = async name => {
    const r = await send('Page.captureScreenshot', {format: 'png'});
    fs.writeFileSync(process.env.HOME + '/workspace/rapp-advance/shots/' + name, Buffer.from(r.result.data, 'base64'));
  };

  let pass = 0, fail = 0;
  const check = (name, ok) => { ok ? pass++ : fail++; console.log((ok ? 'PASS' : 'FAIL') + ' ' + name); };

  for (const [label, w, h] of [['phone', 412, 915], ['desktop', 1280, 900]]) {
    await send('Emulation.setDeviceMetricsOverride', {width: w, height: h, deviceScaleFactor: 1, mobile: label === 'phone'});
    await send('Page.navigate', {url: PAGE});
    await sleep(700);
    check(label + ' title RAPP', await ev(`document.title.includes('RAPP')`));
    check(label + ' hero svg drawn', await ev(`!!document.querySelector('#hero svg')`));
    check(label + ' art svg drawn', await ev(`!!document.querySelector('#art svg')`));
    check(label + ' no external refs', await ev(`![...document.querySelectorAll('img,link,script[src]')].length`));
    check(label + ' no h-overflow', await ev(`document.documentElement.scrollWidth <= innerWidth + 1`));
    check(label + ' targets >=48px', await ev(`[...document.querySelectorAll('button,.go')].every(b=>{const r=b.getBoundingClientRect();return r.height>=47.5||r.width===0})`));
    await shot('rapp-' + label + '-top.png');
    // surface + palette switching
    await ev(`document.querySelector('[data-form="1"]').click()`);
    check(label + ' keyboard form', await ev(`document.querySelector('[data-form="1"]').getAttribute('aria-pressed')==='true' && document.getElementById('save').textContent.includes('keyboard')`));
    await ev(`document.querySelector('[data-form="3"]').click()`);
    check(label + ' sleeve form', await ev(`document.getElementById('save').textContent.includes('sleeve')`));
    await ev(`document.querySelector('[data-color="3"]').click()`);
    check(label + ' metallic palette', await ev(`document.querySelector('#art svg').getAttribute('aria-label').includes('metallic')`));
    // point it: pointer drag on art moves feather (hash changes)
    const before = await ev(`location.hash`);
    await ev(`(()=>{const a=document.getElementById('art'),r=a.getBoundingClientRect();
      const o={bubbles:true,pointerId:1,clientX:r.left+r.width*.8,clientY:r.top+r.height*.25};
      a.dispatchEvent(new PointerEvent('pointerdown',o));a.dispatchEvent(new PointerEvent('pointerup',o));})()`);
    check(label + ' point-it moves feather', await ev(`location.hash`) !== before);
    // sliders
    await ev(`(()=>{const s=document.getElementById('scale');s.value=140;s.dispatchEvent(new Event('input',{bubbles:true}))})()`);
    check(label + ' scale slider', await ev(`location.hash.split('.')[5]==='140'`));
    // shuffle
    const seedBefore = await ev(`location.hash.split('.')[2]`);
    await ev(`document.getElementById('shuffle').click()`);
    check(label + ' shuffle seed', await ev(`location.hash.split('.')[2]`) !== seedBefore);
    // close the set: add all four
    for (let f = 0; f < 4; f++) await ev(`document.querySelector('[data-form="${f}"]').click();document.getElementById('addtoset').click()`);
    check(label + ' set closed 4/4', await ev(`[...document.querySelectorAll('.slot')].every(s=>s.dataset.done==='true')`));
    // print sheet builds (stub window.print)
    await ev(`window.print=()=>{window.__printed=true};document.getElementById('printbtn').click()`);
    check(label + ' print sheet built', await ev(`window.__printed && document.querySelectorAll('#printsheet .ps-art').length===4 && document.querySelector('#printsheet').textContent.includes('10')`));
    // keyboard shortcut
    await ev(`document.dispatchEvent(new KeyboardEvent('keydown',{key:'2',bubbles:true}))`);
    check(label + ' key 2 = keyboard', await ev(`document.querySelector('[data-form="1"]').getAttribute('aria-pressed')==='true'`));
    await ev(`window.scrollTo(0,document.getElementById('work').offsetTop)`);
    await sleep(300);
    await shot('rapp-' + label + '-work.png');
  }
  check('zero JS errors', errors.length === 0);
  if (errors.length) console.log('ERRORS:', errors);
  console.log(`\n${pass}/${pass + fail} checks passed`);
  ws.close(); proc.kill();
  process.exit(fail ? 1 : 0);
}
main().catch(e => { console.error(e); process.exit(1); });
