import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import './style.css';
import cities from './data/cities/index.json';

const cityFiles = import.meta.glob('./data/cities/*.json');
const CATS = {
  japanese: { label: '日韩 · 亚洲', color: '#c8553d', icon: '🍜' },
  chinese: { label: '中餐', color: '#a4243b', icon: '🥟' },
  german: { label: '德国菜 · 啤酒屋', color: '#9a6a1f', icon: '🍺' },
  world: { label: '西餐 · 各国', color: '#2f6690', icon: '🍝' },
  fine: { label: '米其林星级', color: '#7a5c1e', icon: '🍽️' },
  cafe: { label: '咖啡 · 甜点', color: '#3f7d5c', icon: '☕' },
  bar: { label: '酒吧 · 饮品', color: '#6b3fa0', icon: '🍸' },
};
// Only shops rated strictly above this on Google appear on the map (city JSON may override).
const DEFAULT_MIN_RATING = 4.0;
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const isMobile = () => matchMedia('(max-width: 720px)').matches;

const state = { city: null, cats: new Set(Object.keys(CATS)), q: '', high: false, active: null };
const markers = new Map();

const map = L.map('map', { zoomControl: false, tap: true, attributionControl: true, worldCopyJump: true });
L.control.zoom({ position: 'bottomright' }).addTo(map);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 19,
  attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
}).addTo(map);

function pinIcon(shop, active) {
  const c = CATS[shop.category];
  return L.divIcon({
    className: 'pin-wrap',
    html: `<div class="pin${active ? ' active' : ''}" style="--c:${c.color}"><span>${c.icon}</span><em>${esc(shop.nameZh || shop.name)}</em></div>`,
    iconSize: [34, 34],
    iconAnchor: [17, 34],
  });
}

function stars(r) {
  return `<span class="rating">★ ${r.toFixed(1)}</span>`;
}

function visible(shop) {
  if (!state.cats.has(shop.category)) return false;
  if (state.high && !(shop.google?.rating >= 4.6)) return false;
  if (state.q) {
    const hay = [shop.name, shop.nameZh, shop.cuisine, shop.michelin, CATS[shop.category].label, shop.address, shop.note, ...shop.dishes.map((d) => d.name)].join(' ').toLowerCase();
    if (!hay.includes(state.q)) return false;
  }
  return true;
}

function renderChips() {
  $('#chips').innerHTML = Object.entries(CATS)
    .map(([k, c]) => `<button class="chip${state.cats.has(k) ? ' on' : ''}" data-cat="${k}" style="--c:${c.color}">${c.icon} ${c.label}</button>`)
    .join('');
}

function render() {
  const shops = state.city.shops;
  let n = 0;
  for (const s of shops) {
    const m = markers.get(s.id);
    const v = visible(s);
    if (v) { n++; if (!map.hasLayer(m)) m.addTo(map); } else if (map.hasLayer(m)) m.remove();
  }
  $('#count').textContent = n;
  const order = [...shops].filter(visible).sort((a, b) => (b.google?.rating ?? 0) - (a.google?.rating ?? 0));
  $('#list').innerHTML = order
    .map((s) => {
      const c = CATS[s.category];
      const musts = s.dishes.filter((d) => d.must).map((d) => d.name);
      const must = musts.length ? `★ ${musts.join(' · ')}` : `推荐：${s.dishes.map((d) => d.name).join(' · ')}`;
      return `<li class="item${state.active === s.id ? ' active' : ''}" data-id="${s.id}" style="--c:${c.color}">
        <div class="item-top"><b>${esc(s.nameZh ? `${s.nameZh} ${s.name}` : s.name)}</b>${s.google ? stars(s.google.rating) : ''}</div>
        ${s.michelin ? `<div class="michelin">✿ ${esc(s.michelin)}</div>` : ''}
        <div class="item-meta">${c.icon} ${esc(s.cuisine)} · ${esc(s.price)} · ${esc(s.address)}</div>
        <div class="item-must">${esc(must)}</div>
      </li>`;
    })
    .join('') || '<li class="empty">没有符合条件的店</li>';
  renderChips();
}

function openCard(id, { fly = true } = {}) {
  const s = state.city.shops.find((x) => x.id === id);
  if (!s) return;
  if (state.active && markers.get(state.active)) markers.get(state.active).setIcon(pinIcon(state.city.shops.find((x) => x.id === state.active), false));
  state.active = id;
  markers.get(id).setIcon(pinIcon(s, true)).setZIndexOffset(1000);
  const c = CATS[s.category];
  const nav = `https://www.google.com/maps/dir/?api=1&destination=${s.lat},${s.lng}`;
  const x = s.xhs || {};
  $('#card').style.setProperty('--c', c.color);
  $('#card').innerHTML = `
    <button class="close" aria-label="关闭">×</button>
    <div class="card-cat">${c.icon} ${c.label} · ${esc(s.cuisine)}</div>
    <h2>${esc(s.nameZh ? `${s.nameZh} · ${s.name}` : s.name)}</h2>
    ${s.michelin ? `<div class="michelin">✿ ${esc(s.michelin)}</div>` : ''}
    <div class="card-meta">${esc(s.price)} · ${esc(s.address)}</div>
    <h3>必点 / 推荐</h3>
    <ul class="dishes">${s.dishes.map((d) => `<li class="${d.must ? 'must' : ''}">${esc(d.name)}</li>`).join('')}</ul>
    <p class="note">${esc(s.note)}</p>
    ${s.warn ? `<p class="warn">⚠ ${esc(s.warn)}</p>` : ''}
    ${s.tip ? `<p class="tip">💡 ${esc(s.tip)}</p>` : ''}
    <div class="reviews">
      ${s.google ? `<div class="rv"><span class="src g">Google</span>${stars(s.google.rating)} <small>${s.google.count.toLocaleString()} 条评价 · ${esc(s.google.checked)} 查询</small></div>` : ''}
      ${s.google?.topics?.length ? `<div class="mentions g">${s.google.topics.slice(0, 6).map((m) => `<span>${esc(m)}</span>`).join('')}</div>` : ''}
      <div class="rv"><span class="src x">小红书</span>${x.summary ? `<span>${esc(x.summary)}</span>` : '<small>点下方按钮看最新笔记</small>'}</div>
      ${x.mentions?.length ? `<div class="mentions">${x.mentions.map((m) => `<span>${esc(m)}</span>`).join('')}</div>` : ''}
    </div>
    <div class="actions">
      <a href="${esc(s.google?.url)}" target="_blank" rel="noopener">谷歌地图</a>
      <a href="${esc(x.searchUrl)}" target="_blank" rel="noopener">小红书</a>
      <a class="primary" href="${nav}" target="_blank" rel="noopener">导航</a>
    </div>`;
  $('#card').hidden = false;
  if (isMobile()) setPanel(false);
  if (fly) {
    const z = Math.max(map.getZoom(), 16);
    const pt = map.project([s.lat, s.lng], z);
    if (isMobile()) pt.y += 140; // keep pin above bottom card
    else pt.x -= 0;
    map.flyTo(map.unproject(pt, z), z, { duration: 0.6 });
  }
  render();
}

function closeCard() {
  $('#card').hidden = true;
  if (state.active) {
    const s = state.city.shops.find((x) => x.id === state.active);
    markers.get(state.active)?.setIcon(pinIcon(s, false)).setZIndexOffset(0);
  }
  state.active = null;
  render();
}

function setPanel(open) {
  $('#panel').classList.toggle('open', open);
  $('#listToggle').setAttribute('aria-expanded', open);
  if (open && isMobile()) $('#card').hidden = true;
}

async function loadCity(id) {
  const mod = await cityFiles[`./data/cities/${id}.json`]();
  const raw = mod.default;
  const min = raw.minRating ?? DEFAULT_MIN_RATING;
  const city = { ...raw, shops: raw.shops.filter((s) => (s.google?.rating ?? 0) > min) };
  state.city = city;
  state.active = null;
  for (const m of markers.values()) m.remove();
  markers.clear();
  for (const s of city.shops) {
    const m = L.marker([s.lat, s.lng], { icon: pinIcon(s, false), title: s.name, riseOnHover: true });
    m.on('click', () => openCard(s.id, { fly: isMobile() }));
    markers.set(s.id, m);
  }
  const b = L.latLngBounds(city.shops.map((s) => [s.lat, s.lng]));
  map.fitBounds(b, isMobile() ? { padding: [30, 30], paddingTopLeft: [20, 110] } : { paddingTopLeft: [400, 100], paddingBottomRight: [40, 40] });
  $('#credits').innerHTML = `${esc(city.name)} · 共 ${city.shops.length} 家（只收谷歌评分高于 ${min.toFixed(1)} 的店）· 更新于 ${esc(city.updated)}<br>评分为查询时快照，菜品来自网络口碑汇总，出发前请在地图上确认营业时间。`;
  $('#card').hidden = true;
  history.replaceState(null, '', `#${id}`);
  render();
}

// events
$('#chips').addEventListener('click', (e) => {
  const b = e.target.closest('[data-cat]');
  if (!b) return;
  const k = b.dataset.cat;
  if (state.cats.size === Object.keys(CATS).length) state.cats = new Set([k]);
  else if (state.cats.has(k)) { state.cats.delete(k); if (!state.cats.size) state.cats = new Set(Object.keys(CATS)); }
  else state.cats.add(k);
  render();
});
$('#q').addEventListener('input', (e) => { state.q = e.target.value.trim().toLowerCase(); render(); });
$('#mustOnly').addEventListener('change', (e) => { state.high = e.target.checked; render(); });
$('#list').addEventListener('click', (e) => { const li = e.target.closest('[data-id]'); if (li) openCard(li.dataset.id); });
$('#card').addEventListener('click', (e) => { if (e.target.closest('.close')) closeCard(); });
$('#listToggle').addEventListener('click', () => setPanel(!$('#panel').classList.contains('open')));
$('#grab').addEventListener('click', () => setPanel(false));
map.on('click', () => { if (!$('#card').hidden) closeCard(); if (isMobile()) setPanel(false); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeCard(); });
$('#city').innerHTML = cities.map((c) => `<option value="${c.id}">${esc(c.name)} ${esc(c.nameEn)}</option>`).join('');
$('#city').addEventListener('change', (e) => loadCity(e.target.value));

const start = cities.find((c) => c.id === location.hash.slice(1))?.id || cities[0].id;
$('#city').value = start;
if (!isMobile()) setPanel(true);
loadCity(start);

// show name labels when zoomed in enough
const syncLabels = () => document.getElementById('map').classList.toggle('show-labels', map.getZoom() >= 16);
map.on('zoomend', syncLabels);
syncLabels();
