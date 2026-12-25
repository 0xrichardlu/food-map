// Run via scripts/list.sh <cityId> "<City name for search>". Collects Google Maps search-result lists per category.
// Writes scripts/out/<city>-list.json  { cat: [{name, rating, count, href, lat, lng, text}] }
const ROOT = "/Users/richard/Projects/food-map/scripts";
const CITY = "__CITY__", CNAME = "__CNAME__", COUNTRY = "__COUNTRY__";
const fs = await import("node:fs/promises");
const OUT = `${ROOT}/out/${CITY}-list.json`;
let out = {}; try { out = JSON.parse(await fs.readFile(OUT, "utf8")); } catch {}
const CATS = {
  german: ["Brauhaus", "traditionelles deutsches Restaurant"],
  chinese: ["chinesisches Restaurant", "Hot Pot", "Dim Sum"],
  japanese: ["japanisches Restaurant Ramen Sushi", "koreanisches Restaurant", "vietnamesisches Restaurant", "thailändisches Restaurant"],
  world: ["italienisches Restaurant Pizza", "Burger", "libanesisch syrisch Restaurant", "indisches Restaurant", "spanisch Tapas"],
  cafe: ["Specialty Coffee Café", "Bäckerei Konditorei", "Brunch Frühstück", "Eiscafé"],
  bar: ["Cocktailbar", "Weinbar", "Craft Beer Bar"],
  // round 2
  german2: ["Biergarten", "Schnitzel Restaurant", "regionale Küche Gasthaus"],
  chinese2: ["Sichuan Restaurant", "Nudeln chinesisch", "Taiwanesisch Bubble Tea"],
  japanese2: ["Izakaya", "Udon Donburi", "Korean BBQ", "Indonesisch Malaysisch"],
  world2: ["türkisches Restaurant", "griechisches Restaurant", "persisches afghanisches Restaurant", "mexikanisches Restaurant", "Steakhouse", "Fischrestaurant Meeresfrüchte", "veganes Restaurant", "Döner", "französisches Bistro", "portugiesisch", "äthiopisch afrikanisch"],
  cafe2: ["Frühstückscafé", "Patisserie Torten", "Rösterei Kaffee"],
  bar2: ["Rooftop Bar", "Speakeasy", "Gin Bar Whisky Bar"],
};
if (COUNTRY === "FR") {  // France: French/English terms, local cuisine first
  for (const k of Object.keys(CATS)) delete CATS[k];
  Object.assign(CATS, {
    french: ["bistrot", "brasserie", "traditional French restaurant"],
    chinese: ["Chinese restaurant", "Hot Pot", "Dim Sum"],
    japanese: ["Japanese restaurant ramen sushi", "Korean restaurant", "Vietnamese restaurant", "Thai restaurant"],
    world: ["Italian restaurant pizza", "burger", "Lebanese restaurant", "Indian restaurant", "seafood restaurant"],
    cafe: ["boulangerie", "pâtisserie", "specialty coffee", "brunch", "glacier"],
    bar: ["cave à vin wine bar", "cocktail bar"],
    french2: ["bouillon", "crêperie", ({ nice: "socca cuisine niçoise", lyon: "bouchon lyonnais", strasbourg: "winstub alsacienne", colmar: "winstub alsacienne", bordeaux: "bar à vin bordelais", lille: "estaminet", toulouse: "cassoulet", annecy: "fondue savoyarde", dijon: "cuisine bourguignonne", reims: "bar à champagne", biarritz: "pintxos", nantes: "crêperie bretonne galette", rennes: "galette saucisse crêperie", saintmalo: "fruits de mer huîtres", montpellier: "cuisine languedocienne", carcassonne: "cassoulet", tours: "cuisine tourangelle", chamonix: "fondue savoyarde", antibes: "cuisine niçoise" })[CITY] || "cuisine provençale", "néo-bistrot"],
    chinese2: ["Sichuan restaurant", "Chinese noodles", "bubble tea"],
    japanese2: ["izakaya", "udon", "Korean BBQ", "Cambodian Laotian restaurant"],
    world2: ["Moroccan couscous", "Greek restaurant", "Mexican restaurant", "steakhouse", "vegan restaurant", "Spanish tapas", "Italian trattoria", "Middle Eastern restaurant", "Peruvian restaurant", "African restaurant"],
    cafe2: ["chocolatier", "salon de thé", "coffee roaster"],
    bar2: ["rooftop bar", "speakeasy", "craft beer bar"],
  });
}
// big cities: extra district-scoped searches so results aren't all from the centre
const DISTRICTS = {
  berlin: ["Kreuzberg", "Neukölln", "Prenzlauer Berg", "Friedrichshain", "Mitte", "Charlottenburg", "Schöneberg", "Wedding"],
  hamburg: ["Schanzenviertel", "St. Pauli", "Ottensen", "Eimsbüttel", "St. Georg", "HafenCity", "Winterhude"],
  paris: ["Le Marais", "Saint-Germain-des-Prés", "Montmartre", "Belleville", "Bastille", "Canal Saint-Martin", "Batignolles", "Quartier Latin", "Chinatown 13e", "SoPi Pigalle", "Oberkampf"],
  lyon: ["Vieux Lyon", "Croix-Rousse", "Presqu'île", "Part-Dieu"],
  muenchen: ["Maxvorstadt", "Glockenbachviertel", "Schwabing", "Haidhausen", "Westend", "Altstadt", "Neuhausen"],
}[CITY] || [];
for (const d of DISTRICTS) { if (CATS.french2) CATS.french2.push(`bistrot ${d}`); CATS.world2.push(`Restaurant ${d}`); CATS.cafe2.push(`Café ${d}`); CATS.bar2.push(`Bar ${d}`); }
const NAME = "food map __WORKER__";
const entry = (await listTaskSpaces()).find((s) => s.name === NAME);
const task = entry ? (entry.ownership === "user" ? await claimTaskSpace(NAME) : await useTaskSpace(NAME)) : await createTaskSpace(NAME);
const page = task.page("p1");
for (const [cat, qs] of Object.entries(CATS)) for (const q of qs) {
  const key = `${cat}|${q}`; if (out[key]?.length) continue;
  try {
  await page.goto("https://www.google.com/maps/search/" + encodeURIComponent(`${q} ${CNAME}`) + "?hl=en", { timeout: 30000 }).catch(() => {});
  await page.waitForFunction(() => document.querySelector('[role=feed] a.hfpxzc'), undefined, { timeout: 15000 }).catch(() => {});
  for (let i = 0; i < 4; i++) {
    await page.evaluate(() => { const f = document.querySelector('[role=feed]'); if (f) f.scrollTop = f.scrollHeight; });
    await page.waitForFunction((n) => document.querySelectorAll('[role=feed] a.hfpxzc').length > n, (i + 1) * 7, { timeout: 4000 }).catch(() => {});
  }
  const items = await page.evaluate(() => [...document.querySelectorAll('[role=feed] a.hfpxzc')].map((a) => {
    const t = a.parentElement.innerText.replace(/\s+/g, ' ');
    const r = t.match(/(\d\.\d)\(([\d,]+)\)/) || t.match(/(\d\.\d) ?\(([\d,]+)\)/);
    const m = a.href.match(/!3d(-?[\d.]+)!4d(-?[\d.]+)/);
    return { name: a.getAttribute('aria-label'), rating: r ? +r[1] : null, count: r ? +r[2].replace(/,/g, '') : null, href: a.href.split('?')[0], lat: m ? +m[1] : null, lng: m ? +m[2] : null, sponsored: /Sponsored/.test(t), closed: /Permanently closed|Temporarily closed/.test(t), text: t.slice(0, 200) };
  }));
  out[key] = items;
  await fs.writeFile(OUT, JSON.stringify(out, null, 1));
  console.log(key, items.length);
  } catch (e) { console.log("skip", key, String(e).slice(0, 80)); if (/user/i.test(String(e))) throw e; continue; }
}
