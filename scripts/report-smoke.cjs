const assert = require('node:assert/strict');
const {chromium} = require('playwright-core');
(async()=>{
 const browser=await chromium.launch({channel:'chrome'});
 try {
 for(const width of [390,1440]) for(const locale of ['zh','en']) {
  const page=await browser.newPage({viewport:{width,height:900},permissions:['clipboard-read','clipboard-write']});
  page.setDefaultTimeout(6000);
  await page.goto(`${process.argv[2]}/${locale}/`);
  const report=page.locator('#report');
  await report.locator('summary').click();
  const copy=report.getByText(/复制分享文案|Copy share text/);
  await copy.click();
  await report.getByText(/分享文案已复制|Share text copied/).waitFor();
  assert.match(await page.evaluate(()=>navigator.clipboard.readText()),/自评|self-assessment/);
  const counts=()=>page.evaluate(()=>Object.keys(sessionStorage).filter(k=>k.startsWith('1hour:local-counts')));
  assert.deepEqual(await counts(),[]);
  await report.getByRole('checkbox').check();
  const [file]=await Promise.all([page.waitForEvent('download'),report.getByText(/PNG/).click()]);
  assert.equal(require('fs').readFileSync(await file.path()).toString('ascii',1,4),'PNG');
  assert((await counts()).includes('1hour:local-counts:card_requested'));
  await report.getByRole('checkbox').uncheck();
  assert.deepEqual(await counts(),[]);
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  console.log(locale,width,'OK'); await page.close();
 }
 } finally {await browser.close()}
})();
