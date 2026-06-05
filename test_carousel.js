const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();

  page.on('pageerror', error => {
    console.log('Page Error:', error.message);
  });

  await page.goto('file://' + process.cwd() + '/index.html');
  await page.click('.carousel-next');

  await browser.close();
})();
