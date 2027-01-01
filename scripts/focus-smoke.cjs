const {chromium}=require('playwright-core');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({channel:'chrome'});
 try {
 for(const width of [390,1440]) for(const lang of ['zh','en']) {
  const page=await browser.newPage({viewport:{width,height:900}});
  page.setDefaultTimeout(5000);
  await page.goto(`${process.argv[2]}/${lang}/tutorials/git-basics/`);
  const start=page.getByTestId('focus-start'), bar=page.getByTestId('focus-bar');
  await start.click();
  await bar.getByText(/暂停|Pause/).click();
  const paused=await bar.getByRole('timer').innerText();
  await page.reload();
  assert.equal(await bar.getByRole('timer').innerText(),paused);
  await bar.getByText(/继续|Resume/).click();
  await bar.getByText(/暂停|Pause/).waitFor();
  await bar.getByText(/退出|Exit/).click();
  await start.waitFor();
  await page.close(); console.log(width,lang,'OK');
 }
 } finally {await browser.close()}
})();
