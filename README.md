# 美食地图 Food Map

全屏美食地图：鼠标滚轮 / 双指缩放，点标记查看店铺卡片（必点菜、谷歌评分快照、小红书口碑、导航）。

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

## 加城市 / 更新数据流程（北威州）

依赖 ego-browser（Google Maps 抓取）。所有步骤可中断续跑，输出在 `scripts/out/`（不进仓库）。

1. `scripts/select_lib.py` 里加城市：中心坐标、半径、中英文名、邮编范围
2. 米其林名单放进 `scripts/out/michelin-levels.json`（官网 `guide.michelin.com/de/de/nordrhein-westfalen/<city>/restaurants/{1-star-michelin,2-stars-michelin,bib-gourmand}`）
3. 抓取（可多城并行，每个 worker 一个 TaskSpace）：`scripts/run_some.sh w1 koeln:Köln bonn:Bonn`
   - `list.sh` 按类别搜 Google Maps 列表 → `select.py` 选候选 → `scan.sh` 逐家抓评分/地址/坐标/评论高频词
4. 手动必收的店写在 `scripts/queries/<city>-extra.json`（可附中英文 note/warn），会额外扫描且不受每城 40 家上限限制
5. `python3 scripts/build_city.py <city> --report` 生成 `src/data/cities/<city>.json`（中英双语字段）
6. `python3 scripts/finalize.py` 重建 `index.json` 并校验（评分 > 4.0、坐标在北威州、id 唯一、有英文字段）
7. `npx vite build` + `node scripts/cdp-test.mjs <输出目录>`（需先 `npx vite preview --port 4719`）

规则：谷歌评分必须严格大于 4.0；菜名来自谷歌评论高频词（`scripts/dishes.py` 词典翻译）。
