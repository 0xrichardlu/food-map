// ego-browser: Xiaohongshu top notes for a city. Writes scripts/out/xhs-<city>.json
const ROOT = "/Users/richard/Projects/food-map/scripts";
const CITY = "__CITY__", KW = "__KW__";
const fs = await import("node:fs/promises");
const NAME = "food map xhs __WORKER__";
const entry = (await listTaskSpaces()).find((s) => s.name === NAME);
const task = entry ? (entry.ownership === "user" ? await claimTaskSpace(NAME) : await useTaskSpace(NAME)) : await createTaskSpace(NAME);
const page = task.page("p1");
const out = [];
for (const kw of KW.split(",")) {
  await page.goto("https://www.xiaohongshu.com/search_result?keyword=" + encodeURIComponent(kw) + "&source=web_search_result_notes", { timeout: 30000 }).catch(() => {});
  await page.waitForFunction(() => document.querySelectorAll("section.note-item").length > 5, undefined, { timeout: 15000 }).catch(() => {});
  const res = await page.evaluate(async () => {
    const links = [...new Set([...document.querySelectorAll("section.note-item a")].map((a) => a.href).filter((h) => /search_result\/.+xsec_token/.test(h)))].slice(0, 16);
    const o = [];
    for (const h of links) {
      try {
        const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 8000);
        const html = await fetch(h, { signal: ctl.signal, credentials: "include" }).then((r) => r.text()); clearTimeout(t);
        const m = html.match(/window.__INITIAL_STATE__=(.+?)<\/script>/s); if (!m) continue;
        const st = new Function("const undefined=null; return (" + m[1] + ")")();
        const map = st.note.noteDetailMap; const n = map[Object.keys(map)[0]].note;
        o.push({ title: n.title, desc: (n.desc || "").slice(0, 1200), likes: n.interactInfo?.likedCount });
      } catch (e) {}
    }
    return { n: document.querySelectorAll("section.note-item").length, login: !!document.querySelector(".login-container"), notes: o };
  });
  console.log(kw, "items", res.n, "login-wall", res.login, "notes", res.notes.length);
  out.push(...res.notes.map((x) => ({ ...x, kw })));
}
await fs.writeFile(`${ROOT}/out/xhs-${CITY}.json`, JSON.stringify(out, null, 1));
await task.finish({ keep: [] });
