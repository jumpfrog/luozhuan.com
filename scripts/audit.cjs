const { chromium } = require("playwright");
const fs = require("fs");

(async () => {
  const base = process.argv[2] || "http://127.0.0.1:4173";
  const sitemap = fs.readFileSync("dist/sitemap.xml", "utf8");
  const routes = [
    ...new Set(
      [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)]
        .map((match) => match[1].replace("https://luozhuan.com", ""))
        .concat("/404.html")
    ),
  ];

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  const problems = [];

  for (const route of routes) {
    const errors = [];
    const failures = [];
    const badResponses = [];
    const onConsole = (message) => {
      if (message.type() === "error") errors.push(message.text());
    };
    const onPageError = (error) => errors.push(error.message);
    const onFailed = (request) => {
      if (!request.url().startsWith("data:")) failures.push(request.url());
    };
    const onResponse = (response) => {
      if (response.status() >= 400) {
        badResponses.push(`${response.status()} ${response.url()}`);
      }
    };
    page.on("console", onConsole);
    page.on("pageerror", onPageError);
    page.on("requestfailed", onFailed);
    page.on("response", onResponse);
    const response = await page.goto(base + route, {
      waitUntil: "domcontentloaded",
      timeout: 30000,
    });
    await page.evaluate(() => {
      for (const image of document.images) image.loading = "eager";
    });
    await page.waitForLoadState("networkidle");
    await page
      .waitForFunction(() => [...document.images].every((image) => image.complete), null, {
        timeout: 15000,
      })
      .catch(() => {});
    if (!response || response.status() >= 400) {
      problems.push(`${route} status ${response ? response.status() : "none"}`);
    }
    const data = await page.evaluate(() => {
      const broken = [...document.images]
        .filter((image) => !image.complete || image.naturalWidth === 0)
        .map((image) => image.currentSrc || image.src);
      const h1s = [...document.querySelectorAll("h1")].map((el) => el.textContent.trim());
      const overflow =
        document.documentElement.scrollWidth - document.documentElement.clientWidth;
      const wide = [...document.querySelectorAll("body *")]
        .filter((el) => {
          const rect = el.getBoundingClientRect();
          return rect.width > 0 && rect.right > window.innerWidth + 2;
        })
        .slice(0, 5)
        .map((el) => `${el.tagName}.${el.className}`);
      return {
        broken,
        h1s,
        overflow,
        wide,
        title: document.title,
        description: document.querySelector('meta[name="description"]')?.content || "",
        fonts: document.fonts.status,
      };
    });
    if (data.broken.length) problems.push(`${route} broken images: ${data.broken.join(", ")}`);
    if (data.h1s.length !== 1) problems.push(`${route} h1 count ${data.h1s.length}: ${data.h1s.join(" | ")}`);
    if (data.overflow > 2) problems.push(`${route} horizontal overflow ${data.overflow}px: ${data.wide.join(", ")}`);
    if (!data.description) problems.push(`${route} missing meta description`);
    if (errors.length) problems.push(`${route} console: ${errors.join(" | ")}`);
    if (failures.length) problems.push(`${route} failed requests: ${failures.join(", ")}`);
    if (badResponses.length) problems.push(`${route} HTTP errors: ${badResponses.join(", ")}`);
    page.off("console", onConsole);
    page.off("pageerror", onPageError);
    page.off("requestfailed", onFailed);
    page.off("response", onResponse);
  }

  const mobile = await browser.newPage({
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 1,
  });
  await mobile.goto(`${base}/`, { waitUntil: "networkidle" });
  const closedNav = await mobile.evaluate(() => ({
    expanded: document.querySelector(".nav-toggle")?.getAttribute("aria-expanded"),
    openVisible: Boolean(document.querySelector(".nav-toggle__open")?.getClientRects().length),
    closeVisible: Boolean(document.querySelector(".nav-toggle__close")?.getClientRects().length),
    navVisible: Boolean(document.querySelector("#primary-nav")?.getClientRects().length),
  }));
  if (
    closedNav.expanded !== "false" ||
    !closedNav.openVisible ||
    closedNav.closeVisible ||
    closedNav.navVisible
  ) {
    problems.push(`mobile nav initial state: ${JSON.stringify(closedNav)}`);
  }
  await mobile.click(".nav-toggle");
  const openNav = await mobile.evaluate(() => ({
    expanded: document.querySelector(".nav-toggle")?.getAttribute("aria-expanded"),
    openVisible: Boolean(document.querySelector(".nav-toggle__open")?.getClientRects().length),
    closeVisible: Boolean(document.querySelector(".nav-toggle__close")?.getClientRects().length),
    navVisible: Boolean(document.querySelector("#primary-nav")?.getClientRects().length),
  }));
  if (
    openNav.expanded !== "true" ||
    openNav.openVisible ||
    !openNav.closeVisible ||
    !openNav.navVisible
  ) {
    problems.push(`mobile nav open state: ${JSON.stringify(openNav)}`);
  }
  const overlayStacking = await mobile.evaluate(() => {
    const centre = (element) => {
      const rect = element.getBoundingClientRect();
      return document.elementFromPoint(
        rect.left + rect.width / 2,
        rect.top + rect.height / 2
      );
    };
    const toggle = document.querySelector(".nav-toggle");
    const firstLink = document.querySelector("#primary-nav a");
    return {
      toggleReachable: Boolean(toggle && centre(toggle)?.closest(".nav-toggle")),
      firstLinkReachable: Boolean(firstLink && centre(firstLink)?.closest("a") === firstLink),
    };
  });
  if (!overlayStacking.toggleReachable || !overlayStacking.firstLinkReachable) {
    problems.push(`mobile nav stacking: ${JSON.stringify(overlayStacking)}`);
  }
  let closedAgain = null;
  try {
    await mobile.click(".nav-toggle", { timeout: 5000 });
    closedAgain = await mobile.getAttribute(".nav-toggle", "aria-expanded");
  } catch {
    problems.push("mobile close button is covered by the menu overlay");
  }
  if (closedAgain !== "false") problems.push(`mobile close button failed: ${closedAgain}`);
  await mobile.evaluate(() => {
    const toggle = document.querySelector(".nav-toggle");
    if (toggle?.getAttribute("aria-expanded") !== "true") toggle?.click();
  });
  await mobile.keyboard.press("Escape");
  const escapedNav = await mobile.evaluate(
    () => document.querySelector(".nav-toggle")?.getAttribute("aria-expanded")
  );
  if (escapedNav !== "false") problems.push(`mobile nav did not close on Escape: ${escapedNav}`);
  const focusReturned = await mobile.evaluate(
    () => document.activeElement === document.querySelector(".nav-toggle")
  );
  if (!focusReturned) problems.push("mobile menu did not return focus to the toggle");

  for (const route of ["/", "/crafts/embroidery/", "/regions/"]) {
    await mobile.goto(base + route, { waitUntil: "networkidle" });
    const mobileLayout = await mobile.evaluate(() => {
      const overflow =
        document.documentElement.scrollWidth - document.documentElement.clientWidth;
      const wide = [...document.querySelectorAll("body *")]
        .filter((element) => {
          const rect = element.getBoundingClientRect();
          return rect.width > 0 && rect.right > window.innerWidth + 2;
        })
        .slice(0, 5)
        .map((element) => `${element.tagName}.${element.className}`);
      return { overflow, wide };
    });
    if (mobileLayout.overflow > 2) {
      problems.push(
        `${route} mobile overflow ${mobileLayout.overflow}px: ${mobileLayout.wide.join(", ")}`
      );
    }
  }

  const search = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await search.goto(`${base}/search/?q=embroidery`, { waitUntil: "networkidle" });
  const searchResultCount = await search
    .locator("#search-results .search-result")
    .count()
    .catch(() => 0);
  if (searchResultCount === 0) problems.push("search returned no results for embroidery");

  console.log(problems.length ? problems.join("\n") : `AUDIT OK: ${routes.length} routes`);
  await browser.close();
})();
