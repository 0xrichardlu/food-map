# 美食地图 Food Map

全屏美食地图：鼠标滚轮 / 双指缩放，点标记查看店铺卡片（必点菜、谷歌评分快照、小红书口碑、导航）。

## 美食搜索
顶栏搜索框只在当前选中的国家里搜菜名、店名、城市（换国家就换搜索范围）：
- 同义词在 `src/synonyms.js` 里，一组里任意一个词都能搜到整组。比如“饺子”能搜到 gyoza、pierogi、Maultaschen，“牛排”能搜到 steak、bistecca、entrecôte。
- 4 个字母以内的拉丁词只按整词匹配，所以 pho 不会匹配 phone。
- 打字时下拉显示建议：美食、菜名、城市、本地必吃和店名。回车后进入搜索模式：
  - 范围可以选全国、当前城市或我附近（5 公里内）；
  - 可以只看米其林，可以按价位筛选；
  - 可以按相关度、评分或评论数排序。
- 搜索词里的城市名或大区名（如“维也纳 牛排”“巴伐利亚 猪肘”“Graz schnitzel”）当作区域筛选，不当文字去匹配；只认完整的地名，较长的地名先匹配，所以“柏林”不会命中“都柏林”。
- 匹配和打分逻辑在 `src/search.js`：店名 > 招牌菜 > 菜单 > 菜系，再加评分、评论数和米其林。
- 分享链接：`#it/search=拉面`（国家代码 + 搜索词）。
- 测试：`node scripts/cdp-search.mjs <临时目录>`（需要先运行 vite preview --port 4719）。

## 开发
```bash
npm install
npm run dev      # 本地预览
npm run build    # 输出到 dist/
```
推送到 `main` 后由 `.github/workflows/deploy.yml` 自动部署到 GitHub Pages。

## 加一座城市
1. 新建 `src/data/cities/<city-id>.json`（格式照 `duesseldorf.json`）
2. 在 `src/data/cities/index.json` 里加一行 `{ "id", "name", "nameEn", "count" }`

店铺字段：`id, name, nameZh, category (japanese | chinese | cafe), cuisine, address, lat, lng, price, dishes[{name, must}], note, warn, tip, google{rating, count, url, checked}, xhs{summary, mentions[], searchUrl, checked}`

评分与口碑是查询时的快照，`checked` 记录查询月份。

地图数据 © OpenStreetMap contributors.

## 加城市 / 更新数据流程（全德国）

依赖 ego-browser（Google Maps / 米其林抓取）。所有步骤可中断续跑，输出在 `scripts/out/`（不进仓库）。

1. `scripts/select_lib.py` 的 `_NEW` 里加一行：中英文名、中心坐标、半径、邮编范围、所属州（`STATES` 代码）、上限 `CAP`（大城 100 / 中城 70 / 其余 60）、米其林网址 slug 候选（如 `bayern/mnchen`，官网 slug 不统一，可写多个）
2. 抓取（可多城并行，每个 worker 一个 TaskSpace）：`scripts/run_some.sh w1 berlin:Berlin hamburg:Hamburg`
   - `michelin.sh` 读米其林城市页（只留离市中心半径 +2 km 内的）→ `out/<city>-michelin.json`
   - `list.sh` 按类别搜 Google Maps 列表（柏林/汉堡/慕尼黑另按街区搜）→ `select.py` 选候选 → `scan.sh` 逐家抓评分/地址/坐标/评论高频词
3. 手动必收的店写在 `scripts/queries/<city>-extra.json`（可附中英文 note/warn），会额外扫描且不占每城上限
4. `python3 scripts/build_city.py <city> --report` 生成 `src/data/cities/<city>.json`（中英双语字段）
   - 招牌菜：`scripts/dishes.sh w1 <city>...` 打开每家店的 Google Maps 菜单页，抓"Popular"热门菜和评论摘要 → `out/<city>-dishes.json`（`run_some.sh` 已自动包含这步）
5. `python3 scripts/finalize.py`：合并招牌菜（每店最多 4 道菜单热门 + 评论高频菜，共 ≤6，★ ≤3；餐厅里饮料排最后、不加星；只留讲到食物的正面评论摘录），写回小红书摘要（`scripts/xhs-summaries.json`），重建 `index.json`（含州）和 `src/data/markers.json`（地图/列表/搜索用的精简数据；店铺详情按城市懒加载），并校验（评分 > 4.0、坐标在德国境内、id 唯一、有英文字段、不超上限）
6. `npx vite build` + `node scripts/cdp-test.mjs <输出目录>`（需先 `npx vite preview --port 4719`）

**德国以外的城市（目前是法国）**：写在 `select_lib.py` 的 `_NEW_FR`，并在 `COUNTRY` 里标国家（默认 DE）。地区代码加进 `STATES`，排序加进 `finalize.py` 的 `STATE_ORDER`，坐标范围按国家写在 `finalize.py`。`list.sh` 会把国家传给 `gmaps-list.js`：法国用法语/英语搜索词，多出 `french` 类别（法餐 · 小酒馆）。巴黎另按街区搜。米其林 slug 同样写成 `/de/de/` 下的地区路径，如 `ile-de-france/paris`。米其林星级店超过 40 家时（巴黎），二星、三星全留，一星留谷歌分最高的 25 家，必比登留 10 家。前端按城市的 `country` 切换 德国 / 法国（`#paris` 会自动切到法国，`#fr` 打开法国全部）。法国的 Google 页面没有评论摘录，所以法国的店没有"食客怎么说"。`gmaps-list.js` 的 `french2` 按城市加一个当地菜搜索词（里昂 bouchon、阿尔萨斯 winstub、里尔 estaminet、比亚里茨 pintxos 等）。小城市一次跑两个 worker 容易被 Google 限流（列表大量为空），可以单 worker 再跑一遍 `run_some.sh` 补齐。

规则：谷歌评分必须严格大于 4.0；菜名来自 Google Maps 菜单热门菜和评论高频词。菜名翻译：`scripts/dish-tr/*.tsv`（原名⇥中文⇥英文，英文写 `=` 表示同原名，中文写 `-` 表示太笼统不显示），`python3 scripts/dish-tr/merge.py` 合成 `scripts/dish-zh.json`；`python3 scripts/finalize.py --missing` 会把还没翻译的菜名写到 `out/dish-missing.json`。评论摘录翻译：`scripts/quote-tr/*.tsv`（`qid⇥中文`，qid = 英文原句 sha1 前 10 位；中文写 `-` 表示这句是抱怨/跑题，不显示），`python3 scripts/quote-tr/merge.py` 合成 `scripts/quote-zh.json`；`--missing` 同时把未译摘录写到 `out/quote-missing.tsv`，复制成 `out/quote-src.tsv` 后按行号写译文、用 `python3 scripts/quote-tr/add.py qNN` 转成 tsv。
