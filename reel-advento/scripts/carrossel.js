// Renderiza as telas do carrossel (1080x1350, 4:5) em PNG 2x.  Uso: node scripts/carrossel.js carrossel/porta-01.html carrossel/porta-01 [n_telas]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, outBase, n = '4'] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  for (let i = 1; i <= Number(n); i++) {
    await page.goto('file://' + path.resolve(html) + '?s=' + i);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: `${outBase}-${String(i).padStart(2, '0')}.png`, clip: { x: 0, y: 0, width: 1080, height: 1350 } });
  }
  await browser.close();
})();
