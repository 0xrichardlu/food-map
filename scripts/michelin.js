// Run via scripts/michelin.sh <cityId>. Reads the MICHELIN Guide city page(s) and writes scripts/out/<city>-michelin.json
// [{name, level, meta, lat, lng}] — only restaurants within (radius + 2 km) of the city centre ("und Umgebung" pages include nearby towns).
const ROOT = "/Users/richard/Projects/food-map/scripts";
const CITY = "__CITY__", SLUGS = __SLUGS__, CENTER = __CENTER__;
const fs = await import("node:fs/promises");
const LEVEL = { THREE_STARS: "米其林三星 2026", TWO_STARS: "米其林二星 2026", ONE_STAR: "米其林一星 2026", BIB_GOURMAND: "米其林必比登 2026", "": "米其林推荐 2026" };
const NAME = "food map __WORKER__";
const entry = (await listTaskSpaces()).find((s) => s.name === NAME);
const task = !entry ? await createTaskSpace(NAME) : entry.ownership === "user" ? await claimTaskSpace(NAME) : entry.ownership === "agentDelegatedToUser" ? await takeOverTaskSpace(NAME) : await useTaskSpace(NAME);
const page = task.page("p1");
const km = (a, b, c, d) => 6371 * Math.hypot((a - c) * Math.PI / 180, (b - d) * Math.PI / 180 * Math.cos(a * Math.PI / 180));
let all = [];
for (let attempt = 0; attempt < 3; attempt++) {
if (attempt) { console.log("no distinctions in", all.length, "cards, retry", attempt); all = []; await new Promise((r) => setTimeout(r, 20000)); }
for (const slug of SLUGS) {
  for (let p = 1; p <= 12; p++) {
    await page.goto(`https://guide.michelin.com/de/de/${slug}/restaurants${p > 1 ? "/page/" + p : ""}`, { timeout: 30000 }).catch(() => {});
    await page.waitForFunction(() => document.querySelector(".js-restaurant__list_item, .search-results__count"), undefined, { timeout: 15000 }).catch(() => {});
    const r = await page.evaluate(() => {
      if (/Leider gibt es keine/.test(document.body.innerText)) return null;
      return [...document.querySelectorAll(".card__menu.js-restaurant__list_item:not(.js-restaurants__empty_new_restaurants)")].map((c) => {
        const d = c.querySelector(".js-note-restaurant")?.dataset || {};
        const sc = [...c.querySelectorAll(".card__menu-footer--score")].map((x) => x.innerText.trim());
        return { name: d.restaurantName || c.querySelector("h3")?.innerText.trim(), dist: d.dtmDistinction || "", meta: sc[1] || "", town: sc[0] || "", lat: +c.dataset.lat, lng: +c.dataset.lng };
      });
    });
    if (!r || !r.length) break;
    all.push(...r);
    const more = await page.evaluate(() => { const m = (document.querySelector(".search-results__count, .js-restaurant__stats")?.innerText || "").match(/(\d+)-(\d+) von (\d+)/); return m ? +m[2] < +m[3] : false; });
    if (!more) break;
  }
  if (all.length) break;
}
if (!all.length || all.some((x) => x.dist)) break;
}
// the page sometimes says "1 star" / "bib" instead of ONE_STAR / BIB_GOURMAND
const norm = (d) => { const t = (d || "").toLowerCase(); return /three|3 star/.test(t) ? "THREE_STARS" : /two|2 star/.test(t) ? "TWO_STARS" : /one|1 star/.test(t) ? "ONE_STAR" : /bib/.test(t) ? "BIB_GOURMAND" : ""; };
const seen = new Set();
const out = all.filter((x) => x.name && !seen.has(x.name) && seen.add(x.name) && km(x.lat, x.lng, CENTER[0], CENTER[1]) <= CENTER[2] + 2)
  .map((x) => ({ name: x.name, level: LEVEL[norm(x.dist)] || LEVEL[""], meta: x.meta, lat: x.lat, lng: x.lng }));
await fs.writeFile(`${ROOT}/out/${CITY}-michelin.json`, JSON.stringify(out, null, 1));
console.log(CITY, "michelin raw", all.length, "kept", out.length, JSON.stringify(out.reduce((a, x) => (a[x.level] = (a[x.level] || 0) + 1, a), {})));
