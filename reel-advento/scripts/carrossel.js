// Renderiza o carrossel: para cada porta, 4 telas 1080x1350 (4:5) em PNG 2x.
// Uso: node scripts/carrossel.js carrossel/portas.html carrossel/render [primeira] [última]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, outDir, a = '1', b = '10'] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  for (let p = Number(a); p <= Number(b); p++) {
    for (let s = 1; s <= 4; s++) {
      await page.goto('file://' + path.resolve(html) + `?p=${p}&s=${s}`);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(120);
      const nome = `porta-${String(p).padStart(2, '0')}-${s}.png`;
      await page.screenshot({ path: path.join(outDir, nome), clip: { x: 0, y: 0, width: 1080, height: 1350 } });
    }
    console.log('porta', p, 'ok');
  }
  await browser.close();
})();
