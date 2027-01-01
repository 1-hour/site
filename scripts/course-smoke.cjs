const assert = require('node:assert/strict');
const {chromium} = require('playwright-core');
(async()=>{
  const browser=await chromium.launch({channel:'chrome'});
  try {
    for(const width of [390,1440]) {
      const page=await browser.newPage({baseURL:process.argv[2],viewport:{width,height:900}});
      page.setDefaultTimeout(6000);
      for(const lang of ['zh','en']) for(const slug of ['opencode-basics','agent-skills-basics','mcp-server-basics','ai-agent-development','cloudflare-workers','git-basics','claude-code-basics','codex-cli-basics']) {
        assert.equal((await page.goto(`/${lang}/tutorials/${slug}/#challenge`)).status(),200);
        const test=(await (await page.request.get(`/agents/${slug}.${lang}.json`)).json()).challenge.localTest;
        await page.locator('#challenge summary').click();
        assert.deepEqual(await page.locator('#challenge code').allTextContents(),[test.source,test.command]);
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        console.log(width,lang,slug);
      }
    }
  } finally {await browser.close()}
})();
