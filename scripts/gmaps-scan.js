// Run via scripts/scan.sh <city>. Executed by `ego-browser nodejs` (Node + ego browser API).
// Reads scripts/queries/<city>.json  { id: "search query", ... }
// Writes scripts/out/<city>.json     { id: {name, rating, count, address, lat, lng, closed, price, summary, topics[]} }
const ROOT = "/Users/richard/Projects/food-map/scripts";
const CITY = "__CITY__";
const fs = await import("node:fs/promises");
const OUT = `${ROOT}/out/${CITY}.json`;
let out = {}; try { out = JSON.parse(await fs.readFile(OUT, "utf8")); } catch {}
const Q = JSON.parse(await fs.readFile(`${ROOT}/queries/${CITY}.json`, "utf8"));
const NAME = "food map __WORKER__";
const entry = (await listTaskSpaces()).find((s) => s.name === NAME);
const task = entry ? (entry.ownership === "user" ? await claimTaskSpace(NAME) : await useTaskSpace(NAME)) : await createTaskSpace(NAME);
const page = task.page("p1");
// Michelin entries first, so a partial scan still has them
for (const [id, q] of Object.entries(Q).sort((a, b) => (b[0].startsWith("m-") ? 1 : 0) - (a[0].startsWith("m-") ? 1 : 0))) {
  if (out[id]?.rating) continue;
  try {
    await page.goto(q.startsWith("http") ? q + (q.includes("?") ? "&" : "?") + "hl=en" : "https://www.google.com/maps/search/" + encodeURIComponent(q) + "?hl=en", { timeout: 30000 }).catch(() => {});
    await page.waitForFunction(() => document.querySelector('[role=feed] a.hfpxzc') || document.querySelector('h1.DUwDvf'), undefined, { timeout: 15000 }).catch(() => {});
    const isList = await page.evaluate(() => !!document.querySelector('[role=feed] a.hfpxzc') && !document.querySelector('h1.DUwDvf'));
    if (isList) {
      await page.evaluate(() => document.querySelector('[role=feed] a.hfpxzc').click());
      await page.waitForFunction(() => document.querySelector('h1.DUwDvf'), undefined, { timeout: 10000 }).catch(() => {});
    }
    await page.waitForFunction(() => /!3d-?\d/.test(location.href) || /@\d+\.\d+,\d+\.\d+/.test(location.href), undefined, { timeout: 8000 }).catch(() => {});
    const r = await page.evaluate(() => {
      const main = [...document.querySelectorAll('[role=main]')].pop();
      const t = (main?.innerText || '').replace(/\s+/g, ' ');
      const rating = t.match(/(\d(?:\.\d)?) \(([\d,]+)\)/);
      const h = location.href;
      const m = h.match(/!3d(-?[\d.]+)!4d(-?[\d.]+)/) || h.match(/@(-?[\d.]+),(-?[\d.]+)/);
      return {
        name: document.querySelector('h1.DUwDvf')?.innerText || null,
        rating: rating ? +rating[1] : null, count: rating ? +rating[2].replace(/,/g, '') : null,
        address: (document.querySelector('button[data-item-id=address]')?.getAttribute('aria-label') || '').replace(/^Address:\s*/, '').trim() || null,
        lat: m ? +m[1] : null, lng: m ? +m[2] : null,
        closed: (/Permanently closed|Temporarily closed/.exec(t) || [null])[0],
        price: (t.match(/€[\d–+]+/) || [null])[0],
        kind: document.querySelector('button[jsaction*="category"]')?.innerText || null,
        summary: t.slice(0, 300),
      };
    });
    await page.click("loc=role:tab[name*='Reviews']").catch(() => {});
    await page.waitForFunction(() => document.querySelectorAll('div[role=radiogroup] button').length > 2, undefined, { timeout: 6000 }).catch(() => {});
    r.topics = await page.evaluate(() => [...document.querySelectorAll('div[role=radiogroup] button')].map((b) => b.getAttribute('aria-label') || '').filter((x) => /mentioned/.test(x)).map((x) => x.replace(/, mentioned in (\d+) reviews?/, ' ($1)')).slice(0, 10));
    out[id] = r;
    console.log(id, '|', r.name, '|', r.rating, r.count, r.closed || '', '|', r.kind, '|', r.address, '|', r.lat, r.lng, '|', r.topics.join(', '));
  } catch (e) { console.log(id, 'ERR', e.message.slice(0, 120)); }
  await fs.writeFile(OUT, JSON.stringify(out, null, 1));
}
