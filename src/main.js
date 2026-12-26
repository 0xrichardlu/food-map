import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import 'leaflet.markercluster';
import './style.css';
import cityIndex from './data/cities/index.json';
import MARKERS from './data/markers.json'; // slim per-shop records (written by scripts/finalize.py)

const CATS = {
  japanese: { zh: '日韩 · 亚洲', en: 'Japanese · Asian', color: '#c8553d', icon: '🍜' },
  chinese: { zh: '中餐', en: 'Chinese', color: '#a4243b', icon: '🥟' },
  french: { zh: '法餐 · 小酒馆', en: 'French · Bistro', color: '#1f4e9a', icon: '🥖' },
  german: { zh: '德国菜 · 啤酒屋', en: 'German · Brewhouse', color: '#9a6a1f', icon: '🍺' },
  local: { zh: '本地菜', en: 'Local', color: '#1f6e5a', icon: '🍴' }, // label set per country in setCountry()
  world: { zh: '西餐 · 各国', en: 'Western · World', color: '#2f6690', icon: '🍝' },
  fine: { zh: '米其林星级', en: 'Michelin-starred', color: '#7a5c1e', icon: '🍽️' },
  cafe: { zh: '咖啡 · 甜点', en: 'Café · Dessert', color: '#3f7d5c', icon: '☕' },
  bar: { zh: '酒吧 · 饮品', en: 'Bars · Drinks', color: '#6b3fa0', icon: '🍸' },
};
const UI = {
  zh: {
    title: () => `${C().zh}美食地图`, list: '列表', search: '搜店名、菜名、城市…', high: '评分 4.6+', all: () => `${C().zh}全部`, mustTitle: '招牌菜 · 必点', quotesTitle: '食客怎么说', rec: '推荐：',
    inView: (n, m) => `视野内 ${n} 家 · 全${C().abbr} ${m} 家`, results: (n) => `全${C().abbr}搜索结果 ${n} 家`, none: '没有符合条件的店', noneHere: '这片区域还没有收录，缩小地图看看',
    reviews: (n) => `${n} 条评价`, checked: (d) => `${d} 查询`, xhsEmpty: '点下方按钮看最新笔记', gmaps: '谷歌地图', xhs: '小红书', nav: '导航', close: '关闭',
    credits: (c, n, min, st) => `${C().zh} ${st} 个${C().unitZh} ${c} 座城市 · 共 ${n} 家（只收谷歌评分高于 ${min} 的店）<br>评分为查询时快照，菜品来自谷歌评论高频词、米其林指南与网络口碑，出发前请在地图上确认营业时间。`,
    guideTitle: '🍴 本地必吃', guideHint: '点一道菜，地图上只显示做这道菜的店', guideCount: (n) => `${n} 家`,
    lang: 'EN', htmlLang: 'zh',
  },
  en: {
    title: () => `${C().en} Food Map`, list: 'List', search: 'Search shop, dish, city…', high: 'Rated 4.6+', all: () => `All of ${C().en}`, mustTitle: 'Signature dishes', quotesTitle: 'What diners say', rec: 'Try: ',
    inView: (n, m) => `${n} in view · ${m} in ${C().en}`, results: (n) => `${n} results across ${C().en}`, none: 'No matching places', noneHere: 'Nothing listed here yet — zoom out',
    reviews: (n) => `${n} reviews`, checked: (d) => `checked ${d}`, xhsEmpty: 'Tap below for the latest notes', gmaps: 'Google Maps', xhs: 'Xiaohongshu', nav: 'Directions', close: 'Close',
    credits: (c, n, min, st) => `${c} ${c === 1 ? "city" : "cities"} in ${st} ${C().unitEn} · ${n} places (only Google rating above ${min})<br>Ratings are snapshots; dishes come from Google review topics, the MICHELIN Guide and online reviews. Check opening hours before you go.`,
    guideTitle: '🍴 Must-eat here', guideHint: 'Tap a dish to see only the places that serve it', guideCount: (n) => `${n} ${n === 1 ? 'place' : 'places'}`,
    lang: '中文', htmlLang: 'en',
  },
};
const COUNTRIES = {
  DE: { zh: '德国', en: 'Germany', abbr: '德', unitZh: '州', unitEn: 'German states', short: 'DE' },
  FR: { zh: '法国', en: 'France', abbr: '法', unitZh: '地区', unitEn: 'regions', short: 'FR' },
  IT: { zh: '意大利', en: 'Italy', abbr: '意', unitZh: '大区', unitEn: 'regions', short: 'IT', local: { zh: '意餐 · 小馆', en: 'Italian · Trattoria', color: '#2e7d4f', icon: '🍝' } },
  ES: { zh: '西班牙', en: 'Spain', abbr: '西', unitZh: '自治区', unitEn: 'regions', short: 'ES', local: { zh: '西班牙菜 · 小吃', en: 'Spanish · Tapas', color: '#c0392b', icon: '🥘' } },
  NL: { zh: '荷兰', en: 'Netherlands', abbr: '荷', unitZh: '省', unitEn: 'provinces', short: 'NL', local: { zh: '荷兰菜 · 小馆', en: 'Dutch · Eetcafé', color: '#d35400', icon: '🧀' } },
  BE: { zh: '比利时', en: 'Belgium', abbr: '比', unitZh: '大区', unitEn: 'regions', short: 'BE', local: { zh: '比利时菜 · 啤酒', en: 'Belgian · Beer', color: '#8e6c1a', icon: '🍟' } },
  CH: { zh: '瑞士', en: 'Switzerland', abbr: '瑞士', unitZh: '州', unitEn: 'cantons', short: 'CH', local: { zh: '瑞士菜 · 奶酪火锅', en: 'Swiss · Fondue', color: '#b03a2e', icon: '🫕' } },
  AT: { zh: '奥地利', en: 'Austria', abbr: '奥', unitZh: '州', unitEn: 'states', short: 'AT', local: { zh: '奥地利菜 · 小酒馆', en: 'Austrian · Beisl', color: '#9a6a1f', icon: '🥨' } },
  PT: { zh: '葡萄牙', en: 'Portugal', abbr: '葡', unitZh: '大区', unitEn: 'regions', short: 'PT', local: { zh: '葡萄牙菜 · 小馆', en: 'Portuguese · Tasca', color: '#1e6f5c', icon: '🐟' } },
  CZ: { zh: '捷克', en: 'Czechia', abbr: '捷', unitZh: '州', unitEn: 'regions', short: 'CZ', local: { zh: '捷克菜 · 啤酒馆', en: 'Czech · Pivnice', color: '#a0522d', icon: '🍺' } },
  HU: { zh: '匈牙利', en: 'Hungary', abbr: '匈', unitZh: '州', unitEn: 'regions', short: 'HU', local: { zh: '匈牙利菜 · 小馆', en: 'Hungarian · Csárda', color: '#b22222', icon: '🌶️' } },
  DK: { zh: '丹麦', en: 'Denmark', abbr: '丹', unitZh: '大区', unitEn: 'regions', short: 'DK', local: { zh: '丹麦菜 · 开放三明治', en: 'Danish · Smørrebrød', color: '#c0392b', icon: '🥪' } },
  SE: { zh: '瑞典', en: 'Sweden', abbr: '瑞典', unitZh: '省', unitEn: 'counties', short: 'SE', local: { zh: '瑞典菜 · 肉丸', en: 'Swedish · Husmanskost', color: '#1f5fa8', icon: '🫙' } },
  NO: { zh: '挪威', en: 'Norway', abbr: '挪', unitZh: '郡', unitEn: 'counties', short: 'NO', local: { zh: '挪威菜 · 海鲜', en: 'Norwegian · Seafood', color: '#2b4c7e', icon: '🐟' } },
  PL: { zh: '波兰', en: 'Poland', abbr: '波', unitZh: '省', unitEn: 'voivodeships', short: 'PL', local: { zh: '波兰菜 · 饺子', en: 'Polish · Pierogi', color: '#b03040', icon: '🥟' } },
  HR: { zh: '克罗地亚', en: 'Croatia', abbr: '克', unitZh: '县', unitEn: 'counties', short: 'HR', local: { zh: '克罗地亚菜 · 小酒馆', en: 'Croatian · Konoba', color: '#1565c0', icon: '🦑' } },
  FI: { zh: '芬兰', en: 'Finland', abbr: '芬', unitZh: '大区', unitEn: 'regions', short: 'FI', local: { zh: '芬兰菜 · 北欧', en: 'Finnish · Nordic', color: '#1565c0', icon: '🐟' } },
  TR: { zh: '土耳其', en: 'Türkiye', abbr: '土', unitZh: '省', unitEn: 'provinces', short: 'TR', local: { zh: '土耳其菜 · 烤肉', en: 'Turkish · Kebab', color: '#c62828', icon: '🥙' } },
  EE: { zh: '爱沙尼亚', en: 'Estonia', abbr: '爱沙尼亚', unitZh: '县', unitEn: 'counties', short: 'EE', local: { zh: '爱沙尼亚菜 · 北欧风', en: 'Estonian · Nordic', color: '#1565c0', icon: '🍞' } },
  LU: { zh: '卢森堡', en: 'Luxembourg', abbr: '卢森堡', unitZh: '区', unitEn: 'cantons', short: 'LU', local: { zh: '卢森堡菜 · 小馆', en: 'Luxembourgish · Bistro', color: '#c62828', icon: '🥂' } },
  IS: { zh: '冰岛', en: 'Iceland', abbr: '冰', unitZh: '地区', unitEn: 'regions', short: 'IS', local: { zh: '冰岛菜 · 海鲜', en: 'Icelandic · Seafood', color: '#0277bd', icon: '🐟' } },
  MT: { zh: '马耳他', en: 'Malta', abbr: '马耳他', unitZh: '区', unitEn: 'regions', short: 'MT', local: { zh: '马耳他菜 · 海鲜', en: 'Maltese · Seafood', color: '#b23a48', icon: '🐇' } },
  RS: { zh: '塞尔维亚', en: 'Serbia', abbr: '塞', unitZh: '区', unitEn: 'districts', short: 'RS', local: { zh: '塞尔维亚菜 · 烤肉', en: 'Serbian · Grill', color: '#6d4c41', icon: '🍖' } },
  SI: { zh: '斯洛文尼亚', en: 'Slovenia', abbr: '斯', unitZh: '大区', unitEn: 'regions', short: 'SI', local: { zh: '斯洛文尼亚菜 · 小馆', en: 'Slovenian · Gostilna', color: '#2e7d32', icon: '🥟' } },
  GB: { zh: '英国', en: 'United Kingdom', abbr: '英', unitZh: '地区', unitEn: 'regions', short: 'UK', local: { zh: '英国菜 · 酒馆', en: 'British · Pub', color: '#1565c0', icon: '🍺' } },
  IE: { zh: '爱尔兰', en: 'Ireland', abbr: '爱', unitZh: '郡', unitEn: 'counties', short: 'IE', local: { zh: '爱尔兰菜 · 酒馆', en: 'Irish · Pub', color: '#2e7d32', icon: '🍀' } },
  GR: { zh: '希腊', en: 'Greece', abbr: '希', unitZh: '大区', unitEn: 'regions', short: 'GR', local: { zh: '希腊菜 · 小酒馆', en: 'Greek · Taverna', color: '#1565c0', icon: '🫒' } },
};
const FLAG = { DE: '🇩🇪', FR: '🇫🇷', IT: '🇮🇹', ES: '🇪🇸', NL: '🇳🇱', BE: '🇧🇪', CH: '🇨🇭', AT: '🇦🇹', PT: '🇵🇹', CZ: '🇨🇿', HU: '🇭🇺', DK: '🇩🇰', SE: '🇸🇪', NO: '🇳🇴', PL: '🇵🇱', GR: '🇬🇷', HR: '🇭🇷', FI: '🇫🇮', TR: '🇹🇷', SI: '🇸🇮', EE: '🇪🇪', LU: '🇱🇺', IS: '🇮🇸', RS: '🇷🇸', MT: '🇲🇹', GB: '🇬🇧', IE: '🇮🇪' };
// only countries that have data appear in the switcher
const HAS = new Set(cityIndex.map((c) => c.country || 'DE'));
let country = 'DE';
const C = () => COUNTRIES[country];
let lang = localStorage.getItem('lang') || (new URLSearchParams(location.search).get('lang')) || (navigator.language?.startsWith('zh') ? 'zh' : 'en');
if (!UI[lang]) lang = 'zh';
const T = () => UI[lang];
const EN = () => lang === 'en';
const catLabel = (k) => CATS[k][lang];
// shop field in the current language (falls back to Chinese)
const f = (s, k) => (EN() ? s.en?.[k] ?? s[k] : s[k]);
const dishName = (d) => (EN() ? d.nameEn || d.name : d.name);
const cityLabel = (c) => (EN() ? c.nameEn : `${c.name} ${c.nameEn}`);
// Only shops rated strictly above this on Google appear on the map (city JSON may override).
const DEFAULT_MIN_RATING = 4.0;
const LIST_LIMIT = 150;
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const isMobile = () => matchMedia('(max-width: 720px)').matches;

// ---- data: slim records for map/list/search; full city files are loaded on demand when a card opens ----
const detailFiles = import.meta.glob(['./data/cities/*.json', '!./data/cities/index.json'], { import: 'default' });
const detailCache = new Map();
const loadCity = (id) => {
  if (!detailCache.has(id)) detailCache.set(id, detailFiles[`./data/cities/${id}.json`]().then((raw) => new Map(raw.shops.map((s) => [s.id, s]))));
  return detailCache.get(id);
};
const cities = cityIndex.map((c) => {
  const shops = (MARKERS[c.id] || []).filter((s) => (s.google?.rating ?? 0) > DEFAULT_MIN_RATING).map((s) => ({ ...s, cityId: c.id, cityName: c.name, cityNameEn: c.nameEn, uid: `${c.id}:${s.id}` }));
  return { ...c, shops };
});
const ALL = cities.flatMap((c) => c.shops);
// everything below works on the current country only
const cityCountry = (c) => c.country || 'DE';
const CC = () => cities.filter((c) => cityCountry(c) === country);
let SHOPS = [];
const catsHere = () => new Set(SHOPS.map((s) => s.category));
const byUid = new Map(ALL.map((s) => [s.uid, s]));

const state = { cats: new Set(Object.keys(CATS)), q: '', high: false, active: null, guide: null };

// ---- map ----
const map = L.map('map', { zoomControl: false, tap: true, worldCopyJump: true, minZoom: 5 });
L.control.zoom({ position: 'bottomright' }).addTo(map);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 19,
  attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
}).addTo(map);

const cluster = L.markerClusterGroup({
  disableClusteringAtZoom: 15,
  maxClusterRadius: 48,
  showCoverageOnHover: false,
  spiderfyOnMaxZoom: false,
  iconCreateFunction: (c) => {
    const n = c.getChildCount();
    const size = n < 10 ? 38 : n < 50 ? 46 : 56;
    return L.divIcon({ html: `<div class="bubble"><span>${n}</span></div>`, className: 'bubble-wrap', iconSize: [size, size] });
  },
});
map.addLayer(cluster);

function pinIcon(shop, active) {
  const c = CATS[shop.category];
  return L.divIcon({
    className: 'pin-wrap',
    html: `<div class="pin${active ? ' active' : ''}" style="--c:${c.color}"><span>${c.icon}</span><em>${esc((!EN() && shop.nameZh) || shop.name)}</em></div>`,
    iconSize: [34, 34],
    iconAnchor: [17, 34],
  });
}
const markers = new Map();
for (const s of ALL) {
  const m = L.marker([s.lat, s.lng], { icon: pinIcon(s, false), title: s.name, riseOnHover: true });
  m.on('click', () => openCard(s.uid, { fly: isMobile() }));
  markers.set(s.uid, m);
}

const stars = (r) => `<span class="rating">★ ${r.toFixed(1)}</span>`;
const title = (s, sep = ' ') => (s.nameZh && !EN() ? `${s.nameZh}${sep}${s.name}` : s.name);

const hayOf = (s) => (s._hay ??= [s.name, s.nameZh, s.cuisine, s.en?.cuisine, s.michelin, s.cityName, s.cityNameEn, CATS[s.category].zh, CATS[s.category].en, s.address, s.note, s.en?.note, ...s.dishes.flatMap((d) => [d.name, d.nameEn, d.orig])].join(' ').toLowerCase());
const guideHit = (s, g) => s.cityId === g.city && g.ids.has(s.id);
function matches(s) {
  if (state.guide) return guideHit(s, state.guide);
  if (!state.cats.has(s.category)) return false;
  if (state.high && !(s.google?.rating >= 4.6)) return false;
  if (state.q && !hayOf(s).includes(state.q)) return false;
  return true;
}

// ---- city must-eat guide (src/data/guides.json, written by scripts/guides.py) ----
let GUIDES = null;
import('./data/guides.json').then((m) => { GUIDES = m.default; renderGuide(); });
function renderGuide() {
  const el = $('#guide');
  const id = $('#city').value;
  const g = GUIDES?.[id];
  if (!g) { el.hidden = true; el.innerHTML = ''; return; }
  const shops = cities.find((c) => c.id === id)?.shops || [];
  el.hidden = false;
  el.innerHTML = `<div class="guide-head"><b>${T().guideTitle}</b> <span>${esc(g.intro[EN() ? 1 : 0])}</span></div><div class="guide-chips">${g.eat
    .map((d, i) => {
      const n = shops.filter((s) => guideHit(s, { city: id, ids: new Set(d.ids) })).length;
      const on = state.guide?.city === id && state.guide.i === i;
      return `<button class="gchip${on ? ' on' : ''}${n ? '' : ' none'}" data-g="${i}" title="${esc(d.desc[EN() ? 1 : 0])}"${n ? '' : ' aria-disabled="true"'}>${d.icon} ${esc(EN() ? d.en : d.zh)}${n ? ` <em>${n}</em>` : ''}</button>`;
    })
    .join('')}</div><p class="guide-desc">${state.guide?.city === id ? esc(g.eat[state.guide.i].desc[EN() ? 1 : 0]) : T().guideHint}</p>`;
}
function setGuide(i) {
  const id = $('#city').value;
  const d = GUIDES?.[id]?.eat[i];
  if (!d || (state.guide?.city === id && state.guide.i === i)) state.guide = null;
  else state.guide = { city: id, i, ids: new Set(d.ids), label: `${d.icon} ${EN() ? d.en : d.zh}` };
  closeCard();
  render();
  const hit = SHOPS.filter(matches);
  if (state.guide && hit.length) map.flyToBounds(L.latLngBounds(hit.map((s) => [s.lat, s.lng])), { ...fitPad(), maxZoom: 15, duration: 0.6 });
}

function renderChips() {
  const here = catsHere();
  $('#chips').innerHTML = Object.entries(CATS).filter(([k]) => here.has(k))
    .map(([k, c]) => `<button class="chip${state.cats.has(k) ? ' on' : ''}" data-cat="${k}" style="--c:${c.color}">${c.icon} ${catLabel(k)}</button>`)
    .join('');
}

function renderMarkers() {
  cluster.clearLayers();
  cluster.addLayers(SHOPS.filter(matches).map((s) => markers.get(s.uid)));
}

function renderList() {
  const hit = SHOPS.filter(matches);
  const bounds = map.getBounds();
  const searching = !!state.q || !!state.guide;
  const shown = (searching ? hit : hit.filter((s) => bounds.contains([s.lat, s.lng]))).sort((a, b) => (b.google?.rating ?? 0) - (a.google?.rating ?? 0));
  $('#count').textContent = shown.length;
  if (state.guide) $('#scope').innerHTML = `${esc(state.guide.label)} · ${T().guideCount(shown.length)} <button class="gclear" aria-label="${T().close}">×</button>`;
  else $('#scope').textContent = state.q ? T().results(shown.length) : T().inView(shown.length, hit.length);
  $('#list').innerHTML =
    shown
      .slice(0, LIST_LIMIT)
      .map((s) => {
        const c = CATS[s.category];
        const musts = s.dishes.filter((d) => d.must).map(dishName);
        const must = musts.length ? `★ ${musts.join(' · ')}` : `${T().rec}${s.dishes.map(dishName).join(' · ')}`;
        return `<li class="item${state.active === s.uid ? ' active' : ''}" data-id="${s.uid}" style="--c:${c.color}">
        <div class="item-top"><b>${esc(title(s))}</b>${s.google ? stars(s.google.rating) : ''}</div>
        ${s.michelin ? `<div class="michelin">✿ ${esc(f(s, 'michelin'))}</div>` : ''}
        <div class="item-meta">${c.icon} ${esc(EN() ? s.cityNameEn : s.cityName)} · ${esc(f(s, 'cuisine'))} · ${esc(s.price)}</div>
        <div class="item-must">${esc(must)}</div>
      </li>`;
      })
      .join('') || `<li class="empty">${searching ? T().none : T().noneHere}</li>`;
}

function render() {
  renderGuide();
  renderChips();
  renderMarkers();
  renderList();
}

function setActiveIcon(uid, on) {
  const s = byUid.get(uid);
  const m = markers.get(uid);
  if (s && m) m.setIcon(pinIcon(s, on)).setZIndexOffset(on ? 1000 : 0);
}

let cardToken = 0;
async function openCard(uid, { fly = true } = {}) {
  const lite = byUid.get(uid);
  if (!lite) return;
  const token = ++cardToken;
  const full = (await loadCity(lite.cityId)).get(lite.id) || {};
  if (token !== cardToken) return; // a newer card was opened meanwhile
  const s = { ...full, ...lite, google: { ...full.google, ...lite.google } };
  if (state.active) setActiveIcon(state.active, false);
  state.active = uid;
  setActiveIcon(uid, true);
  const c = CATS[s.category];
  const nav = `https://www.google.com/maps/dir/?api=1&destination=${s.lat},${s.lng}`;
  const x = s.xhs || {};
  $('#card').style.setProperty('--c', c.color);
  $('#card').innerHTML = `
    <button class="close" aria-label="${T().close}">×</button>
    <div class="card-cat">${c.icon} ${catLabel(s.category)} · ${esc(f(s, 'cuisine'))}</div>
    <h2>${esc(title(s, ' · '))}</h2>
    ${s.michelin ? `<div class="michelin">✿ ${esc(f(s, 'michelin'))}</div>` : ''}
    <div class="card-meta">${esc(EN() ? s.cityNameEn : s.cityName)} · ${esc(s.price)} · ${esc(s.address)}</div>
    <h3>${T().mustTitle}</h3>
    <ul class="dishes">${s.dishes.map((d) => `<li class="${d.must ? 'must' : ''}">${esc(dishName(d))}${d.orig && d.orig !== dishName(d) ? ` <small class="orig">${esc(d.orig)}</small>` : ''}</li>`).join('')}</ul>
    ${s.google?.quotes?.length ? `<h3>${T().quotesTitle}</h3><div class="quotes">${s.google.quotes.map((q, i) => { const zh = lang === 'zh' && s.google.quotesZh?.[i]; return zh ? `<blockquote>“${esc(zh)}”<small class="orig">${esc(q)}</small></blockquote>` : `<blockquote>“${esc(q)}”</blockquote>`; }).join('')}</div>` : ''}
    ${f(s, 'note') ? `<p class="note">${esc(f(s, 'note'))}</p>` : ''}
    ${f(s, 'warn') ? `<p class="warn">⚠ ${esc(f(s, 'warn'))}</p>` : ''}
    ${f(s, 'tip') ? `<p class="tip">💡 ${esc(f(s, 'tip'))}</p>` : ''}
    <div class="reviews">
      ${s.google ? `<div class="rv"><span class="src g">Google</span>${stars(s.google.rating)} <small>${T().reviews(s.google.count.toLocaleString())} · ${esc(T().checked(s.google.checked))}</small></div>` : ''}
      ${s.google?.topics?.length ? `<div class="mentions g">${s.google.topics.slice(0, 6).map((m) => `<span>${esc(m)}</span>`).join('')}</div>` : ''}
      <div class="rv"><span class="src x">${T().xhs}</span>${x.summary ? `<span>${esc(EN() ? s.en?.xhsSummary || x.summary : x.summary)}</span>` : `<small>${T().xhsEmpty}</small>`}</div>
      ${x.mentions?.length && !EN() ? `<div class="mentions">${x.mentions.map((m) => `<span>${esc(m)}</span>`).join('')}</div>` : ''}
    </div>
    <div class="actions">
      <a href="${esc(s.google?.url)}" target="_blank" rel="noopener">${T().gmaps}</a>
      <a href="${esc(x.searchUrl)}" target="_blank" rel="noopener">${T().xhs}</a>
      <a class="primary" href="${nav}" target="_blank" rel="noopener">${T().nav}</a>
    </div>`;
  $('#card').hidden = false;
  if (isMobile()) setPanel(false);
  if (fly) {
    const z = Math.max(map.getZoom(), 16); // >= disableClusteringAtZoom, so the pin is unclustered
    const pt = map.project([s.lat, s.lng], z);
    if (isMobile()) pt.y += 140; // keep pin above bottom card
    map.flyTo(map.unproject(pt, z), z, { duration: 0.6 });
  }
  renderList();
}

function closeCard() {
  $('#card').hidden = true;
  if (state.active) setActiveIcon(state.active, false);
  state.active = null;
  renderList();
}

function setPanel(open) {
  $('#panel').classList.toggle('open', open);
  $('#listToggle').setAttribute('aria-expanded', open);
  if (open && isMobile()) $('#card').hidden = true;
}

const fitPad = () => (isMobile() ? { padding: [30, 30], paddingTopLeft: [20, 110] } : { paddingTopLeft: [400, 100], paddingBottomRight: [40, 40] });
function showCity(id, { animate = true } = {}) {
  if (state.guide && state.guide.city !== id) { state.guide = null; render(); } else renderGuide();
  const shops = id === 'all' ? SHOPS : cities.find((c) => c.id === id)?.shops || SHOPS;
  const b = L.latLngBounds(shops.map((s) => [s.lat, s.lng]));
  if (animate) map.flyToBounds(b, { ...fitPad(), duration: 0.8 });
  else map.fitBounds(b, fitPad());
  history.replaceState(null, '', id === 'all' ? (country === 'DE' ? location.pathname : `#${country.toLowerCase()}`) : `#${id}`);
  $('#card').hidden = true;
}

// ---- events ----
$('#chips').addEventListener('click', (e) => {
  const b = e.target.closest('[data-cat]');
  if (!b) return;
  const k = b.dataset.cat;
  const here = catsHere();
  if ([...here].every((c) => state.cats.has(c))) state.cats = new Set([k]);
  else if (state.cats.has(k)) { state.cats.delete(k); if (![...here].some((c) => state.cats.has(c))) state.cats = new Set(Object.keys(CATS)); }
  else state.cats.add(k);
  render();
});
$('#guide').addEventListener('click', (e) => { const b = e.target.closest('[data-g]'); if (b && !b.classList.contains('none')) setGuide(+b.dataset.g); });
$('#scope').addEventListener('click', (e) => { if (e.target.closest('.gclear')) setGuide(-1); });
$('#q').addEventListener('input', (e) => { state.q = e.target.value.trim().toLowerCase(); render(); });
$('#mustOnly').addEventListener('change', (e) => { state.high = e.target.checked; render(); });
$('#list').addEventListener('click', (e) => { const li = e.target.closest('[data-id]'); if (li) openCard(li.dataset.id); });
$('#card').addEventListener('click', (e) => { if (e.target.closest('.close')) closeCard(); });
$('#listToggle').addEventListener('click', () => setPanel(!$('#panel').classList.contains('open')));
$('#grab').addEventListener('click', () => setPanel(false));
map.on('click', () => { if (!$('#card').hidden) closeCard(); if (isMobile()) setPanel(false); });
map.on('moveend', renderList);
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeCard(); });

$('#city').addEventListener('change', (e) => showCity(e.target.value));

// static UI text in the current language
function applyLang() {
  const t = T();
  document.documentElement.lang = t.htmlLang;
  document.title = lang === 'en' ? `${C().en} Food Map` : `${C().zh}美食地图 · ${C().en} Food Map`;
  $('#brandTitle').textContent = t.title();
  $('#ctry').innerHTML = Object.entries(COUNTRIES).filter(([k]) => HAS.has(k)).map(([k, v]) => `<option value="${k}"${k === country ? ' selected' : ''}>${FLAG[k]} ${EN() ? v.en : v.zh}</option>`).join('');
  $('#listLabel').textContent = t.list;
  $('#q').placeholder = t.search;
  $('#highLabel').textContent = t.high;
  $('#lang').textContent = t.lang;
  const cur = $('#city').value || startId;
  $('#city').innerHTML =
    `<option value="all">${t.all()}（${SHOPS.length}）</option>` +
    [...new Set(CC().map((c) => c.state))].map((st) => {
      const cs = CC().filter((c) => c.state === st);
      return `<optgroup label="${esc(EN() ? cs[0].stateEn : cs[0].stateZh)}">${cs.map((c) => `<option value="${c.id}">${esc(cityLabel(c))}（${c.shops.length}）</option>`).join('')}</optgroup>`;
    }).join('');
  $('#city').value = CC().some((c) => c.id === cur) ? cur : 'all';
  $('#credits').innerHTML = t.credits(CC().length, SHOPS.length, DEFAULT_MIN_RATING.toFixed(1), new Set(CC().map((c) => c.state)).size);
  for (const s of ALL) markers.get(s.uid).setIcon(pinIcon(s, s.uid === state.active));
}
$('#lang').addEventListener('click', () => {
  lang = EN() ? 'zh' : 'en';
  localStorage.setItem('lang', lang);
  applyLang();
  render();
  if (state.active && !$('#card').hidden) openCard(state.active, { fly: false });
});

function setCountry(k) {
  country = COUNTRIES[k] && HAS.has(k) ? k : 'DE';
  Object.assign(CATS.local, C().local || {});
  for (const s of ALL) delete s._hay; // category labels are part of the search text
  SHOPS = CC().flatMap((c) => c.shops);
  state.cats = new Set(Object.keys(CATS));
  state.guide = null;
  localStorage.setItem('country', country);
}
$('#ctry').addEventListener('change', (e) => {
  if (e.target.value === country) return;
  setCountry(e.target.value);
  closeCard();
  $('#city').value = 'all';
  applyLang();
  showCity('all');
  render();
});

// #paris → that city's country; #fr / #de → whole country; otherwise the last country used
const hash = location.hash.slice(1).toLowerCase();
const startCity = cities.find((c) => c.id === hash);
setCountry(startCity ? cityCountry(startCity) : hash.toUpperCase() in COUNTRIES ? hash.toUpperCase() : localStorage.getItem('country') || 'DE');
const startId = startCity?.id || 'all';
applyLang();
if (!isMobile()) setPanel(true);
showCity(startId, { animate: false });
render();

// show name labels when zoomed in enough
const syncLabels = () => document.getElementById('map').classList.toggle('show-labels', map.getZoom() >= 16);
map.on('zoomend', syncLabels);
syncLabels();
