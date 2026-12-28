import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import 'leaflet.markercluster';
import './style.css';
import cityIndex from './data/cities/index.json';
import MARKERS from './data/markers.json'; // slim per-shop records (written by scripts/finalize.py)
import { norm, expand, fieldScore, quality, hits, groupLabel, km, CJK } from './search.js';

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
    gsearch: () => `搜${C().zh}美食：拉面、生蚝、牛排…`, sCountry: () => C().zh, sNear: '我附近', sMich: '✿ 米其林', sPrice: '价位不限', sRel: '相关度', sRating: '评分最高', sCount: '评论最多',
    sSum: (q, n, c) => `“${q}” · 全${C().abbr} ${n} 家 · ${c} 城`, sNone: '没找到，换个说法试试，比如“饺子”“steak”', sGo: (q) => `搜索 “${q}”`, sShops: (n, c) => `${n} 家 · ${c} 城`,
    sNearFail: '无法获取位置，已显示全国结果', sNearEmpty: '你附近 5 公里内还没有收录的店', sKinds: { q: '美食', dish: '菜名', city: '城市', guide: '本地必吃', shop: '店' },
    lang: 'EN', htmlLang: 'zh',
  },
  en: {
    title: () => `${C().en} Food Map`, list: 'List', search: 'Search shop, dish, city…', high: 'Rated 4.6+', all: () => `All of ${C().en}`, mustTitle: 'Signature dishes', quotesTitle: 'What diners say', rec: 'Try: ',
    inView: (n, m) => `${n} in view · ${m} in ${C().en}`, results: (n) => `${n} results across ${C().en}`, none: 'No matching places', noneHere: 'Nothing listed here yet — zoom out',
    reviews: (n) => `${n} reviews`, checked: (d) => `checked ${d}`, xhsEmpty: 'Tap below for the latest notes', gmaps: 'Google Maps', xhs: 'Xiaohongshu', nav: 'Directions', close: 'Close',
    credits: (c, n, min, st) => `${c} ${c === 1 ? "city" : "cities"} in ${st} ${C().unitEn} · ${n} places (only Google rating above ${min})<br>Ratings are snapshots; dishes come from Google review topics, the MICHELIN Guide and online reviews. Check opening hours before you go.`,
    guideTitle: '🍴 Must-eat here', guideHint: 'Tap a dish to see only the places that serve it', guideCount: (n) => `${n} ${n === 1 ? 'place' : 'places'}`,
    gsearch: () => `Search food in ${C().en}: ramen, oysters…`, sCountry: () => C().en, sNear: 'Near me', sMich: '✿ Michelin', sPrice: 'Any price', sRel: 'Best match', sRating: 'Top rated', sCount: 'Most reviewed',
    sSum: (q, n, c) => `“${q}” · ${n} ${n === 1 ? 'place' : 'places'} in ${C().en} · ${c} ${c === 1 ? 'city' : 'cities'}`, sNone: 'Nothing found — try another word, e.g. “dumplings”, “牛排”', sGo: (q) => `Search “${q}”`, sShops: (n, c) => `${n} places · ${c} cities`,
    sNearFail: 'Could not get your location — showing the whole country', sNearEmpty: 'Nothing listed within 5 km of you yet', sKinds: { q: 'Food', dish: 'Dish', city: 'City', guide: 'Must-eat', shop: 'Place' },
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
  SK: { zh: '斯洛伐克', en: 'Slovakia', abbr: '斯洛伐克', unitZh: '州', unitEn: 'regions', short: 'SK', local: { zh: '斯洛伐克菜 · 小馆', en: 'Slovak · Pub', color: '#2e7d32', icon: '🥟' } },
  LV: { zh: '拉脱维亚', en: 'Latvia', abbr: '拉', unitZh: '区', unitEn: 'regions', short: 'LV', local: { zh: '拉脱维亚菜 · 波罗的海', en: 'Latvian · Baltic', color: '#1565c0', icon: '🍞' } },
  LT: { zh: '立陶宛', en: 'Lithuania', abbr: '立', unitZh: '县', unitEn: 'counties', short: 'LT', local: { zh: '立陶宛菜 · 波罗的海', en: 'Lithuanian · Baltic', color: '#2e7d32', icon: '🥔' } },
  BG: { zh: '保加利亚', en: 'Bulgaria', abbr: '保', unitZh: '州', unitEn: 'provinces', short: 'BG', local: { zh: '保加利亚菜 · 小酒馆', en: 'Bulgarian · Mehana', color: '#c62828', icon: '🥗' } },
  RO: { zh: '罗马尼亚', en: 'Romania', abbr: '罗', unitZh: '县', unitEn: 'counties', short: 'RO', local: { zh: '罗马尼亚菜 · 传统', en: 'Romanian · Traditional', color: '#c62828', icon: '🍲' } },
  BA: { zh: '波黑', en: 'Bosnia and Herzegovina', abbr: '波黑', unitZh: '州', unitEn: 'cantons', short: 'BA', local: { zh: '波黑菜 · 烤肉', en: 'Bosnian · Grill', color: '#c62828', icon: '🍖' } },
  ME: { zh: '黑山', en: 'Montenegro', abbr: '黑山', unitZh: '市', unitEn: 'municipalities', short: 'ME', local: { zh: '黑山菜 · 海鲜', en: 'Montenegrin · Seafood', color: '#1565c0', icon: '🐟' } },
  AL: { zh: '阿尔巴尼亚', en: 'Albania', abbr: '阿', unitZh: '州', unitEn: 'counties', short: 'AL', local: { zh: '阿尔巴尼亚菜 · 传统', en: 'Albanian · Traditional', color: '#c62828', icon: '🍲' } },
  XK: { zh: '科索沃', en: 'Kosovo', abbr: '科', unitZh: '区', unitEn: 'districts', short: 'XK', local: { zh: '科索沃菜 · 烤肉', en: 'Kosovar · Grill', color: '#c62828', icon: '🥧' } },
  CY: { zh: '塞浦路斯', en: 'Cyprus', abbr: '塞浦路斯', unitZh: '区', unitEn: 'districts', short: 'CY', local: { zh: '塞浦路斯菜 · 小酒馆', en: 'Cypriot · Taverna', color: '#1565c0', icon: '🧀' } },
  MK: { zh: '北马其顿', en: 'North Macedonia', abbr: '北马', unitZh: '市', unitEn: 'municipalities', short: 'MK', local: { zh: '北马其顿菜 · 烤肉', en: 'Macedonian · Grill', color: '#c62828', icon: '🫑' } },
  GE: { zh: '格鲁吉亚', en: 'Georgia', abbr: '格', unitZh: '地区', unitEn: 'regions', short: 'GE', local: { zh: '格鲁吉亚菜', en: 'Georgian', color: '#c62828', icon: '🥟' } },
  AM: { zh: '亚美尼亚', en: 'Armenia', abbr: '亚美', unitZh: '州', unitEn: 'provinces', short: 'AM', local: { zh: '亚美尼亚菜 · 烤肉', en: 'Armenian · Khorovats', color: '#c62828', icon: '🍖' } },
  MD: { zh: '摩尔多瓦', en: 'Moldova', abbr: '摩', unitZh: '市', unitEn: 'municipalities', short: 'MD', local: { zh: '摩尔多瓦菜 · 葡萄酒', en: 'Moldovan · Wine', color: '#8e244d', icon: '🍷' } },
  SI: { zh: '斯洛文尼亚', en: 'Slovenia', abbr: '斯', unitZh: '大区', unitEn: 'regions', short: 'SI', local: { zh: '斯洛文尼亚菜 · 小馆', en: 'Slovenian · Gostilna', color: '#2e7d32', icon: '🥟' } },
  GB: { zh: '英国', en: 'United Kingdom', abbr: '英', unitZh: '地区', unitEn: 'regions', short: 'UK', local: { zh: '英国菜 · 酒馆', en: 'British · Pub', color: '#1565c0', icon: '🍺' } },
  IE: { zh: '爱尔兰', en: 'Ireland', abbr: '爱', unitZh: '郡', unitEn: 'counties', short: 'IE', local: { zh: '爱尔兰菜 · 酒馆', en: 'Irish · Pub', color: '#2e7d32', icon: '🍀' } },
  GR: { zh: '希腊', en: 'Greece', abbr: '希', unitZh: '大区', unitEn: 'regions', short: 'GR', local: { zh: '希腊菜 · 小酒馆', en: 'Greek · Taverna', color: '#1565c0', icon: '🫒' } },
};
const FLAG = { DE: '🇩🇪', FR: '🇫🇷', IT: '🇮🇹', ES: '🇪🇸', NL: '🇳🇱', BE: '🇧🇪', CH: '🇨🇭', AT: '🇦🇹', PT: '🇵🇹', CZ: '🇨🇿', HU: '🇭🇺', DK: '🇩🇰', SE: '🇸🇪', NO: '🇳🇴', PL: '🇵🇱', GR: '🇬🇷', HR: '🇭🇷', FI: '🇫🇮', TR: '🇹🇷', SI: '🇸🇮', MK: '🇲🇰', GE: '🇬🇪', AM: '🇦🇲', MD: '🇲🇩', BA: '🇧🇦', ME: '🇲🇪', AL: '🇦🇱', XK: '🇽🇰', CY: '🇨🇾', SK: '🇸🇰', LV: '🇱🇻', LT: '🇱🇹', BG: '🇧🇬', RO: '🇷🇴', EE: '🇪🇪', LU: '🇱🇺', IS: '🇮🇸', RS: '🇷🇸', MT: '🇲🇹', GB: '🇬🇧', IE: '🇮🇪' };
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
  const shops = (MARKERS[c.id] || []).filter((s) => (s.google?.rating ?? 0) > DEFAULT_MIN_RATING).map((s) => ({ ...s, cityId: c.id, cityName: c.name, cityNameEn: c.nameEn, cc: c.country || 'DE', uid: `${c.id}:${s.id}` }));
  return { ...c, shops };
});
const ALL = cities.flatMap((c) => c.shops);
// everything below works on the current country only
const cityCountry = (c) => c.country || 'DE';
const CC = () => cities.filter((c) => cityCountry(c) === country);
let SHOPS = [];
const catsHere = () => new Set(pool().map((s) => s.category));
const byUid = new Map(ALL.map((s) => [s.uid, s]));

const state = { cats: new Set(Object.keys(CATS)), q: [], high: false, active: null, guide: null, search: null };
// shops the map and list work on: the current country, or the cross-country search hits
const pool = () => (state.search ? state.search.pool : SHOPS);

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
  m.on('click', () => pick(s.uid, { fly: isMobile() }));
  markers.set(s.uid, m);
}

const stars = (r) => `<span class="rating">★ ${r.toFixed(1)}</span>`;
const title = (s, sep = ' ') => (s.nameZh && !EN() ? `${s.nameZh}${sep}${s.name}` : s.name);

// per-shop search fields (normalised once); see search.js for the weights
const DEFAULT_LOCAL = { zh: '本地菜', en: 'Local' };
const dishText = (ds) => norm(ds.flatMap((d) => [d.name, d.nameEn, d.orig]).join(' '));
const ix = (s) => {
  if (s._ix) return s._ix;
  const cat = s.category === 'local' ? COUNTRIES[s.cc]?.local || DEFAULT_LOCAL : CATS[s.category];
  return (s._ix = {
    name: norm(`${s.name} ${s.nameZh || ''}`),
    must: dishText(s.dishes.filter((d) => d.must)),
    dish: dishText(s.dishes.filter((d) => !d.must)),
    cuis: norm([s.cuisine, s.en?.cuisine, s.michelin, s.en?.michelin, cat.zh, cat.en, s.note, s.en?.note].join(' ')),
    city: norm([s.cityName, s.cityNameEn, COUNTRIES[s.cc]?.zh, COUNTRIES[s.cc]?.en].join(' ')),
  });
};
const hayOf = (s) => (s._hay ??= `${Object.values(ix(s)).join(' ')} ${norm(s.address)}`);
const guideHit = (s, g) => s.cityId === g.city && g.ids.has(s.id);
function matches(s) {
  if (state.guide) return guideHit(s, state.guide);
  if (!state.cats.has(s.category)) return false;
  if (state.high && !(s.google?.rating >= 4.6)) return false;
  if (state.q.length && !state.q.every((w) => hits(hayOf(s), w))) return false;
  return true;
}

// ---- city must-eat guide (src/data/guides.json, written by scripts/guides.py) ----
let GUIDES = null;
import('./data/guides.json').then((m) => { GUIDES = m.default; renderGuide(); });
function renderGuide() {
  const el = $('#guide');
  const id = $('#city').value;
  const g = GUIDES?.[id];
  if (!g || state.search) { el.hidden = true; el.innerHTML = ''; return; }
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
  cluster.addLayers(pool().filter(matches).map((s) => markers.get(s.uid)));
}

function itemHtml(s, extra = '') {
  const c = CATS[s.category];
  const musts = s.dishes.filter((d) => d.must).map(dishName);
  const must = musts.length ? `★ ${musts.join(' · ')}` : `${T().rec}${s.dishes.map(dishName).join(' · ')}`;
  const where = EN() ? s.cityNameEn : s.cityName;
  return `<li class="item${state.active === s.uid ? ' active' : ''}" data-id="${s.uid}" style="--c:${c.color}">
        <div class="item-top"><b>${esc(title(s))}</b>${s.google ? stars(s.google.rating) : ''}</div>
        ${s.michelin ? `<div class="michelin">✿ ${esc(f(s, 'michelin'))}</div>` : ''}
        <div class="item-meta">${c.icon} ${esc(where)} · ${esc(f(s, 'cuisine'))} · ${esc(s.price)}${extra}</div>
        <div class="item-must">${esc(must)}</div>
      </li>`;
}

function renderList() {
  if (state.search) return renderSearchList();
  const hit = SHOPS.filter(matches);
  const bounds = map.getBounds();
  const searching = !!state.q.length || !!state.guide;
  const shown = (searching ? hit : hit.filter((s) => bounds.contains([s.lat, s.lng]))).sort((a, b) => (b.google?.rating ?? 0) - (a.google?.rating ?? 0));
  $('#count').textContent = shown.length;
  if (state.guide) $('#scope').innerHTML = `${esc(state.guide.label)} · ${T().guideCount(shown.length)} <button class="gclear" aria-label="${T().close}">×</button>`;
  else $("#scope").textContent = state.q.length ? T().results(shown.length) : T().inView(shown.length, hit.length);
  $('#list').innerHTML =
    shown
      .slice(0, LIST_LIMIT)
      .map((s) => itemHtml(s))
      .join('') || `<li class="empty">${searching ? T().none : T().noneHere}</li>`;
}

function render() {
  renderSearchFilters();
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

// ---- cross-country food search (top bar) ----
const SEARCH_LIMIT = 200;
let here = null; // {lat,lng} once the visitor shares their location
const cityById = new Map(cities.map((c) => [c.id, c]));
// city / region names in the query (in the selected country) narrow the area instead of being matched as text.
// Whole names only, longest first: in Ireland "都柏林" is taken as Dublin before "柏林" could ever match.
function splitPlaces(q) {
  const byName = new Map();
  const regionShort = (z) => String(z || '').replace(/(自治区|大区|地区|州|省|郡|县|区)$/, '');
  for (const c of CC()) for (const nm of [c.name, c.nameEn, c.id, c.stateZh, regionShort(c.stateZh), c.stateEn]) {
    const n = norm(nm);
    if (n.length >= 2) (byName.get(n) || byName.set(n, new Set()).get(n)).add(c.id);
  }
  let rest = ` ${norm(q)} `;
  const places = new Set();
  for (const n of [...byName.keys()].sort((a, b) => b.length - a.length)) {
    const pat = CJK.test(n) ? n : ` ${n} `;
    if (!rest.includes(pat)) continue;
    for (const id of byName.get(n)) places.add(id);
    rest = rest.split(pat).join(' ');
  }
  return { places: places.size ? places : null, rest: rest.trim() };
}
function computeSearch() {
  const S = state.search;
  const cur = $('#city').value;
  let src = SHOPS;
  if (S.scope === 'city') src = cur === 'all' ? SHOPS : cityById.get(cur)?.shops || SHOPS;
  else if (S.scope === 'near' && here) src = SHOPS.filter((s) => km(s, here) <= 5);
  if (S.places) src = src.filter((s) => S.places.has(s.cityId));
  const info = new Map();
  for (const s of src) {
    if (S.mich && !s.michelin) continue;
    if (S.price && s.price !== S.price) continue;
    const fs = S.words.length ? fieldScore(ix(s), S.words) : 1;
    if (fs) info.set(s.uid, { rel: fs * 2 + quality(s), d: here ? km(s, here) : 0 });
  }
  S.info = info;
  S.pool = src.filter((s) => info.has(s.uid));
}
const fitShops = (list, animate = true) => {
  if (!list.length) return;
  const b = L.latLngBounds(list.map((s) => [s.lat, s.lng]));
  if (animate) map.flyToBounds(b, { ...fitPad(), maxZoom: 15, duration: 0.7 });
  else map.fitBounds(b, { ...fitPad(), maxZoom: 15 });
};
function runSearch(q, { animate = true } = {}) {
  q = q.trim();
  if (!q) return exitSearch();
  const prev = state.search || { scope: 'country', mich: false, price: '', sort: 'rel' };
  const { places, rest } = splitPlaces(q);
  state.search = { ...prev, q, places, words: expand(rest), msg: '' };
  state.guide = null;
  state.cats = new Set(Object.keys(CATS));
  computeSearch();
  $('#gq').value = q;
  $('#gsearch').classList.add('has');
  hideSuggest();
  $('#card').hidden = true;
  if (state.active) setActiveIcon(state.active, false);
  state.active = null;
  history.replaceState(null, '', `#${country.toLowerCase()}/search=${encodeURIComponent(q)}`);
  render();
  setPanel(true);
  fitShops(pool().filter(matches), animate);
}
function refreshSearch({ fit = true } = {}) {
  computeSearch();
  render();
  if (fit) fitShops(pool().filter(matches));
}
// leave search mode without moving the map (used before switching country/city)
function dropSearch() {
  if (!state.search) return;
  state.search = null;
  state.cats = new Set(Object.keys(CATS));
  $('#gq').value = '';
  $('#gsearch').classList.remove('has', 'open');
  hideSuggest();
}
function exitSearch() {
  dropSearch();
  render();
  showCity($('#city').value);
}
function renderSearchFilters() {
  const el = $('#sfilters');
  const S = state.search;
  el.hidden = !S;
  if (!S) { el.innerHTML = ''; return; }
  const t = T();
  const cur = $('#city').value;
  const scopes = [['country', `${FLAG[country]} ${t.sCountry()}`], ...(cur !== 'all' ? [['city', cityLabel(cityById.get(cur)).split(' ')[0]]] : []), ['near', `📍 ${t.sNear}`]];
  el.innerHTML = `<div class="seg">${scopes.map(([v, l]) => `<button data-scope="${v}" class="${S.scope === v ? 'on' : ''}">${esc(l)}</button>`).join('')}</div>
    <div class="srow"><button class="stog${S.mich ? ' on' : ''}" data-mich>${t.sMich}</button>
    <select data-k="price" aria-label="price"><option value="">${t.sPrice}</option>${['€', '€€', '€€€', '€€€€'].map((p) => `<option${S.price === p ? ' selected' : ''}>${p}</option>`).join('')}</select>
    <select data-k="sort" aria-label="sort">${[['rel', t.sRel], ['rating', t.sRating], ['count', t.sCount]].map(([v, l]) => `<option value="${v}"${S.sort === v ? ' selected' : ''}>${l}</option>`).join('')}</select></div>`;
}
function renderSearchList() {
  const S = state.search;
  const t = T();
  const shown = pool().filter(matches);
  const key = { rel: (s) => S.info.get(s.uid).rel, rating: (s) => s.google?.rating ?? 0, count: (s) => s.google?.count ?? 0 }[S.sort];
  if (S.scope === 'near') shown.sort((a, b) => S.info.get(a.uid).d - S.info.get(b.uid).d);
  else shown.sort((a, b) => key(b) - key(a) || (b.google?.rating ?? 0) - (a.google?.rating ?? 0));
  $('#count').textContent = shown.length;
  const nc = new Set(shown.map((s) => s.cityId)).size;
  $('#scope').innerHTML = `${S.msg ? `<span class="smsg">${esc(S.msg)}</span><br>` : ''}${esc(t.sSum(S.q, shown.length, nc))} <button class="gclear sclear" aria-label="${t.close}">×</button>`;
  const top = shown.slice(0, SEARCH_LIMIT);
  let html = '';
  if (S.scope === 'near') html = top.map((s) => itemHtml(s, ` · ${S.info.get(s.uid).d.toFixed(1)} km`)).join('');
  else if (S.sort === 'rel' && nc > 1) {
    // group by city, best city first
    const groups = new Map();
    for (const s of top) (groups.get(s.cityId) || groups.set(s.cityId, []).get(s.cityId)).push(s);
    for (const [id, list] of groups) {
      const c = cityById.get(id);
      const all = shown.filter((s) => s.cityId === id).length;
      html += `<li class="grp" data-grp="${id}">${esc(EN() ? c.nameEn : c.name)} <em>${all}</em></li>` + list.map((s) => itemHtml(s)).join('');
    }
  } else html = top.map((s) => itemHtml(s)).join('');
  $('#list').innerHTML = html || `<li class="empty">${t.sNone}</li>`;
}
// open a shop from search results: follow it into its country/city so the rest of the UI matches
function pick(uid, opts) {
  const s = byUid.get(uid);
  if (!s) return;
  if (state.search) {
    if (s.cc !== country) {
      const cats = state.cats;
      setCountry(s.cc);
      state.cats = cats;
      applyLang();
      renderChips();
    }
    $('#city').value = s.cityId;
    renderSearchFilters();
  }
  openCard(uid, opts);
}
$('#sfilters').addEventListener('click', (e) => {
  const S = state.search;
  const b = e.target.closest('button');
  if (!S || !b) return;
  if (b.dataset.scope === 'near') {
    if (!navigator.geolocation) { S.msg = T().sNearFail; S.scope = 'country'; return refreshSearch(); }
    navigator.geolocation.getCurrentPosition(
      (p) => { here = { lat: p.coords.latitude, lng: p.coords.longitude }; S.scope = 'near'; computeSearch(); S.msg = S.pool.length ? '' : T().sNearEmpty; render(); if (S.pool.length) fitShops(S.pool); else map.flyTo([here.lat, here.lng], 13); },
      () => { S.msg = T().sNearFail; S.scope = 'country'; refreshSearch(); },
      { timeout: 10000, maximumAge: 600000 },
    );
    return;
  }
  S.msg = '';
  if (b.dataset.scope) S.scope = b.dataset.scope;
  if ('mich' in b.dataset) S.mich = !S.mich;
  refreshSearch();
});
$('#sfilters').addEventListener('change', (e) => {
  const S = state.search;
  const k = e.target.dataset.k;
  if (!S || !k) return;
  S[k] = e.target.value;
  refreshSearch({ fit: k !== 'sort' });
});
$('#scope').addEventListener('click', (e) => { if (e.target.closest('.sclear')) exitSearch(); });

// ---- live suggestions ----
let DISHES = null; // normalised dish name → {zh, en, n}, for the current country
let DISHES_FOR = '';
function dishDict() {
  if (DISHES && DISHES_FOR === country) return DISHES;
  DISHES = new Map();
  DISHES_FOR = country;
  for (const s of SHOPS) {
    const seen = new Set();
    for (const d of s.dishes) {
      const k = norm(d.name);
      if (!k || seen.has(k) || k.length > 24) continue;
      seen.add(k);
      const e = DISHES.get(k) || DISHES.set(k, { zh: d.name, en: d.nameEn || d.name, n: 0 }).get(k);
      e.n++;
    }
  }
  return DISHES;
}
const countHits = (words, places = null) => {
  let n = 0;
  const cs = new Set();
  for (const s of SHOPS) if ((!places || places.has(s.cityId)) && (!words.length || fieldScore(ix(s), words))) { n++; cs.add(s.cityId); }
  return { n, c: cs.size };
};
let sugg = [];
let sIdx = -1;
function buildSuggest(q) {
  const n = norm(q);
  if (!n) return [];
  const t = T();
  const out = [];
  const { places, rest } = splitPlaces(q);
  const words = expand(rest);
  // the food itself, via synonym groups
  const groups = !places && words.length === 1 ? words[0].groups.slice(0, 3) : [];
  for (const i of groups) {
    const g = groupLabel(i);
    const label = EN() ? g.en : g.zh;
    const r = countHits(expand(label), places);
    if (r.n) out.push({ k: 'q', v: label, html: `${esc(g.zh)} <small>${esc(g.en)}</small>`, sub: t.sShops(r.n, r.c) });
  }
  if (!out.some((o) => norm(o.v) === n)) {
    const r = countHits(words, places);
    if (r.n) out.unshift({ k: 'q', v: q.trim(), html: esc(t.sGo(q.trim())), sub: t.sShops(r.n, r.c) });
  }
  // dish names on menus
  const seen = new Set(out.map((o) => norm(o.v)));
  const ds = [...dishDict()].filter(([k, d]) => d.n > 1 && k.includes(n) && !seen.has(k)).sort((a, b) => b[1].n - a[1].n).slice(0, 3);
  for (const [, d] of ds) out.push({ k: 'dish', v: EN() ? d.en : d.zh, html: esc(EN() ? d.en : d.zh), sub: t.guideCount(d.n) });
  // cities
  for (const c of CC().filter((c) => norm(`${c.name} ${c.nameEn} ${c.id}`).includes(n) && c.shops.length).slice(0, 3))
    out.push({ k: 'city', id: c.id, html: esc(cityLabel(c)), sub: t.guideCount(c.shops.length) });
  // must-eat guides
  if (GUIDES) {
    const gs = [];
    for (const [id, g] of Object.entries(GUIDES)) g.eat.forEach((d, i) => { if (cityCountry(cityById.get(id) || {}) === country && cityById.has(id) && norm(`${d.zh} ${d.en}`).includes(n)) gs.push({ id, i, d }); });
    for (const { id, i, d } of gs.slice(0, 3)) out.push({ k: 'guide', id, i, html: `${d.icon} ${esc(EN() ? d.en : d.zh)}`, sub: esc(EN() ? cityById.get(id).nameEn : cityById.get(id).name) });
  }
  // shops by name
  const shops = (words.length ? SHOPS : []).filter((s) => (!places || places.has(s.cityId)) && words.every((w) => hits(ix(s).name, w))).sort((a, b) => quality(b) - quality(a)).slice(0, 4);
  for (const s of shops) out.push({ k: 'shop', uid: s.uid, html: esc(title(s)), sub: `${esc(EN() ? s.cityNameEn : s.cityName)} ★${s.google?.rating?.toFixed(1) ?? ''}` });
  return out.slice(0, 14);
}
function showSuggest() {
  const el = $('#suggest');
  sugg = buildSuggest($('#gq').value);
  sIdx = -1;
  if (!sugg.length) return hideSuggest();
  const k = T().sKinds;
  el.innerHTML = sugg.map((o, i) => `<li data-i="${i}" class="sg sg-${o.k}"><span class="sk">${k[o.k]}</span><span class="sv">${o.html}</span><small>${o.sub || ''}</small></li>`).join('');
  el.hidden = false;
}
function hideSuggest() { $('#suggest').hidden = true; sIdx = -1; }
function choose(o) {
  hideSuggest();
  if (o.k === 'q' || o.k === 'dish') return runSearch(o.v);
  const id = o.k === 'shop' ? byUid.get(o.uid).cityId : o.id;
  const c = cityById.get(id);
  dropSearch();
  $('#gq').blur();
  if ((c.country || 'DE') !== country) setCountry(c.country || 'DE');
  applyLang();
  $('#city').value = id;
  showCity(id, { animate: o.k !== 'shop' });
  render();
  if (o.k === 'guide') setGuide(o.i);
  if (o.k === 'shop') openCard(o.uid);
  if (isMobile() && o.k !== 'shop') setPanel(o.k === 'guide');
}
let sTimer = 0;
$('#gq').addEventListener('input', () => { clearTimeout(sTimer); sTimer = setTimeout(showSuggest, 120); });
$('#gq').addEventListener('focus', () => { if ($('#gq').value.trim()) showSuggest(); });
$('#gq').addEventListener('keydown', (e) => {
  const items = [...$('#suggest').querySelectorAll('li')];
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    if ($('#suggest').hidden) showSuggest();
    if (!items.length) return;
    e.preventDefault();
    const n = items.length;
    sIdx = e.key === 'ArrowDown' ? (sIdx + 1 >= n ? -1 : sIdx + 1) : sIdx < 0 ? n - 1 : sIdx - 1;
    items.forEach((li, i) => li.classList.toggle('act', i === sIdx));
    items[sIdx]?.scrollIntoView({ block: 'nearest' });
  } else if (e.key === 'Enter') {
    e.preventDefault();
    clearTimeout(sTimer);
    if (sIdx >= 0 && sugg[sIdx]) choose(sugg[sIdx]);
    else runSearch($('#gq').value);
    $('#gq').blur();
  } else if (e.key === 'Escape') {
    if (!$('#suggest').hidden) hideSuggest();
    else if (state.search) exitSearch();
    else $('#gq').blur();
  }
});
$('#gq').addEventListener('blur', () => setTimeout(() => { hideSuggest(); if (!state.search && !$('#gq').value) $('#gsearch').classList.remove('open'); }, 150));
$('#suggest').addEventListener('pointerdown', (e) => e.preventDefault());
$('#suggest').addEventListener('click', (e) => { const li = e.target.closest('[data-i]'); if (li) { choose(sugg[+li.dataset.i]); $('#gq').blur(); } });
$('#gqx').addEventListener('click', () => { if (state.search) exitSearch(); else { $('#gq').value = ''; hideSuggest(); $('#gsearch').classList.remove('has', 'open'); } });
$('#gqBtn').addEventListener('click', () => { $('#gsearch').classList.add('open'); $('#gq').focus(); });
$('#gq').addEventListener('input', () => $('#gsearch').classList.toggle('has', !!$('#gq').value));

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
$('#q').addEventListener('input', (e) => { state.q = expand(e.target.value); render(); });
$('#mustOnly').addEventListener('change', (e) => { state.high = e.target.checked; render(); });
$('#list').addEventListener('click', (e) => {
  const li = e.target.closest('[data-id]');
  if (li) return pick(li.dataset.id);
  const g = e.target.closest('[data-grp]');
  if (g) fitShops(pool().filter((s) => s.cityId === g.dataset.grp && matches(s)));
});
$('#card').addEventListener('click', (e) => { if (e.target.closest('.close')) closeCard(); });
$('#listToggle').addEventListener('click', () => setPanel(!$('#panel').classList.contains('open')));
$('#grab').addEventListener('click', () => setPanel(false));
map.on('click', () => { if (!$('#card').hidden) closeCard(); if (isMobile()) setPanel(false); });
map.on('moveend', renderList);
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape' || e.target === $('#gq')) return;
  if (!$('#card').hidden) closeCard();
  else if (state.search) exitSearch();
});

$('#city').addEventListener('change', (e) => {
  const S = state.search;
  if (S && (S.scope === 'city' || S.scope === 'country')) { S.scope = e.target.value === 'all' ? 'country' : 'city'; return refreshSearch(); }
  if (S) dropSearch();
  showCity(e.target.value);
  render();
});

// static UI text in the current language
function applyLang() {
  const t = T();
  document.documentElement.lang = t.htmlLang;
  document.title = lang === 'en' ? `${C().en} Food Map` : `${C().zh}美食地图 · ${C().en} Food Map`;
  $('#brandTitle').textContent = t.title();
  $('#ctry').innerHTML = Object.entries(COUNTRIES).filter(([k]) => HAS.has(k)).map(([k, v]) => `<option value="${k}"${k === country ? ' selected' : ''}>${FLAG[k]} ${EN() ? v.en : v.zh}</option>`).join('');
  $('#listLabel').textContent = t.list;
  $('#q').placeholder = t.search;
  $('#gq').placeholder = t.gsearch();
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
  SHOPS = CC().flatMap((c) => c.shops);
  state.cats = new Set(Object.keys(CATS));
  state.guide = null;
  localStorage.setItem('country', country);
}
$('#ctry').addEventListener('change', (e) => {
  if (e.target.value === country) return;
  dropSearch();
  setCountry(e.target.value);
  closeCard();
  $('#city').value = 'all';
  applyLang();
  showCity('all');
  render();
});

// #paris → that city's country; #fr / #de → whole country; #it/search=拉面 → food search in Italy; otherwise the last country used
let startQ = null;
let hash = location.hash.slice(1).toLowerCase();
try { const m = decodeURIComponent(location.hash.slice(1)).match(/^(?:([a-z]{2})\/)?search=(.*)$/i); if (m) { startQ = m[2]; hash = (m[1] || '').toLowerCase(); } } catch {}
const startCity = cities.find((c) => c.id === hash);
setCountry(startCity ? cityCountry(startCity) : hash.toUpperCase() in COUNTRIES ? hash.toUpperCase() : localStorage.getItem('country') || 'DE');
const startId = startCity?.id || 'all';
applyLang();
if (!isMobile()) setPanel(true);
showCity(startId, { animate: false });
render();
if (startQ) runSearch(startQ, { animate: false });

// show name labels when zoomed in enough
const syncLabels = () => document.getElementById('map').classList.toggle('show-labels', map.getZoom() >= 16);
map.on('zoomend', syncLabels);
syncLabels();
