// Food search: normalisation, synonym expansion and scoring. Pure functions, no DOM.
import GROUPS from './synonyms.js';

const FOLD = { ø: 'o', æ: 'ae', œ: 'oe', ß: 'ss', ł: 'l', đ: 'd', ı: 'i' };
export const norm = (s) =>
  String(s ?? '')
    .toLowerCase()
    .replace(/[øæœßłđı]/g, (c) => FOLD[c])
    .normalize('NFD')
    .replace(/\p{M}/gu, '')
    .replace(/[^\p{L}\p{N}]+/gu, ' ')
    .trim();

export const CJK = /[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/;
const NG = GROUPS.map((g) => [...new Set(g.map(norm).filter(Boolean))]);
const reEsc = (t) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// short Latin words match whole words only (pho ≠ phone, cod ≠ code); everything else is a substring match
function matcher(t) {
  if (!CJK.test(t) && t.length <= 4) {
    const re = new RegExp(`(?:^| )${reEsc(t)}(?:s|es)?(?: |$)`);
    return (h) => re.test(h);
  }
  return (h) => h.includes(t);
}

const minPrefix = (w) => (CJK.test(w) ? 2 : 3);
// indices of synonym groups a typed word belongs to (exact term, or the start of a term once long enough)
export function groupsFor(w) {
  const out = [];
  NG.forEach((g, i) => {
    if (g.some((t) => t === w || (w.length >= minPrefix(w) && t.startsWith(w)))) out.push(i);
  });
  return out;
}
export const groupLabel = (i) => {
  const g = GROUPS[i];
  return { zh: g.find((t) => CJK.test(t)) || g[0], en: g.find((t) => !CJK.test(t)) || g[0] };
};

// query → words; each word is an OR over its synonyms, and a shop must match every word
export function expand(q) {
  const n = norm(q);
  if (!n) return [];
  const words = n.includes(' ') && groupsFor(n).length ? [n] : n.split(' ');
  return words.map((w) => {
    const groups = groupsFor(w);
    const terms = [...new Set([w, ...groups.flatMap((i) => NG[i])])];
    return { w, groups, terms, fns: terms.map(matcher) };
  });
}

export const hits = (text, word) => word.fns.some((f) => f(text));

// field weights: where the word was found says how relevant the shop is
// (place names are not scored here: main.js turns them into an area filter, so 柏林 never matches 都柏林)
const W = [['name', 6], ['must', 5], ['dish', 4], ['cuis', 3]];
export function fieldScore(ix, words) {
  let sum = 0;
  for (const w of words) {
    let best = 0;
    for (const [k, v] of W) if (hits(ix[k], w)) { best = v; break; }
    if (!best) return 0;
    sum += best;
  }
  return sum;
}

export const quality = (s) =>
  (s.google?.rating ?? 0) + 0.15 * Math.log10(1 + (s.google?.count ?? 0)) + (/星|star/i.test(s.michelin || '') ? 0.6 : s.michelin ? 0.2 : 0);

// distance in km
export function km(a, b) {
  const r = Math.PI / 180;
  const x = (b.lng - a.lng) * r * Math.cos(((a.lat + b.lat) / 2) * r);
  const y = (b.lat - a.lat) * r;
  return Math.sqrt(x * x + y * y) * 6371;
}
