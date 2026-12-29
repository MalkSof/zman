// Takes the pictures of the app the site shows (site/img), from the demo in
// docs/demo, whose data is made up. Needs Playwright and, to write WebP, a
// browser that can encode it (Chromium does).
//
//     node scripts/site_shots.js
const fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const root = path.join(__dirname, ".."), out = path.join(root, "site", "img");

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const encoder = await browser.newPage();
  const save = async (name, png) => {
    const url = await encoder.evaluate(async (data) => {
      const image = new Image();
      image.src = "data:image/png;base64," + data;
      await image.decode();
      const canvas = Object.assign(document.createElement("canvas"), { width: image.width, height: image.height });
      canvas.getContext("2d").drawImage(image, 0, 0);
      return [canvas.toDataURL("image/webp", 0.86), image.width, image.height];
    }, png.toString("base64"));
    fs.writeFileSync(path.join(out, name + ".webp"), Buffer.from(url[0].split(",")[1], "base64"));
    console.log(name, url[1], url[2]);
  };
  const open = async (file, width, css) => {
    const page = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 2, colorScheme: "light" });
    await page.goto("file://" + path.join(root, "docs", "demo", file) + "?lang=es");
    await page.addStyleTag({ content: css });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(600);
    return page;
  };
  // The day, without the goals, which have their own picture.
  const noGoals = "#goals-card, main > *:has(#goals-body) { display: none !important; }";
  const day = await open("index.html", 1200, noGoals);
  const chart = await day.locator("#chart-card").boundingBox();
  await save("panel", await day.screenshot({ clip: { x: 0, y: 0, width: 1200, height: chart.y + chart.height + 20 } }));
  // Narrower, so that the text is still readable at half the width of a page.
  const narrow = await open("index.html", 760, noGoals);
  await save("clientes", await narrow.locator("#clients-card").screenshot());
  await save("actividad", await narrow.locator("#chart-card").screenshot());
  const goals = await open("metas.html", 680, ".metas-intro { display: none !important; }");
  await save("metas", await goals.screenshot({ clip: { x: 0, y: 0, width: 680, height: 532 }, fullPage: true }));
  const work = await goals.evaluate(() => [...document.querySelectorAll("h2, h3")].find((h) => h.textContent === "Metas de trabajo").getBoundingClientRect().top + scrollY);
  const own = await goals.evaluate(() => [...document.querySelectorAll("h2, h3")].find((h) => h.textContent === "Metas personales").getBoundingClientRect().top + scrollY);
  await save("semaforo", await goals.screenshot({ clip: { x: 0, y: work - 14, width: 680, height: own - work - 10 }, fullPage: true }));
  await browser.close();
})();
