// Run via scripts/dishes.sh <worker> <city> [city...]. Executed by `ego-browser nodejs`.
// For every shop in src/data/cities/<city>.json, opens its Google Maps place page and collects
//   popular: dishes Google marks "Popular" in the Menu tab highlights
//   other:   further highlight dishes (used only when there are few popular ones)
//   quotes:  the review-summary quotes on the overview
// Writes scripts/out/<city>-dishes.json  { shopId: {popular[], other[], quotes[]} }  (resumable)
const ROOT = "/Users/richard/Projects/food-map";
const CITIES = "__CITIES__".split(" ");
const NAME = "food map __WORKER__";
const fs = await import("node:fs/promises");
const entry = (await listTaskSpaces()).find((s) => s.name === NAME);
if (entry && entry.ownership === "agentDelegatedToUser") throw new Error("with the user: stop");
const task = entry ? (entry.ownership === "user" ? await claimTaskSpace(NAME) : await useTaskSpace(NAME)) : await createTaskSpace(NAME);
const page = task.page("p1");
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

for (const city of CITIES) {
  const OUT = `${ROOT}/scripts/out/${city}-dishes.json`;
  let out = {}; try { out = JSON.parse(await fs.readFile(OUT, "utf8")); } catch {}
  const shops = JSON.parse(await fs.readFile(`${ROOT}/src/data/cities/${city}.json`, "utf8")).shops;
  let n = 0;
  for (const s of shops) {
    if (out[s.id]) continue;
    try {
      const q = `${s.name} ${s.address || ""}`.trim();
      await page.goto("https://www.google.com/maps/search/" + encodeURIComponent(q) + "?hl=en", { timeout: 30000 }).catch(() => {});
      await page.waitForFunction(() => document.querySelector('[role=feed] a.hfpxzc') || document.querySelector('h1.DUwDvf'), undefined, { timeout: 15000 }).catch(() => {});
      if (await page.evaluate(() => !document.querySelector('h1.DUwDvf') && !!document.querySelector('[role=feed] a.hfpxzc'))) {
        await page.evaluate(() => document.querySelector('[role=feed] a.hfpxzc').click());
        await page.waitForFunction(() => document.querySelector('h1.DUwDvf'), undefined, { timeout: 10000 }).catch(() => {});
      }
      await page.waitForFunction(() => /Review summary|Menu & highlights/.test([...document.querySelectorAll('[role=main]')].pop()?.innerText || ''), undefined, { timeout: 6000 }).catch(() => {});
      const ov = await page.evaluate(() => {
        const t = [...document.querySelectorAll('[role=main]')].pop()?.innerText || '';
        const i = t.indexOf('Review summary'), j = t.indexOf('Write a review', i);
        const seg = i >= 0 ? t.slice(i, j > i ? j : i + 1500) : '';
        const quotes = [...seg.matchAll(/"([^\n]{15,240})/g)].map((m) => m[1].replace(/"\s*$/, '').trim());
        const hasMenu = [...document.querySelectorAll('[role=tab]')].some((b) => (b.innerText || '').trim() === 'Menu');
        return { name: document.querySelector('h1.DUwDvf')?.innerText || null, quotes, hasMenu };
      });
      let popular = [], other = [];
      if (ov.hasMenu) {
        await page.click("loc=role:tab[name='Menu']").catch(() => {});
        await page.waitForFunction(() => /\nHighlights\n/.test([...document.querySelectorAll('[role=main]')].pop()?.innerText || ''), undefined, { timeout: 5000 }).catch(() => {});
        ({ popular, other } = await page.evaluate(() => {
          const t = [...document.querySelectorAll('[role=main]')].pop()?.innerText || '';
          const i = t.indexOf('\nHighlights\n');
          if (i < 0) return { popular: [], other: [] };
          const lines = t.slice(i + 12).split('\n');
          const popular = [], other = [];
          for (let k = 0; k < lines.length; k++) {
            const l = lines[k].trim();
            if (!l) break;
            if (l === 'Popular') { const d = (lines[k + 1] || '').trim(); if (d) popular.push(d); k++; } else other.push(l);
          }
          return { popular: popular.slice(0, 10), other: other.slice(0, 8) };
        }));
      }
      out[s.id] = { gname: ov.name, popular, other, quotes: ov.quotes.slice(0, 3) };
      console.log(city, s.id, '|', ov.name, '|', popular.join(' · '), '|', other.slice(0, 3).join(' · '), '|', ov.quotes.length);
    } catch (e) {
      console.log(city, s.id, 'ERR', String(e).slice(0, 120));
      if (/with the user/i.test(String(e))) { await fs.writeFile(OUT, JSON.stringify(out, null, 1)); throw e; }
    }
    if (++n % 5 === 0) await fs.writeFile(OUT, JSON.stringify(out, null, 1));
    await sleep(800);
  }
  await fs.writeFile(OUT, JSON.stringify(out, null, 1));
  console.log("CITY DONE", city);
}
