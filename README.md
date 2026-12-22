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
