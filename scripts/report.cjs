// Run with playwright-core and Chrome against a static preview or production.
const { chromium } = require('playwright-core');
const assert = require('node:assert/strict');
(async () => {
  const browser = await chromium.launch({channel:'chrome'});
  try {
    const page = await browser.newPage({baseURL:process.argv[2] || 'http://localhost:8129', permissions:['clipboard-read','clipboard-write']});
    page.setDefaultTimeout(8000);
    for (const slug of ['codex-cli-basics','claude-code-basics']) {
      for (const lang of ['zh','en']) {
        await page.goto(`/${lang}/tutorials/${slug}/#challenge`);
        const test = (await (await page.request.get(`/agents/${slug}.${lang}.json`)).json()).challenge.localTest;
        await page.locator('#challenge summary').click();
        assert.deepEqual(await page.locator('#challenge code').allTextContents(), [test.source,test.command]);
        assert.equal(await page.locator('#challenge input:checked').count(),0);
      }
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
