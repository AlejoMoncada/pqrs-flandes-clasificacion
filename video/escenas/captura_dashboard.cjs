// Graba el dashboard real mientras se escriben dos solicitudes inventadas (solo lectura del archivo).
// Uso: node captura_dashboard.cjs   → assets/dash/{a,b}NN.jpg e info.json
const fs = require('fs'), path = require('path'), os = require('os'), { execSync } = require('child_process');
const busca = c => execSync(c, { shell: '/bin/bash' }).toString().trim().split('\n')[0];
const pp = require(busca('ls -d ~/.npm/_npx/*/node_modules/puppeteer-core')), chrome = busca('ls -d ~/.cache/hyperframes/chrome/chrome-headless-shell/*/*/chrome-headless-shell');
(async () => {
  const b = await pp.launch({ executablePath: chrome, headless: true }), p = await b.newPage(), sal = path.join(__dirname, 'assets/dash');
  for (const f of fs.readdirSync(sal)) fs.unlinkSync(path.join(sal, f));
  await p.setOfflineMode(true); await p.setViewport({ width: 1240, height: 700, deviceScaleFactor: 3 });
  await p.goto('file://' + path.resolve(__dirname, '../../dashboard/dashboard.html')); await new Promise(r => setTimeout(r, 1500));
  const textos = await p.evaluate(() => [EJ[1][1], EJ[4][1]]), info = {};
  for (const [k, t] of [['a', textos[0]], ['b', textos[1]]]) {
    let n = 0; const largos = []; for (let i = 0; i < t.length; i += 3) largos.push(i); largos.push(t.length);
    for (const l of largos) {
      await p.evaluate(s => { const e = document.getElementById('t'); e.value = s; e.focus(); e.dispatchEvent(new Event('input', { bubbles: true })); window.scrollTo(0, 0); }, t.slice(0, l));
      await p.screenshot({ path: path.join(sal, k + String(n++).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 88 });
    }
    info[k] = { n, texto: t, salida: await p.evaluate(() => document.getElementById('ver').innerText), cajas: await p.evaluate(() => Object.fromEntries(['t', 'ver', 'prob', 'pal'].map(i => { const r = document.getElementById(i).getBoundingClientRect(); return [i, [r.x, r.y, r.width, r.height]]; }))) };
  }
  fs.writeFileSync(path.join(sal, 'info.json'), JSON.stringify(info, null, 1)); console.log(JSON.stringify(info)); await b.close();
})();
