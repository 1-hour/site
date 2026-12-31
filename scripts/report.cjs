// Run with playwright-core and Chrome against a static preview or production.
const { chromium } = require('playwright-core');
const assert = require('node:assert/strict');
(async () => {
  const browser = await chromium.launch({channel:'chrome'});
  try {
    const page = await browser.newPage({baseURL:process.argv[2] || 'http://localhost:8129', permissions:['clipboard-read','clipboard-write']});
    page.setDefaultTimeout(8000);
    for (const slug of ['codex-cli-basics','claude-code-basics']) {
      await page.goto(`/en/tutorials/${slug}/#challenge`);
      await page.locator('#challenge input').first().check();
    }
    for (const locale of ['zh','en']) {
      await page.goto(`/${locale}/`);
      const report = page.locator('#report');
      await report.locator('summary').click();
      assert.match(await report.locator('summary').innerText(), /2\//);
      await report.locator('button').click();
      const text = await report.locator('textarea').inputValue();
      assert.equal(await page.evaluate(()=>navigator.clipboard.readText()), text);
      assert.match(text,locale==='zh'?/不是实测/:/not tested/);
      await report.locator('a').first().click();
      await page.locator('#challenge input:checked').first().waitFor();
      console.log(text);
    }
  } finally { await browser.close(); }
})();
