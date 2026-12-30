// Run with Node, Playwright and Chromium. All responses are synthetic.
const {chromium} = require(process.env.PLAYWRIGHT || 'playwright');
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const {createHash} = require('node:crypto');

const key = '4b'.repeat(16);
const text = '# @one\r\n\r\nSource: https://x.com/one/status/10\r\n\r\n' +
  '### T1 @one (One)\r\n\r\n- ID: `10`\r\n- URL: https://x.com/one/status/10\r\n\r\nHello <img src=x onerror=alert(1)>\r\n' +
  '> **Quoted reply chain 1**\r\n> #### Q1 @two (Two)\r\n>\r\n> - ID: `11`\r\n>\r\n> Nested 🐟 [source](https://example.org/post)\r\n' +
  '### T2 @three (Three)\r\n\r\n- ID: `12`\r\n\r\nConclusion\r\n' +
  '## Quoted post by @four (Four)\r\n\r\n- ID: `13`\r\n\r\n> Text\r\n';
const digest = createHash('sha256').update(text).digest('hex');
const row = key + '\tcaptures/x.com/一次讨论--' + key.slice(0,16) + '.md\t' + digest + '\n';
const start = 'https://example.org/epistemic-radar/';
const query = '?tsv=captures/lookup-4b.tsv';
const dir = join(__dirname,'../tools/reader');

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME});
  try {
    const page = await browser.newPage({viewport:{width:375,height:730}});
    const faults = [];
    let corrupt = false;
    page.on('pageerror', e => faults.push(e.message));
    await page.route('**/*', route => {
      const url = new URL(route.request().url());
      const path = url.pathname.slice('/epistemic-radar/'.length);
      const source = {'':'index.html','reader.css':'reader.css','reader.js':'reader.js'};
      if (url.origin === 'https://example.org' && Object.hasOwn(source,path))
        return route.fulfill({path:join(dir,source[path])});
      if (['catalog.tsv','captures/lookup-4b.tsv'].includes(path))
        return route.fulfill({body:row});
      if (path === 'threads/'+key+'.md') return route.fulfill({body:text+(corrupt?'!':'')});
      faults.push(url.href);
      return route.abort();
    });
    const app = readFileSync(join(dir,'index.html'),'utf8');
    assert.ok(app.includes('reader.js'));
    page.setDefaultTimeout(4000);
    await page.goto(start+query+'&key='+key);
    await page.locator('#tweet-11').waitFor();
    const count = () => page.locator('details.post[open]').count();
    assert.equal(await count(),4);
    assert.ok((await page.locator('#tweet-13 .body').textContent()).includes('> Text'));
    assert.ok((await page.locator('#tweet-11').innerText()).includes('Nested 🐟'));
    assert.equal(await page.locator('img').count(),0);
    assert.equal(await page.locator('.relation').count(),1);
    assert.equal(await page.locator('#tweet-11 .body a').getAttribute('href'),'https://example.org/post');
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),375);
    await page.locator('[data-mode="main"]').click();
    assert.equal(await count(),2);
    assert.equal(await page.locator('#tweet-13[open]').count(),0);
    await page.locator('[data-mode="outline"]').click();
    assert.equal(await count(),0);
    await page.locator('#tweet-10 > summary').click();
    assert.equal(await count(),1);
    await page.locator('#tweet-11 > summary').click();
    assert.equal(await count(),2);
    await page.locator('[data-mode="outline"]').click();
    await page.evaluate(()=>{location.hash='tweet-11';});
    await page.locator('#tweet-11[open]').waitFor();
    assert.equal(await count(),2);
    await page.locator('[data-mode="full"]').click();
    assert.equal(await count(),4);
    await page.evaluate(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:v=>window.copied=v}}));
    await page.locator('#copy').click();
    assert.equal(await page.evaluate(()=>window.copied),text);
    await page.goto(start+query);
    await page.getByText('一次讨论',{exact:true}).click();
    await page.locator('#tweet-12').waitFor();
    await page.goto(start+'?tsv=https://evil.invalid/lookup-4b.tsv');
    await page.locator('[role=alert]').waitFor();
    corrupt = true;
    await page.goto(start+query+'&key='+key);
    await page.locator('[role=alert]').waitFor();
    assert.equal(await count(),0);
    assert.deepEqual(faults,[]);
    console.log('Reader browser checks passed');
  } finally { await browser.close(); }
})().catch(e=>{console.error(e); process.exitCode=1;});
