// Confere, palavra a palavra, se a legenda mostra cada palavra falada durante a sua janela de fala.
// Uso: node legenda.js <pasta do motor> <porta do servidor local>
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const dir = process.argv[2], port = process.argv[3];
  const words = JSON.parse(fs.readFileSync(dir + '/assets/transcript.json')).words;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(`http://127.0.0.1:${port}/index.html`); await p.waitForTimeout(2500);
  const res = [];
  for (const w of words) {
    const seen = await p.evaluate(({ a, e, txt }) => {
      const tl = window.__timelines.vsl; const norm = (s) => s.toLowerCase().replace(/[.,;:!?]/g, '');
      let any = false, splitAll = true;
      for (let t = a + 0.08; t <= Math.max(e, a + 0.5) + 0.25; t += 0.05) {
        tl.seek(t, false);
        const h = document.querySelector('#cap > div'); if (!h) return 'semcap';
        const fr = document.querySelector('#frame').getBoundingClientRect();
        if (fr.width >= 1080 * 0.95) splitAll = false;
        if (getComputedStyle(h).opacity !== '1') continue;
        for (const el of h.querySelectorAll('.mcap')) {
          if (getComputedStyle(el).opacity === '1' && [...el.querySelectorAll('span')].some((s) => norm(s.textContent) === norm(txt) && +getComputedStyle(s).opacity > 0.5)) { any = true; break; }
        }
        if (any) break;
      }
      return any ? 'ok' : (splitAll ? 'split' : 'COMIDA');
    }, { a: w.start, e: w.end, txt: w.text });
    res.push([w.start.toFixed(2), w.text, seen]);
  }
  for (const r of res) if (r[2] !== 'ok') console.log(r.join(' · '));
  await b.close();
})();
