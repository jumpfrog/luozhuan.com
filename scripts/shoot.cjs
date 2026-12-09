const { chromium } = require("playwright");

(async () => {
  const [url, out, scrollY = "0", width = "1440", height = "1000"] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: Number(width), height: Number(height) },
    deviceScaleFactor: 1,
  });
  await page.goto(url, { waitUntil: "networkidle" });
  const target = Number(scrollY);
  await page.evaluate(async (y) => {
    for (let pos = 0; pos <= y; pos += 500) {
      window.scrollTo(0, pos);
      await new Promise((resolve) => setTimeout(resolve, 45));
    }
    window.scrollTo(0, y);
  }, target);
  await page.waitForTimeout(700);
  await page.screenshot({ path: out, fullPage: false });
  await browser.close();
})();
