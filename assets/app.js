/* JUZ40 сұрақ конструкторы */
(() => {
const $ = s => document.querySelector(s);
const LS = 'juz40-qgen-v1';
/* subjects: each has its own weeks list, data files and slide theme */
const SUBJ = {
  inf: {name: 'Информатика', short: 'Информатика', file: w => `data/w${pad(w)}.js`, key: w => w, weeks: () => window.WEEKS, cls: '', icon: 'assets/icon.png', topics: () => window.ITOPICS, tpWeek: true},
  hist: {name: 'Қазақстан тарихы', short: 'Тарих', file: w => `data/hist/h${pad(w)}.js`, key: w => 'h' + w, weeks: () => window.HWEEKS, cls: 'hist', icon: 'assets/icon_hist.png', eras: () => window.HERAS},
  math: {name: 'Математика', short: 'Математика', file: w => `data/math/m${pad(w)}.js`, key: w => 'm' + w, weeks: () => window.MWEEKS, cls: 'math', icon: 'assets/icon_math.png', tex: true},
  bio: {name: 'Биология', short: 'Биология', file: w => `data/bio/b${pad(w)}.js`, key: w => 'b' + w, weeks: () => window.BWEEKS, cls: 'bio', icon: 'assets/icon_bio.png'},
  chem: {name: 'Химия', short: 'Химия', file: w => `data/chem/c${pad(w)}.js`, key: w => 'c' + w, weeks: () => window.CWEEKS, cls: 'chem', icon: 'assets/icon_chem.png'},
  msav: {name: 'Математикалық сауаттылық', short: 'МатСауат', file: w => `data/ms/s${pad(w)}.js`, key: w => 's' + w, weeks: () => window.SWEEKS, cls: 'ms', icon: 'assets/icon_ms.png', ftex: true, topics: () => window.STOPICS},
  geom: {name: 'Геометрия', short: 'Геометрия', file: w => `data/geom/g${pad(w)}.js`, key: w => 'g' + w, weeks: () => window.GWEEKS, cls: 'geom', icon: 'assets/icon_geom.png', tex: true, mixed: true},
  geo: {name: 'География', short: 'География', file: w => `data/geo/e${pad(w)}.js`, key: w => 'e' + w, weeks: () => window.EWEEKS, cls: 'geo', icon: 'assets/icon_geo.png'},
  wh: {name: 'Дүниежүзі тарихы', short: 'Д.Тарих', file: w => `data/wh/d${pad(w)}.js`, key: w => 'd' + w, weeks: () => window.DWEEKS, cls: 'wh', icon: 'assets/icon_wh.png', eras: () => window.DERAS},
  adeb: {name: 'Қазақ әдебиеті', short: 'Әдебиет', file: w => `data/adeb/a${pad(w)}.js`, key: w => 'a' + w, weeks: () => window.AWEEKS, cls: 'adeb', icon: 'assets/icon_adeb.png', topics: () => window.ATOPICS, tpName: 'Шығармалар бойынша', tpHead: '1. Шығармалар', tpWord: 'шығарма'},
  kaz: {name: 'Қазақ тілі', short: 'Қазақ тілі', file: w => `data/kaz/k${pad(w)}.js`, key: w => 'k' + w, weeks: () => window.KWEEKS, cls: 'kaz', icon: 'assets/icon_kaz.png'},
  law: {name: 'Құқық негіздері', short: 'Құқық', file: w => `data/law/l${pad(w)}.js`, key: w => 'l' + w, weeks: () => window.LWEEKS, cls: 'law', icon: 'assets/icon_law.png'},
  phys: {name: 'Физика', short: 'Физика', file: w => `data/phys/p${pad(w)}.js`, key: w => 'p' + w, weeks: () => window.PWEEKS, cls: 'phys', icon: 'assets/icon_phys.png', tex: true, mixed: true},
  rus: {name: 'Русский язык', short: 'Орыс тілі', file: w => `data/rus/r${pad(w)}.js`, key: w => 'r' + w, weeks: () => window.RWEEKS, cls: 'rus', icon: 'assets/icon_rus.png'},
  eng: {name: 'Ағылшын тілі', short: 'Ағылшын тілі', file: w => `data/eng/n${pad(w)}.js`, key: w => 'n' + w, weeks: () => window.NWEEKS, cls: 'eng', icon: 'assets/icon_eng.png'},
  lit: {name: 'Русская литература', short: 'Литература', file: w => `data/lit/t${pad(w)}.js`, key: w => 't' + w, weeks: () => window.TWEEKS, cls: 'lit', icon: 'assets/icon_lit.png'}
};
/* all subjects on the home page; only those in SUBJ are ready */
const HOME = [['math', 'Математика', '∑'], ['inf', 'Информатика', '</>'], ['hist', 'Қазақстан тарихы', '⌛'], ['bio', 'Биология', '❦'], ['chem', 'Химия', '⚗'],
  ['msav', 'Математикалық сауаттылық', '%'], ['geom', 'Геометрия', '△'],
  ['geo', 'География', '◍'], ['eng', 'Ағылшын тілі', 'Aa'], ['wh', 'Дүниежүзі тарихы', '♜'], ['law', 'Құқық', '§'],
  ['phys', 'Физика', '⚛'], ['rus', 'Орыс тілі', 'Яя'], ['lit', 'Литература', '✎'], ['kaz', 'Қазақ тілі', 'Әә'], ['adeb', 'Қазақ әдебиеті', '❧']];
const TEXMACROS = {'\\tg': '\\operatorname{tg}', '\\ctg': '\\operatorname{ctg}', '\\arctg': '\\operatorname{arctg}', '\\arcctg': '\\operatorname{arcctg}', '\\lg': '\\operatorname{lg}'};
function tex(node, src, whole) {          // render "text $math$ text" (or a whole math string) into node with KaTeX
  if (!window.katex) { node.textContent = src.replace(/\$/g, ''); return node; }
  const parts = whole ? ['', src] : src.split('$');
  parts.forEach((p, i) => {
    if (!p) return;
    if (i % 2 === 0) { node.appendChild(document.createTextNode(p)); return; }
    const sp = document.createElement('span');
    try { katex.render(p, sp, {macros: TEXMACROS, throwOnError: false, strict: 'ignore'}); } catch (e) { sp.textContent = p; }
    node.appendChild(sp);
  });
  return node;
}
const st = Object.assign({subj: 'inf', wk: {}, mode: 'week', eras: [1], tp: [1], name: '', tag: 'SMART', nA: 10, nB: 6, nC: 4, ord: 'level', fmt: 'pdf'}, JSON.parse(localStorage.getItem(LS) || '{}'));
if (!SUBJ[st.subj]) st.subj = 'inf';
if (!st.tag || !st.tag.trim()) st.tag = 'SMART';
if (!st.wk.inf) st.wk.inf = Array.isArray(st.weeks) && st.weeks.length ? st.weeks : [1];
if (!st.wk.hist) st.wk.hist = [1];
if (!st.wk.math) st.wk.math = [1];
if (!st.wk.bio) st.wk.bio = [1];
if (!st.wk.chem) st.wk.chem = [1];
if (!st.wk.msav) st.wk.msav = [1];
if (!st.wk.geom) st.wk.geom = [1];
if (!st.wk.geo) st.wk.geo = [1];
if (!st.wk.wh) st.wk.wh = [1];
if (!st.wk.adeb) st.wk.adeb = [1];
if (!st.wk.kaz) st.wk.kaz = [1];
if (!st.wk.law) st.wk.law = [1];
if (!st.wk.phys) st.wk.phys = [1];
if (!st.wk.rus) st.wk.rus = [1];
if (!st.wk.eng) st.wk.eng = [1];
if (!st.wk.lit) st.wk.lit = [1];
delete st.weeks;
const S = () => SUBJ[st.subj];
const WK = () => S().weeks();
const eraMode = () => !!SUBJ[st.subj].eras && st.mode === 'era';
const topicMode = () => !!SUBJ[st.subj].topics && st.mode === 'topic';
const TP = () => SUBJ[st.subj].topics();
const tpInfo = n => TP().find(x => x.n === n);
/* currently selected weeks (in era mode: all weeks of the chosen eras) */
function curWeeks() {
  if (eraMode()) return [...new Set(st.eras.flatMap(e => (S().eras().find(x => x.n === e) || {weeks: []}).weeks))].filter(n => !(wInfo(n) || {}).soon).sort((a, b) => a - b);
  if (topicMode()) return [...new Set(st.tp.flatMap(t => (tpInfo(t) || {weeks: []}).weeks))].sort((a, b) => a - b);
  return st.wk[st.subj].slice();
}
const wInfo = n => WK().find(x => x.n === n);
const cntOf = (n, L) => { const x = wInfo(n); return x && x.cnt ? x.cnt[L] : {A: 100, B: 60, C: 40}[L]; };
const avail = L => topicMode() ? st.tp.reduce((s, t) => s + ((tpInfo(t) || {cnt: {}}).cnt[L] || 0), 0) : curWeeks().reduce((s, n) => s + cntOf(n, L), 0);
let sel = [];          // selected items in order
let meta = null;       // {weeks, seed, cnt}
let showAll = false;
/* ---------- жинақ: бірнеше пәннен бір нұсқа ----------
   parts — әр пәннің өз бөлігі {subj, items, weeks, eras, tps, seed, cnt}; sel мен meta солардан құралады (compose) */
let combo = false, parts = [], cmotiv = 0;
const isC = () => !!(meta && meta.parts);
const sbOf = it => SUBJ[(it && it.sj) || (meta && meta.subj) || st.subj];
const partOf = it => isC() ? meta.parts.find(p => p.subj === it.sj) : meta;
const blocks = () => st.cmix !== 'mix';
function compose() {
  if (!parts.length) { sel = []; meta = null; return; }
  if (parts.length === 1) { const p = parts[0]; sel = p.items.slice(); meta = {motiv: cmotiv, subj: p.subj, weeks: p.weeks, eras: p.eras, tps: p.tps, seed: p.seed, cnt: p.cnt}; return; }
  const all = parts.flatMap(p => p.items), cnt = {A: 0, B: 0, C: 0}; all.forEach(i => cnt[i.l]++);
  sel = blocks() ? all : shuffle(all, rng((parseInt(parts[0].seed) || 1) * 104729 + all.length));
  meta = {motiv: cmotiv, parts, subj: 'inf', seed: [...new Set(parts.map(p => p.seed))].join('/'), cnt};
}
/* жинақтың атауы: long — апталармен бірге */
function setName(long) {
  if (!isC()) return `${SUBJ[meta.subj].name} · ${weeksLabel(meta.weeks, long)}`;
  return parts.map(p => SUBJ[p.subj].name + (long ? ` (${weeksLabel(p.weeks, false, p)})` : '')).join(' + ');
}

/* ---------- helpers ---------- */
const pad = n => String(n).padStart(2, '0');
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, r) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function el(tag, cls, txt) { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
function save() { localStorage.setItem(LS, JSON.stringify(st)); }
function bank(w, subj) { const sb = SUBJ[subj || st.subj]; return window.QBANK && QBANK[sb.key(w)]; }
/* ---------- password + encrypted question banks (data/**.js.enc = 12-byte IV + AES-GCM) ---------- */
const KEYLS = 'juz40-qgen-key', SALT = 'juz40-suraq/v1', ITER = 310000;
let KEY = null;
const b64 = u => btoa(String.fromCharCode(...new Uint8Array(u)));
const unb64 = t => Uint8Array.from(atob(t), c => c.charCodeAt(0));
async function deriveKey(pw) {
  const base = await crypto.subtle.importKey('raw', new TextEncoder().encode(pw), 'PBKDF2', false, ['deriveBits']);
  return crypto.subtle.deriveBits({name: 'PBKDF2', salt: new TextEncoder().encode(SALT), iterations: ITER, hash: 'SHA-256'}, base, 256);
}
async function decBuf(buf, key) {
  const k = await crypto.subtle.importKey('raw', key, 'AES-GCM', false, ['decrypt']);
  return new TextDecoder().decode(await crypto.subtle.decrypt({name: 'AES-GCM', iv: buf.slice(0, 12)}, k, buf.slice(12)));
}
async function fetchDec(url, key) {
  const r = await fetch(url + '.enc', {cache: 'no-cache'}); if (!r.ok) throw new Error(url);
  return decBuf(await r.arrayBuffer(), key || KEY);
}
async function tryKey(raw) { try { return (await fetchDec('data/lock.js', raw)) === 'JUZ40-OK'; } catch (e) { return false; } }
async function gate() {
  const saved = localStorage.getItem(KEYLS);
  if (saved) { const raw = unb64(saved); if (await tryKey(raw)) { KEY = raw; return; } localStorage.removeItem(KEYLS); }
  const g = $('#gate'); g.hidden = false; const inp = $('#gpw'), err = $('#gerr'); inp.focus();
  await new Promise(done => {
    $('#gform').onsubmit = async e => {
      e.preventDefault(); err.textContent = 'Тексерілуде…';
      const raw = new Uint8Array(await deriveKey(inp.value));
      if (await tryKey(raw)) { KEY = raw; localStorage.setItem(KEYLS, b64(raw)); g.hidden = true; done(); }
      else { err.textContent = 'Құпиясөз қате'; inp.select(); }
    };
  });
}
/* информатика: сұрақтың тақырыбы data/itopics.js картасынан алынады (tools/inf/topics.py жасайды) */
function tagInf(w) {
  const by = {}, m = (window.ITMAP || {})[w] || {};
  Object.keys(m).forEach(n => m[n].split(' ').forEach(k => { by[k] = +n; }));
  bank(w, 'inf').items.forEach(i => { const t = window.ITOPICS.find(x => x.n === by[i.id[4] + i.id.slice(6)]); if (t) { i.tn = t.n; i.t = t.title; } });
}
function loadWeek(w) {
  const subj = st.subj, sb = SUBJ[subj];
  if (bank(w, subj)) return Promise.resolve(bank(w, subj));
  return fetchDec(sb.file(w)).then(src => { (new Function(src))(); if (!bank(w, subj)) throw new Error('bank'); if (subj === 'inf') tagInf(w); return bank(w, subj); });
}

/* ---------- slide builders ---------- */
function frame(subj, name) {          // name — жинақтың ортақ беттері үшін (бейтарап түс)
  const sb = SUBJ[subj || (meta && meta.subj) || st.subj];
  const s = el('div', 'slide' + (sb.cls ? ' ' + sb.cls : ''));
  const bg = el('img', 'bg'); bg.src = sb.cls ? `assets/bg_${sb.cls}.svg?v=5` : 'assets/bg.svg?v=5'; s.appendChild(bg);
  const h = el('div', 'hdr'), c = el('div', 'hcard'), sub = el('div', 'subj');
  const ic = el('img'); ic.src = sb.icon; sub.append(ic, el('i'), el('span', null, name || sb.name));
  c.append(sub, el('div', 'who', st.name.trim() || 'Куратор'));
  h.append(c, el('div', 'tag', st.tag.trim() || 'SMART'));
  const lg = el('img', 'logo'); lg.src = 'assets/logo.png';
  s.append(h, lg);
  return s;
}
function qSlide(item, n) {
  const s = frame(item.sj);
  const card = el('div', 'qcard');
  card.append(el('div', 'qn', `${n}-сұрақ`));
  const isTex = sbOf(item).tex;
  const qt = isTex ? tex(el('div', 'qt tex'), item.q) : el('div', 'qt', item.q);
  if (item.code) { const pre = el('pre', null, item.code); qt.appendChild(pre); }
  if (item.tbl) qt.appendChild(tblEl(item.tbl, 'qtbl'));
  if (item.qa) qt.appendChild(el('div', 'qta', item.qa));
  if (item.img) { const row = el('div', 'qrow'); row.appendChild(qt); item.img.forEach(src => { const im = el('img', 'qfig'); im.src = src; row.appendChild(im); }); card.appendChild(row); }
  else card.appendChild(qt);
  const opts = el('div', item.code ? 'opts mono' : 'opts');
  item.o.forEach((o, i) => { const r = el('div', 'opt'); r.append(el('b', null, 'ABCD'[i]), isTex ? tex(el('span', 'tex'), o, !sbOf(item).mixed) : el('span', null, o)); opts.appendChild(r); });
  s.append(card, opts);
  return s;
}
function tblEl(rows, cls) {
  const t = el('table', cls);
  rows.forEach(r => { const tr = el('tr'); r.forEach(c => tr.appendChild(el('td', null, c))); t.appendChild(tr); });
  return t;
}
function fit(s) {          // place options under the card and shrink text if needed (slide must be in the DOM)
  const card = s.querySelector('.qcard'), opts = s.querySelector('.opts');
  for (let f = 0; f <= 3; f++) {
    s.dataset.fit = f;
    const bottom = card.offsetTop + card.offsetHeight;
    const gap = f === 0 ? 112 : f === 1 ? 80 : 56;
    opts.style.top = (bottom + gap) + 'px';
    if (bottom + gap + opts.offsetHeight <= 1030) return;
  }
}
function weeksLabel(ws, long, m = meta) {          // m — жинақтағы пән бөлігі не бүкіл нұсқа
  const own = m && ws === m.weeks, WL = own ? SUBJ[m.subj].weeks() : WK();
  if (own && m.tps) {
    const all = SUBJ[m.subj].topics();
    if (m.tps.length === all.length) return 'Барлық тақырыптар';
    const names = m.tps.map(t => all.find(x => x.n === t).title);
    return m.tps.length <= 3 ? names.join(', ') : `${m.tps.length} тақырып`;
  }
  if (own && m.eras && m.eras.length) {
    const ER = SUBJ[m.subj].eras(); const names = m.eras.map(e => ER.find(x => x.n === e).title);
    return m.eras.length === ER.length ? 'Барлық дәуірлер' : names.join(', ');
  }
  if (ws.length === WL.length && ws.length > 1) return `Барлық ${ws.length} апта`;
  if (ws.length === 1) { const W = WL.find(w => w.n === ws[0]); return `${ws[0]}-апта` + (long && W ? ` · ${W.title}` : ''); }
  // compress ranges: 1-3, 5, 7-9
  const parts = []; let a = ws[0], b = ws[0];
  for (const w of ws.slice(1).concat([null])) {
    if (w === b + 1) { b = w; continue; }
    parts.push(a === b ? `${a}` : `${a}–${b}`); a = b = w;
  }
  return parts.join(', ') + '-апталар';
}
// one motivation slide, always the very last; its number is the page number in the full file
const motiv = () => window.motivSlide ? [motivSlide(meta.motiv, isC() ? '' : SUBJ[meta.subj].cls, sel.length + keySlides(sel).length + 1)] : [];
function swapMotiv() { meta.motiv = cmotiv = (meta.motiv + 1) % MOTIV_COUNT; render(); }
function keyName() {          // жинақта: қай пән қай нөмірлерде
  if (!isC()) return setName(true);
  if (!blocks()) return parts.length > 3 ? parts.map(p => SUBJ[p.subj].short).join(' + ') : setName(false);
  let n = 1;
  const nm = p => parts.length > 6 ? Quiz.SH[p.items[0].id[0]] : parts.length > 3 ? SUBJ[p.subj].short : SUBJ[p.subj].name;          // тақырып бір жолға сыйсын
  return parts.map(p => { const a = n; n += p.items.length; return `${nm(p)}: ${a}${p.items.length > 1 ? '–' + (n - 1) : ''}`; }).join(' · ');
}
function keySlides(list) {
  const out = [];
  for (let p = 0; p < list.length; p += 100) {
    const s = isC() ? frame('inf', 'Аралас нұсқа') : frame(), part = list.slice(p, p + 100);
    const hd = el('div', 'akhead');
    hd.append(el('h2', null, 'Жауаптар кілті' + (list.length > 100 ? ` (${p / 100 + 1}/${Math.ceil(list.length / 100)})` : '')),
      el('p', null, `${keyName()} · ${list.length} сұрақ${isC() && parts.length > 4 ? '' : ` · A ${meta.cnt.A} / B ${meta.cnt.B} / C ${meta.cnt.C}`} · Нұсқа №${meta.seed}`));
    if (isC() && parts.length > 8) hd.lastChild.style.cssText = 'font-size:17px;line-height:31px;white-space:nowrap';
    const g = el('div', 'akgrid');
    const multi = !isC() && meta.weeks.length > 1;
    part.forEach((it, i) => {
      const c = el('div', 'ak');
      c.append(el('span', 'n', (p + i + 1) + '.'), el('span', 'l', 'ABCD'[it.a]), el('span', 'lv', isC() && !blocks() ? Quiz.SH[it.id[0]] : multi ? `${it.l}·${it.w}` : it.l));
      g.appendChild(c);
    });
    s.append(hd, g);
    out.push(s);
  }
  return out;
}

/* ---------- UI ---------- */
function fillWeeks() {
  const box = $('#weeks'); box.innerHTML = '';
  $('#subjName').textContent = S().name;
  const sb = SUBJ[st.subj], m2 = $('#modeBar button[data-alt]');
  $('#modeBar').hidden = !(sb.eras || sb.topics);
  if (sb.eras) { m2.dataset.m = 'era'; m2.textContent = 'Дәуірлер бойынша'; }
  if (sb.topics) { m2.dataset.m = 'topic'; m2.textContent = sb.tpName || 'Тақырыптар бойынша'; }
  document.querySelectorAll('#modeBar button').forEach(b => b.classList.toggle('on', b.dataset.m === st.mode || (b.dataset.m === 'week' && !eraMode() && !topicMode())));
  $('#selTitle').textContent = eraMode() ? '1. Дәуірлер' : topicMode() ? (S().tpHead || '1. Тақырыптар') : '1. Апталар (тақырыптар)';
  $('#subTitle').textContent = S().name;
  if (topicMode()) {
    let lastM = 0, lastW = 0;
    TP().slice().sort((a, b) => a.home - b.home || a.n - b.n).forEach(t => {
      const wi = wInfo(t.home);
      if (wi && wi.m !== lastM) { lastM = wi.m; box.appendChild(el('div', 'tpm', `${wi.m}-ай`)); }
      if (sb.tpWeek && t.home !== lastW) {          // апта тақырыпшасы: басса, аптаның барлық тақырыбы таңдалады не алынады
        lastW = t.home; const hw = t.home, wb = el('button', 'tpw', `${wi.n}-апта. ${wi.title}`); wb.type = 'button'; wb.title = 'Осы аптаның барлық тақырыбын таңдау / алып тастау';
        wb.onclick = () => { const ns = TP().filter(x => x.home === hw).map(x => x.n), all = ns.every(n => st.tp.includes(n)); st.tp = (all ? st.tp.filter(n => !ns.includes(n)) : [...new Set([...st.tp, ...ns])]).sort((a, b) => a - b); box.querySelectorAll('input').forEach(i => { i.checked = st.tp.includes(+i.value); }); save(); showWeek(); };
        box.appendChild(wb);
      }
      const lab = el('label', 'wk tp'); lab.title = `${t.title} · A ${t.cnt.A} · B ${t.cnt.B} · C ${t.cnt.C}`;
      const cb = el('input'); cb.type = 'checkbox'; cb.value = t.n; cb.checked = st.tp.includes(t.n);
      cb.onchange = () => { st.tp = [...box.querySelectorAll('input:checked')].map(i => +i.value).sort((a, b) => a - b); save(); showWeek(); };
      lab.append(cb, el('b', null, t.n), el('span', null, t.title), el('em', null, `${sb.tpWeek ? '' : t.home + '-апта · '}${t.cnt.A + t.cnt.B + t.cnt.C}`));
      box.appendChild(lab);
    });
  } else if (eraMode()) {
    S().eras().forEach(e => {
      const lab = el('label', 'wk era'); lab.title = e.weeks.map(n => `${n}-апта: ${wInfo(n).title}`).join('\n');
      const cb = el('input'); cb.type = 'checkbox'; cb.value = e.n; cb.checked = st.eras.includes(e.n);
      cb.onchange = () => { st.eras = [...box.querySelectorAll('input:checked')].map(i => +i.value).sort((a, b) => a - b); save(); showWeek(); };
      lab.append(cb, el('b', null, e.n), el('span', null, `${e.title}`), el('em', null, `${e.weeks[0]}–${e.weeks[e.weeks.length - 1]} апта`));
      box.appendChild(lab);
    });
  } else {
    const sel = st.wk[st.subj];
    WK().forEach(x => {
      const lab = el('label', 'wk'); lab.title = `${x.m}-ай, ${x.w}-апта. ${x.topics.join(', ')}`;
      const cb = el('input'); cb.type = 'checkbox'; cb.value = x.n; cb.checked = sel.includes(x.n) && !x.soon;
      if (x.soon) { cb.disabled = true; lab.classList.add('soon'); lab.title += ' · әзірленуде'; }
      cb.onchange = () => { st.wk[st.subj] = [...box.querySelectorAll('input:checked')].map(i => +i.value).sort((a, b) => a - b); save(); showWeek(); };
      lab.append(cb, el('b', null, x.n), el('span', null, x.title));
      if (x.soon) lab.appendChild(el('em', 'soon', 'жақында'));
      box.appendChild(lab);
    });
    st.wk[st.subj] = st.wk[st.subj].filter(n => !(wInfo(n) || {}).soon);
  }
  showWeek();
}
function setAll(on) {
  document.querySelectorAll('#weeks input').forEach(i => { i.checked = on; });
  if (eraMode()) st.eras = on ? S().eras().map(e => e.n) : [];
  else if (topicMode()) st.tp = on ? TP().map(t => t.n) : [];
  else st.wk[st.subj] = on ? WK().filter(x => !x.soon).map(x => x.n) : [];
  save(); showWeek();
}
function showWeek() {
  const ws = curWeeks(), k = ws.length;
  const av = {A: avail('A'), B: avail('B'), C: avail('C')};
  if (!k) { $('#weekInfo').textContent = eraMode() ? 'Кемінде бір дәуір таңда.' : topicMode() ? `Кемінде бір ${S().tpWord || 'тақырып'} таңда.` : 'Кемінде бір апта таңда.'; }
  else if (topicMode()) $('#weekInfo').textContent = `${st.tp.length} ${S().tpWord || 'тақырып'} таңдалды (${weeksLabel(ws)}). Сұрақтар олардың арасында тең бөлінеді. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`;
  else if (eraMode()) $('#weekInfo').textContent = `${st.eras.length} дәуір · ${k} апта (${ws[0]}–${ws[k - 1]}). Сұрақтар апталар арасында тең бөлінеді. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`;
  else if (k === 1) { const x = wInfo(ws[0]); $('#weekInfo').textContent = `${x.m}-ай, ${x.w}-апта. Тақырыптар: ${x.topics.join('; ')}. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`; }
  else $('#weekInfo').textContent = `${weeksLabel(ws)} таңдалды (${k}). Сұрақтар апталар арасында тең бөлінеді. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`;
  $('#wkCount').textContent = eraMode() ? `${st.eras.length} / ${S().eras().length}` : topicMode() ? `${st.tp.length} / ${TP().length}` : (k ? `${k} / ${WK().length}` : '0');
  ['A', 'B', 'C'].forEach(L => { const inp = $('#n' + L); inp.max = Math.max(0, av[L]); inp.nextElementSibling.textContent = '/ ' + av[L]; if (k && +inp.value > av[L]) { inp.value = av[L]; st['n' + L] = av[L]; } });
}
function bind() {
  $('#name').value = st.name; $('#tag').value = st.tag;
  ['nA', 'nB', 'nC'].forEach(k => $('#' + k).value = st[k]);
  document.querySelector(`input[name=ord][value=${st.ord}]`).checked = true;
  $('#seed').value = Math.floor(Math.random() * 9000) + 1000;
  const reset = () => { if (combo) return; parts = []; sel = []; meta = null; $('#grid').innerHTML = ''; $('#dl').hidden = true; $('#summary').textContent = 'Апта мен сұрақ санын таңдап, «Сұрақтарды құрастыру» батырмасын бас.'; };
  window.onhashchange = () => route(reset);
  $('#back').onclick = () => { location.hash = ''; };
  $('#cmHome').onclick = () => { if (combo) endCombo(); else { combo = true; parts = []; compose(); } home(); };
  document.querySelectorAll('#modeBar button').forEach(b => b.onclick = () => { st.mode = b.dataset.m; save(); fillWeeks(); });
  $('#wkAll').onclick = () => setAll(true);
  $('#wkNone').onclick = () => setAll(false);
  $('#name').oninput = e => { st.name = e.target.value; save(); relabel(); };
  $('#tag').oninput = e => { st.tag = e.target.value; save(); relabel(); };
  $('#tag').onblur = e => { if (!e.target.value.trim()) { e.target.value = 'SMART'; st.tag = 'SMART'; save(); relabel(); } };
  ['nA', 'nB', 'nC'].forEach(k => $('#' + k).oninput = e => { st[k] = clamp(k, e.target.value); save(); });
  document.querySelectorAll('input[name=ord]').forEach(r => r.onchange = e => { st.ord = e.target.value; save(); });
  document.querySelectorAll('.presets button').forEach(b => b.onclick = () => {
    let [a, bb, c] = b.dataset.p.split(',').map(Number);
    if (b.dataset.all) { a = avail('A'); bb = avail('B'); c = avail('C'); }
    a = Math.min(a, avail('A')); bb = Math.min(bb, avail('B')); c = Math.min(c, avail('C'));
    st.nA = a; st.nB = bb; st.nC = c;
    $('#nA').value = a; $('#nB').value = bb; $('#nC').value = c; save();
  });
  $('#dice').onclick = () => { $('#seed').value = Math.floor(Math.random() * 9000) + 1000; };
  $('#go').onclick = build;
  const fmtLabels = () => {
    const f = st.fmt === 'pptx' ? 'PowerPoint' : 'PDF';
    $('#pdfAll').textContent = `⬇ ${f} жүктеу: сұрақтар + жауаптар`;
    $('#pdfQ').textContent = `⬇ ${f} жүктеу: тек сұрақтар`;
    $('#pdfA').textContent = `⬇ ${f} жүктеу: тек жауаптар`;
  };
  const fr = document.querySelector(`input[name=fmt][value=${st.fmt === 'pptx' ? 'pptx' : 'pdf'}]`); if (fr) fr.checked = true;
  document.querySelectorAll('input[name=fmt]').forEach(r => { r.onchange = r.onclick = () => { st.fmt = r.value; save(); fmtLabels(); }; });
  fmtLabels();
  setTimeout(() => { const c = document.querySelector('input[name=fmt]:checked'); if (c && c.value !== st.fmt) { st.fmt = c.value; save(); fmtLabels(); } }, 300);   // browser may restore radio state after load
  $('#pdfAll').onclick = () => downloadPdf(true, true);
  $('#pdfQ').onclick = () => downloadPdf(true, false);
  $('#pdfA').onclick = () => downloadPdf(false, true);
  $('#prnt').onclick = () => printOut(true, true);
  $('#txtA').onclick = txt;
  $('#pdfH').onclick = downloadHelper;
  // панель биіктігі: экранда көрініп тұрған орынға дәл сыяды (бет басында шапка тұрғанда да)
  const fit = () => { const p = $('.panel'); p.style.setProperty('--ph', Math.max(320, innerHeight - Math.max(16, p.getBoundingClientRect().top) - 16) + 'px'); };
  addEventListener('scroll', fit, {passive: true}); addEventListener('resize', fit); addEventListener('hashchange', () => setTimeout(fit, 60)); setTimeout(fit, 60); $('#go').addEventListener('click', () => setTimeout(fit, 60));
  $('#olGo').onclick = onlineTest;
  $('#mgGo').onclick = openGame;
  $('#exSec').value = st.sec || 30;
  $('#exSec').onchange = e => { st.sec = +e.target.value; save(); };
  document.querySelectorAll('#exq button').forEach(b => { b.onclick = () => exportTo(b.dataset.x); });
  $('#exDlg').onclick = e => { if (e.target.id === 'exDlg' || e.target.closest('.exX')) $('#exDlg').close(); };
}
function clamp(k, v) { return Math.max(0, Math.min(avail(k[1]), parseInt(v) || 0)); }
function relabel() {
  document.querySelectorAll('.slide .who').forEach(e => e.textContent = st.name.trim() || 'Куратор');
  document.querySelectorAll('.slide .tag').forEach(e => e.textContent = st.tag.trim() || 'SMART');
}

/* бір есеп үлгісінің (g) сан нұсқалары жиынтыққа қатар түспеуі үшін: алдымен әр үлгіден бір-бірден, сосын екіншілері */
const gKey = x => x.g ? (/^t[0-9a-f]{6}$/.test(x.g) ? x.g : x.w + ':' + x.g) : '';   // tools/typetag.py қойған g — барлық аптаға ортақ, қалғаны — апта ішінде
function spread(a, used) {          // used — жиынтыққа басқа деңгей мен аптадан түсіп қойған үлгілер
  const c = {}, k = new Map(a.map(x => { const g = gKey(x); return [x, g ? (c[g] = (c[g] === undefined ? used[g] || 0 : c[g]) + 1) : 1]; }));
  return a.slice().sort((x, y) => k.get(x) - k.get(y));
}
async function build() {
  const ws = curWeeks();
  if (!ws.length) { $('#summary').textContent = eraMode() ? 'Кемінде бір дәуір таңда.' : topicMode() ? `Кемінде бір ${S().tpWord || 'тақырып'} таңда.` : 'Кемінде бір апта таңда.'; return; }
  ['nA', 'nB', 'nC'].forEach(k => { st[k] = clamp(k, $('#' + k).value); $('#' + k).value = st[k]; });
  save();
  if (!(st.nA + st.nB + st.nC)) { $('#summary').textContent = 'Кемінде 1 сұрақ таңда.'; return; }
  $('#summary').textContent = 'Сұрақтар жүктелуде…';
  try { await Promise.all(ws.map(loadWeek)); } catch (e) { $('#summary').textContent = 'Кейбір апталардың сұрақтары жүктелмеді.'; return; }
  const seed = parseInt($('#seed').value) || 1;
  const r = rng(seed * 7919 + ws.reduce((s, w) => s * 31 + w, {hist: 11, bio: 13, chem: 17, msav: 19, geom: 23, geo: 29, wh: 31, adeb: 37, kaz: 41, law: 43, phys: 47, rus: 53, eng: 59, lit: 61}[st.subj] || 7));
  let pick = []; const used = {};
  const tm = topicMode(), units = tm ? st.tp.slice() : ws;
  const poolOf = (u, L) => tm ? ws.flatMap(w => bank(w).items.filter(i => i.tn === u && i.l === L).map(i => Object.assign({w, sj: st.subj}, i)))
                             : bank(u).items.filter(i => i.l === L).map(i => Object.assign({w: u, sj: st.subj}, i));
  for (const [L, n] of [['A', st.nA], ['B', st.nB], ['C', st.nC]]) {
    // share n between weeks/topics as evenly as possible (units with fewer questions pass their rest on)
    const P = {}; units.forEach(u => P[u] = poolOf(u, L));
    const share = {}; units.forEach(u => share[u] = 0);
    let left = n, open = units.filter(u => P[u].length);
    while (left > 0 && open.length) {
      const per = Math.max(1, Math.floor(left / open.length));
      for (const u of shuffle(open, r)) { if (!left) break; const add = Math.min(per, P[u].length - share[u], left); share[u] += add; left -= add; }
      open = open.filter(u => share[u] < P[u].length);
    }
    let lv = [];
    for (const u of units) { const got = spread(shuffle(P[u], r), used).slice(0, share[u]); got.forEach(x => { const g = gKey(x); if (g) used[g] = (used[g] || 0) + 1; }); lv = lv.concat(got); }
    pick = pick.concat(units.length > 1 ? shuffle(lv, r) : lv);
  }
  if (st.ord === 'mix') pick = shuffle(pick, r);
  showAll = false;
  const cnt = {A: 0, B: 0, C: 0}; pick.forEach(i => cnt[i.l]++);
  const part = {subj: st.subj, items: pick, weeks: ws, eras: eraMode() ? st.eras.slice() : null, tps: topicMode() ? st.tp.slice() : null, seed, cnt}, at = parts.findIndex(p => p.subj === st.subj);
  if (!combo) parts = [part]; else if (at < 0) parts.push(part); else parts[at] = part;
  cmotiv = Math.floor(Math.random() * (window.MOTIV_COUNT || 1)); compose(); render(); return true;
}
function render() {
  const g = $('#grid'); g.innerHTML = '';
  $('#summary').innerHTML = '';
  comboUI();
  const b = el('b', null, setName(true));
  $('#summary').append(b, document.createTextNode(` — ${sel.length} сұрақ (A ${meta.cnt.A} · B ${meta.cnt.B} · C ${meta.cnt.C}) + жауаптар беті + 1 мотивация · Нұсқа №${meta.seed}`));
  const LIM = showAll ? sel.length : Math.min(sel.length, 60);
  sel.slice(0, LIM).forEach((it, i) => g.appendChild(thumb(qSlide(it, i + 1), it, i)));
  if (LIM < sel.length) {
    const more = el('button', 'more', `Тағы ${sel.length - LIM} сұрақты көрсету (PDF-ке бәрі кіреді)`);
    more.onclick = () => { showAll = true; render(); };
    g.appendChild(more);
  }
  keySlides(sel).forEach(s => g.appendChild(thumb(s)));
  motiv().forEach(s => {
    const t = thumb(s, null, null, `Мотивация ${meta.motiv + 1} / ${MOTIV_COUNT}`);
    const sw = el('button', 'msw', '↻ ауыстыру'); sw.title = 'Басқа мотивация слайды'; sw.onclick = swapMotiv;
    t.querySelector('.meta').appendChild(sw); g.appendChild(t);
  });
  requestAnimationFrame(scaleThumbs);
  $('#dl').hidden = false;
  const pn = $('.panel'); if (pn.scrollHeight > pn.clientHeight + 4) pn.scrollTo({top: combo ? 0 : $('#dl').offsetTop - pn.offsetTop - 70, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});   // жүктеу мен онлайн тест батырмалары бірден көрінсін
}
function thumb(s, it, idx, label) {
  const t = el('div', 'thumb'), sc = el('div', 'sc');
  sc.appendChild(s); t.appendChild(sc);
  const m = el('div', 'meta');
  if (it) {
    m.append(el('span', 'lv lvbg' + it.l, it.l), el('span', null, `${idx + 1}-сұрақ · ${isC() ? SUBJ[it.sj].short + ' · ' : ''}${it.w}-апта · ${it.t}`));
    const sw = el('button', null, '↻ ауыстыру'); sw.title = 'Осы апта мен деңгейдің басқа сұрағына ауыстыру';
    sw.onclick = () => swap(idx);
    m.append(el('span', 'ans', 'Жауап: ' + 'ABCD'[it.a]), sw);
  } else m.append(el('span', null, label || 'Жауаптар беті'));
  t.appendChild(m);
  return t;
}
function scaleThumbs() {
  document.querySelectorAll('#grid .thumb').forEach(t => {
    const sc = t.querySelector('.sc'), s = sc.querySelector('.slide');
    s.style.transform = `scale(${sc.clientWidth / 1920})`;
    if (s.querySelector('.qcard')) fit(s);
  });
}
window.addEventListener('resize', () => sel.length && scaleThumbs());
function swap(i) {
  const cur = sel[i];
  const used = new Set(sel.map(x => x.id));
  const P = partOf(cur), pool = bank(cur.w, cur.sj).items.filter(x => x.l === cur.l && !used.has(x.id) && (!P.tps || x.tn === cur.tn));
  if (!pool.length) { alert('Бұл апта мен деңгейде бос сұрақ қалмады.'); return; }
  const ug = new Set(sel.filter((x, j) => j !== i && x.sj === cur.sj && x.g).map(gKey)), fresh = pool.map(x => Object.assign({w: cur.w}, x)).filter(x => !x.g || !ug.has(gKey(x)) && gKey(x) !== gKey(cur));
  if (fresh.length) pool.splice(0, pool.length, ...fresh);
  sel[i] = Object.assign({w: cur.w, sj: cur.sj}, pool[Math.floor(Math.random() * pool.length)]);
  const pt = parts.find(p => p.subj === cur.sj); pt.items[pt.items.indexOf(cur)] = sel[i]; if (!String(pt.seed).endsWith('*')) pt.seed += '*';
  if (!String(meta.seed).endsWith('*')) meta.seed = meta.seed + '*';     // selection no longer reproducible by seed alone
  render();
}
function fileTag() {
  if (isC()) return `JUZ40_Аралас_${parts.map(p => SUBJ[p.subj].short.replace(/ /g, '')).join('+')}_${(st.name || 'Куратор').trim().replace(/\s+/g, '_')}_${sel.length}сұрақ`;
  const ws = meta.weeks;
  let w = ws.length === SUBJ[meta.subj].weeks().length && ws.length > 1 ? 'барлық-апта' : ws.length === 1 ? `${pad(ws[0])}-апта` : `апталар-${weeksLabel(ws.slice()).replace('-апталар', '').replace(/, /g, '_').replace(/–/g, '-')}`;
  if (meta.eras) w = meta.eras.length === SUBJ[meta.subj].eras().length ? 'барлық-дәуір' : 'дәуір-' + meta.eras.join('_');
  if (meta.tps) w = meta.tps.length === SUBJ[meta.subj].topics().length ? 'барлық-тақырып' : 'тақырып-' + (meta.tps.length > 6 ? meta.tps.length : meta.tps.join('_'));
  return `JUZ40_${SUBJ[meta.subj].short}_${w}_${(st.name || 'Куратор').trim().replace(/\s+/g, '_')}_${sel.length}сұрақ`;
}
async function printOut(q, a) {
  const P = $('#print'); P.innerHTML = '';
  if (q) sel.forEach((it, i) => P.appendChild(qSlide(it, i + 1)));
  if (a) keySlides(sel).forEach(s => P.appendChild(s));
  if (q) motiv().forEach(s => P.appendChild(s));
  P.style.display = 'block'; P.style.position = 'absolute'; P.style.left = '-99999px';
  await document.fonts.ready;
  await Promise.all([...P.querySelectorAll('img')].map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; })));
  P.querySelectorAll('.slide').forEach(s => s.querySelector('.qcard') && fit(s));
  P.style.cssText = '';
  const old = document.title;
  document.title = fileTag() + (q ? '' : '_жауаптар');
  setTimeout(() => { window.print(); document.title = old; }, 150);
}
async function buildPrint(q, a) {
  const P = $('#print'); P.innerHTML = '';
  if (q) sel.forEach((it, i) => P.appendChild(qSlide(it, i + 1)));
  if (a) keySlides(sel).forEach(s => P.appendChild(s));
  if (q) motiv().forEach(s => P.appendChild(s));
  P.style.cssText = 'display:block;position:absolute;left:-30000px;top:0';
  await document.fonts.ready;
  await Promise.all([...P.querySelectorAll('img')].map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; })));
  P.querySelectorAll('.slide').forEach(s => s.querySelector('.qcard') && fit(s));
  return P;
}
let busy = false;
function loadScript(src) {
  return new Promise((res, rej) => { const sc = document.createElement('script'); sc.src = src; sc.onload = res; sc.onerror = rej; document.head.appendChild(sc); });
}
async function downloadPdf(q, a) {
  if (busy || !sel.length) return;
  const fc = document.querySelector('input[name=fmt]:checked'); if (fc) st.fmt = fc.value;
  const pptx = st.fmt === 'pptx', F = pptx ? 'PowerPoint' : 'PDF';
  if (!window.html2canvas || (!pptx && !window.jspdf)) { printOut(q, a); return; }
  busy = true;
  try { await document.fonts.ready; } catch (e) {}
  const btns = document.querySelectorAll('#dl button'); btns.forEach(b => b.disabled = true);
  const pr = $('#prog'), bar = pr.querySelector('i'), lab = pr.querySelector('span'); pr.hidden = false;
  try {
    if (pptx && !window.PptxGenJS) { lab.textContent = 'PowerPoint кітапханасы жүктелуде…'; await loadScript('assets/lib/pptxgen.bundle.js'); }
    const P = await buildPrint(q, a);
    P.classList.add('cap');
    const slides = [...P.querySelectorAll('.slide')];
    const nQ = q ? sel.length : 0;
    let doc;
    if (pptx) {
      doc = new PptxGenJS(); doc.layout = 'LAYOUT_WIDE';          // 13.333 × 7.5 in = 16:9
      doc.author = st.name || 'JUZ40'; doc.company = 'JUZ40'; doc.title = fileTag();
    } else doc = new jspdf.jsPDF({orientation: 'landscape', unit: 'px', format: [1920, 1080], hotfixes: ['px_scaling'], compress: true});
    for (let i = 0; i < slides.length; i++) {
      lab.textContent = `${F} дайындалуда: ${i + 1} / ${slides.length}`;
      bar.style.width = ((i + 1) / slides.length * 100) + '%';
      const cv = await html2canvas(slides[i], {scale: 1, width: 1920, height: 1080, backgroundColor: '#ffffff', logging: false, useCORS: true, windowWidth: 1920, windowHeight: 1080});
      const img = cv.toDataURL('image/jpeg', 0.88);
      if (pptx) {
        const sl = doc.addSlide();
        sl.addImage({data: img, x: 0, y: 0, w: 13.333, h: 7.5});
        if (i < nQ) { const it = sel[i]; sl.addNotes(`${i + 1}-сұрақ · Дұрыс жауап: ${'ABCD'[it.a]}  (${isC() ? SUBJ[it.sj].name + ' · ' : ''}${it.w}-апта · ${it.l}-деңгей)`); }
      } else {
        if (i) doc.addPage([1920, 1080], 'landscape');
        doc.addImage(img, 'JPEG', 0, 0, 1920, 1080, undefined, 'FAST');
      }
      if (i % 5 === 4) await new Promise(r => setTimeout(r, 0));
    }
    lab.textContent = 'Файл сақталуда…';
    const name = fileTag() + (q ? '' : '_жауаптар');
    if (pptx) await doc.writeFile({fileName: name + '.pptx', compression: true});
    else doc.save(name + '.pdf');
    lab.textContent = `Дайын: ${slides.length} ${pptx ? 'слайд' : 'бет'} жүктелді ✓`;
  } catch (e) {
    console.error(e); lab.textContent = 'Қате шықты. «Браузер арқылы басып шығару» батырмасын қолданыңыз.';
  } finally {
    $('#print').style.cssText = ''; $('#print').innerHTML = ''; $('#print').classList.remove('cap');
    btns.forEach(b => b.disabled = false); busy = false;
  }
}
function txt() {
  const lines = [`JUZ40 · ${setName(true)}`, `Куратор: ${st.name || '—'}`, `Сұрақ саны: ${sel.length} (A ${meta.cnt.A} · B ${meta.cnt.B} · C ${meta.cnt.C}) · Нұсқа №${meta.seed}`, '',
    ...sel.map((it, i) => `${i + 1}. ${'ABCD'[it.a]}    (${isC() ? SUBJ[it.sj].name + ' · ' : ''}${it.w}-апта · ${it.l}-деңгей · ${it.id})`)];
  const b = new Blob([lines.join('\r\n')], {type: 'text/plain;charset=utf-8'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(b);
  a.download = fileTag() + '_жауаптар.txt'; a.click();
}

/* ---------- Google Forms / Kahoot / Quizizz экспорты (assets/export.js) ---------- */
const EXP = {
  forms: {name: 'Google Forms', max: 150},
  kahoot: {name: 'Kahoot', max: 200, link: ['Kahoot ашу', 'https://create.kahoot.it/creator'],
    steps: ['Файл компьютеріңе жүктелді («Загрузки» қалтасы).', 'Kahoot-та: <b>Create → Kahoot</b> (бос жоба), сол жақта <b>Add question → Import spreadsheet</b> (немесе Add → Import).', 'Жүктелген .xlsx файлды сал да, <b>Upload → Add questions</b> бас.', 'Атын жазып, <b>Save</b> бас.'],
    note: 'Kahoot-та сұрақ 120, жауап 75 таңбадан аспайды және сурет өтпейді.'},
  wayground: {name: 'Quizizz (Wayground)', max: 200, link: ['Wayground ашу', 'https://wayground.com/admin'],
    steps: ['Файл компьютеріңе жүктелді («Загрузки» қалтасы).', '<b>Create → Assessment</b>, төменірек <b>Import existing files → Spreadsheet</b> таңда.', 'Жүктелген .xlsx файлды сал.', 'Сұрақтарды қарап шығып, <b>Publish</b> бас.'],
    note: 'Суреті немесе кестесі бар сұрақтар файлмен өтпейді. Түсіндірмелер «Answer explanation» бағанында.'}
};
function saveBlob(b, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); }
function exportTo(k) {
  if (busy || !sel.length || !window.JExport) return;
  const E = EXP[k], anyTex = sel.some(it => sbOf(it).tex);
  const pool = it => bank(it.w, it.sj).items.filter(x => x.l === it.l && (!partOf(it).tps || x.tn === it.tn)).map(x => Object.assign({w: it.w, sj: it.sj}, x));
  const R = JExport.prepare(sel, pool, it => ({tex: sbOf(it).tex, mixed: sbOf(it).mixed, sec: isC() && blocks() ? SUBJ[it.sj].name : ''}), k, E.max);
  const box = $('#exBody'); box.innerHTML = '';
  box.appendChild(el('h3', null, `${E.name}: ${R.items.length} сұрақ`));
  if (!R.items.length) { box.appendChild(el('p', 'exw', 'Таңдалған сұрақтардың ешқайсысы бұл сервиске сәйкес келмеді.')); $('#exDlg').showModal(); return; }
  const warn = [];
  if (R.swapped.length) warn.push(`${R.swapped.length} сұрақ бұл сервиске сыймайды (ұзын, суретті не матрицалы), сондықтан сол апта мен деңгейдің басқа сұрағына ауыстырылды: №${R.swapped.slice(0, 25).join(', ')}${R.swapped.length > 25 ? '…' : ''}. PDF пен жауаптар файлынан айырмасы — осы сұрақтар.`);
  if (R.dropped.length) warn.push(`${R.dropped.length} сұраққа орын болмады, олар кірмеді: №${R.dropped.join(', ')}.`);
  if (R.cut) warn.push(`Бір тестке ең көбі ${E.max} сұрақ сыяды, соңғы ${R.cut} сұрақ кірмеді.`);
  const ol = el('ol'), row = el('div', 'exrow');
  const link = (t, h) => { const a = el('a', 'exb', t); a.href = h; a.target = '_blank'; a.rel = 'noopener'; return a; };
  if (k === 'forms') {
    const title = `${setName(!isC())}${st.name.trim() ? ' · ' + st.name.trim() : ''}`;
    const code = JExport.forms(R.items, title, `JUZ40 · ${R.items.length} сұрақ · Нұсқа №${meta.seed}`);
    ['<b>«Кодты көшіру»</b> батырмасын бас.', '<b>script.new</b> бетін аш (Google аккаунтыңмен). Ондағы бар мәтінді өшіріп, кодты қой: <b>Ctrl+A → Ctrl+V</b>.', 'Сақта (<b>Ctrl+S</b>), сосын жоғарыдағы <b>▶ Run (Выполнить)</b> бас.', 'Бірінші рет рұқсат сұрайды: аккаунтыңды таңда. «Google hasn’t verified this app» шықса — <b>Advanced (Дополнительные) → Go to…</b>. Бұл — өз аккаунтыңдағы өз скриптің.', 'Төменгі журналда <b>оқушыларға сілтеме</b> мен өңдеу сілтемесі шығады.'].forEach(x => { const li = el('li'); li.innerHTML = x; ol.appendChild(li); });
    const cp = el('button', 'exb main', '1. Кодты көшіру');
    cp.onclick = async () => {
      try { await navigator.clipboard.writeText(code); } catch (e) { const t = el('textarea'); t.value = code; box.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); }
      cp.textContent = 'Көшірілді ✓';
    };
    const dl = el('button', 'exb', 'Файл етіп алу'); dl.onclick = () => saveBlob(new Blob([code], {type: 'text/plain;charset=utf-8'}), fileTag() + '_GoogleForms.txt');
    row.append(cp, link('2. script.new ашу', 'https://script.new'), dl);
    warn.push('Оқушы тапсырған соң балын, қате жауапқа түсіндірмені көреді; нәтижелер формадағы «Ответы / Responses» бөлімінде.');
  } else {
    const sec = st.sec || 30, b = k === 'kahoot' ? JExport.kahoot(R.items, sec) : JExport.wayground(R.items, sec);
    const name = `${fileTag()}_${k === 'kahoot' ? 'Kahoot' : 'Quizizz'}.xlsx`;
    saveBlob(b, name);
    E.steps.forEach(x => { const li = el('li'); li.innerHTML = x; ol.appendChild(li); });
    const again = el('button', 'exb', 'Файлды қайта жүктеу'); again.onclick = () => saveBlob(b, name);
    row.append(link(E.link[0], E.link[1]), again);
    warn.push(E.note);
  }
  if (k !== 'forms' && R.items.some(x => /[‹＆]/.test(x.q + x.o.join('')))) warn.push('HTML тегтері ‹p› түрінде жазылды: сервис <p> жазбасын нағыз код деп қабылдап, қате береді.');
  if (anyTex) warn.push('Формулалар қарапайым мәтінге айналдырылды: x², √5, (x + 1)/2.');
  box.append(ol, row); warn.forEach(w => box.appendChild(el('p', 'exw', w)));
  $('#exDlg').showModal();
}

/* ---------- «Миллионға жол» ойыны (assets/game.js): таңдалған апталардың бүкіл базасынан ойнайды ---------- */
function openGame() {
  if (busy || !parts.length || !window.MGame) return;
  const all = parts.flatMap(p => p.weeks.flatMap(w => bank(w, p.subj).items.filter(x => !p.tps || p.tps.includes(x.tn)).map(x => Object.assign({w, sj: p.subj}, x))));
  const pools = {A: [], B: [], C: []}; all.forEach(x => pools[x.l].push(x));
  MGame.open({pools, title: setName(true), name: it => (isC() ? SUBJ[it.sj].name + ' · ' : '') + it.t,
    q: it => { const d = el('div'), t = sbOf(it).tex ? tex(el('div'), it.q) : el('div', null, it.q); d.appendChild(t); if (it.code) d.appendChild(el('pre', null, it.code)); if (it.tbl) d.appendChild(tblEl(it.tbl, '')); if (it.qa) d.appendChild(el('div', null, it.qa)); (it.img || []).forEach(src => { const im = el('img', 'mgfig'); im.src = src; im.alt = 'Сұрақтың суреті'; im.onload = () => window.dispatchEvent(new Event('resize')); d.appendChild(im); }); return d; },
    o: (it, i) => sbOf(it).tex ? tex(el('span'), it.o[i], !sbOf(it).mixed) : el('span', it.code ? 'mono' : '', it.o[i]),
    t: (it, x) => sbOf(it).tex ? tex(el('span'), x) : el('span', null, x)});
}

/* ---------- онлайн тест сілтемесі (assets/quiz.js, test.html) ---------- */
function onlineTest() {
  if (busy || !sel.length) return;
  const box = $('#exBody'); box.innerHTML = '';
  const its = sel.slice(0, 120), defT = () => isC() ? setName(false) : SUBJ[meta.subj].name;
  box.append(el('h3', null, `Онлайн тест: ${its.length} сұрақ`), el('p', 'exw', 'Оқушы сілтемені телефоннан ашады, құпиясөз керек емес. Оған тек осы тесттің сұрақтары ашылады.' + (sel.length > 120 ? ' Бір сілтемеге ең көбі 120 сұрақ сыяды, алғашқы 120-сы алынды.' : '')));
  const f = el('form', 'olf');
  const inp = (lab, type, val, ph) => { const l = el('label', null, lab), i = el('input'); i.type = type; i.value = val; if (ph) i.placeholder = ph; l.appendChild(i); f.appendChild(l); return i; };
  const title = inp('Тест атауы', 'text', isC() ? (setName(true).length <= 70 ? setName(true) : setName(false).slice(0, 70)) : setName(true)); title.maxLength = 70;
  const ph = inp('Сенің WhatsApp нөмірің (нәтиже осында келеді)', 'tel', st.wa || '', '8 707 123 45 67');
  const min = inp('Уақыт, минут (0 — шектеусіз)', 'number', Math.max(5, Math.ceil(its.reduce((s, it) => s + (sbOf(it).tex || it.sj === 'msav' ? 2 : 1), 0) / 5) * 5)); min.min = 0; min.max = 600;
  const chk = (lab, on) => { const l = el('label', 'olc'), i = el('input'); i.type = 'checkbox'; i.checked = on; l.append(i, document.createTextNode(lab)); f.appendChild(l); return i; };
  /* аты-жөн: өзі жазады немесе топ тізімінен таңдайды; топтар осы браузерде сақталады */
  let groups = []; try { groups = JSON.parse(localStorage.getItem('juz40-groups')) || []; } catch (x) {}
  const fs = el('fieldset', 'olg'); fs.appendChild(el('legend', null, 'Оқушының аты-жөні'));
  const rad = (v, lab) => { const l = el('label', 'olc'), i = el('input'); i.type = 'radio'; i.name = 'olnm'; i.value = v; i.checked = (st.olNames || 'type') === v; l.append(i, document.createTextNode(lab)); fs.appendChild(l); return i; };
  const rT = rad('type', 'Өзі жазады'), rL = rad('list', 'Топ тізімінен өзін таңдайды');
  const gb = el('div', 'olgb'), gs = el('select'), gn = el('input'), gt = el('textarea'), gc = el('small');
  gs.setAttribute('aria-label', 'Топ'); gn.type = 'text'; gn.placeholder = 'Топ атауы, мысалы: ИНФО-21'; gn.maxLength = 40; gn.setAttribute('aria-label', 'Топ атауы'); gt.placeholder = 'Тізімді осында қой, әр жолда бір оқушы:\nАйымова Айым\nСеріков Нұрлан'; gt.setAttribute('aria-label', 'Оқушылар тізімі');
  const gFill = () => { gs.innerHTML = ''; groups.forEach((x, i) => { const o = el('option', null, `${x.name} · ${x.list.length} оқушы`); o.value = i; gs.appendChild(o); }); const o = el('option', null, '+ Жаңа топ'); o.value = 'new'; gs.appendChild(o); };
  const gCount = () => { gc.textContent = `${Quiz.parseNames(gt.value).length} оқушы. Нөмірлер мен бос жолдар өзі алынып тасталады. Сілтемесі бар адам тізімдегі аттарды көреді.`; };
  const gShow = () => { const x = groups[gs.value]; gn.value = x ? x.name : ''; gt.value = x ? x.list.join('\n') : ''; gCount(); };
  gFill(); gs.value = groups[st.olGroup] ? st.olGroup : groups.length ? 0 : 'new'; gs.onchange = gShow; gt.oninput = gCount; gShow();
  gb.append(gs, gn, gt, gc); gb.hidden = !rL.checked; rT.onchange = rL.onchange = () => { gb.hidden = !rL.checked; }; fs.appendChild(gb); f.appendChild(fs);
  const sheet = () => { try { return JSON.parse(localStorage.getItem('juz40-sheet')) || null; } catch (x) { return null; } };
  const shl = el('label', 'olc'), shc = el('input'), sht = el('span'); shc.type = 'checkbox'; shl.append(shc, sht); f.appendChild(shl);
  const shSync = () => { const on = !!sheet(); shc.disabled = !on; shc.checked = on && st.olSheet !== false; sht.innerHTML = on ? 'Нәтиже Google кестеме өзі түссін' : 'Нәтиже Google кестеме өзі түссін — <a href="results.html#sheet" target="_blank">алдымен кестені қос</a> (бір рет)'; };
  shSync(); window.addEventListener('focus', shSync);
  const sh = chk('Сұрақтар мен жауаптардың орнын араластыру', true), an = chk('Тест біткен соң дұрыс жауаптар мен түсіндірмені көрсету', st.olAns !== false);
  const er = el('p', 'exw olerr'), go = el('button', 'exb main', 'Сілтеме жасау'); go.type = 'submit'; f.append(er, go); box.appendChild(f);
  f.onsubmit = async e => {
    e.preventDefault(); er.textContent = '';
    const p = Quiz.phone(ph.value); if (ph.value.trim() && (p.length < 10 || p.length > 15)) { er.textContent = 'WhatsApp нөмірі дұрыс емес сияқты. Мысалы: 8 707 123 45 67'; ph.focus(); return; }
    let names = [];
    if (rL.checked) {
      names = Quiz.parseNames(gt.value); if (!names.length) { er.textContent = 'Топ тізімі бос. Оқушылардың аты-жөнін қой.'; gt.focus(); return; }
      const G = {name: gn.value.trim() || 'Менің тобым', list: names}; let gi = gs.value === 'new' ? groups.length : +gs.value; groups[gi] = G; localStorage.setItem('juz40-groups', JSON.stringify(groups)); st.olGroup = gi; gFill(); gs.value = gi; gn.value = G.name;
    }
    st.olNames = rL.checked ? 'list' : 'type'; if (!shc.disabled) st.olSheet = shc.checked;
    const sid = shc.checked && sheet() ? sheet().id : '';
    st.wa = ph.value.trim(); st.olAns = an.checked; save(); go.disabled = true; go.textContent = 'Тексерілуде…';
    try {
      const code = await Quiz.encodeTest(new Uint8Array(KEY), its.map(x => x.id), {title: title.value.trim(), phone: p, curator: st.name.trim(), names, sheet: sid, min: Math.max(0, Math.min(600, parseInt(min.value) || 0)), shuffle: sh.checked, answers: an.checked});
      const t = await Quiz.decodeTest(code), got = await Quiz.loadTest(t);          // оқушы көретін пакет банкпен бірдей ме
      if (got.some((g, i) => g.q !== its[i].q || g.a !== its[i].a || g.o.join() !== its[i].o.join())) throw new Error('stale');
      const url = new URL('test.html', location.href.split('#')[0]).href.split('?')[0] + '#' + code;
      let all = []; try { all = JSON.parse(localStorage.getItem('juz40-tests')) || []; } catch (x) {}
      all.unshift({title: title.value.trim() || defT(), url, ts: t.ts, n: its.length}); localStorage.setItem('juz40-tests', JSON.stringify(all.slice(0, 100)));
      const msg = `📝 ${title.value.trim() || defT()}\n${its.length} сұрақ${t.min ? `, ${t.min} минут` : ''}. Сілтемені ашып, ${names.length ? 'тізімнен өзіңді тауып' : 'аты-жөніңді жазып'}, бастай берсең болады 😊${sid ? '' : ' Біткен соң нәтижеңді маған жібере салсаң, жақсы болар еді.'}\n\n${url}`;
      f.remove(); const row = el('div', 'exrow'), link = (x, h) => { const a = el('a', 'exb', x); a.href = h; a.target = '_blank'; a.rel = 'noopener'; return a; };
      const cp = el('button', 'exb main', 'Хабарламаны көшіру'); cp.onclick = async () => { try { await navigator.clipboard.writeText(msg); } catch (x) { const a = el('textarea'); a.value = msg; box.appendChild(a); a.select(); document.execCommand('copy'); a.remove(); } cp.textContent = 'Көшірілді ✓'; };
      row.append(cp, link('WhatsApp-қа жіберу', Quiz.wa('', msg)), link('Өзім көріп шығу', url));
      const ta = el('textarea', 'olurl'); ta.readOnly = true; ta.value = url; ta.onclick = () => ta.select();
      box.append(el('p', 'olok', 'Сілтеме дайын ✓'), ta, row, el('p', 'exw', sid ? 'Оқушы тестті бітіре салысымен нәтиже Google кестеңе және «Нәтижелер» бетіне түседі. Интернеті нашар болса, WhatsApp батырмасы да бар.' : p ? 'Оқушы тестті бітіріп, «Нәтижені кураторға жіберу» басса, саған WhatsApp-та дайын хабарлама келеді.' : 'Нөмір жазылмаған: оқушы нәтижені кімге жіберетінін өзі таңдайды.'), el('p', 'exw', (sid ? '' : 'Хабарламаларды «Нәтижелер» бетіне қойсаң, топтың кестесі мен ең қиын сұрақтар шығады.') + (names.length ? ` Тізімде ${names.length} оқушы, тапсырмағандар «Нәтижелер» бетінде бөлек көрінеді.` : '')));
    } catch (x) { console.error(x); go.disabled = false; go.textContent = 'Сілтеме жасау'; er.textContent = x.message === 'stale' || x.message === 'gone' ? 'Бұл аптаның тест пакеті әлі жаңармаған. Бірнеше минуттан соң қайта көр.' : 'Сілтеме жасалмады. Интернетті тексеріп, қайта көр.'; }
  };
  $('#exDlg').showModal();
}

/* ---------- Кураторға көмекші: A4 pages with explanations ---------- */
const HP_W = 1240, HP_H = 1754, HP_BODY = 1754 - 2 * 70;
function hpText(node, src, it) { return sbOf(it).tex ? tex(node, src) : (node.textContent = src, node); }
function hpOpt(it, i) {
  const ok = i === it.a, r = el('div', 'hopt' + (ok ? ' ok' : ''));
  r.appendChild(el('b', null, 'ABCD'[i]));
  const body = el('div', 'hob');
  const t = el('span', 'hot'); sbOf(it).tex ? tex(t, it.o[i], !sbOf(it).mixed) : (t.textContent = it.o[i]);
  body.appendChild(t);
  if (ok) body.appendChild(el('em', 'hok', ' ✓ дұрыс жауап'));
  const note = it.n && it.n[i];
  if (note) { const nn = el('div', 'hnote'); hpText(nn, note, it); body.appendChild(nn); }
  r.appendChild(body);
  return r;
}
function hpBlock(it, n) {
  const b = el('div', 'hq');
  const h = el('div', 'hqh');
  h.append(el('span', 'hn', n + '.'), el('span', 'hlv lvbg' + it.l, it.l), el('span', 'hmeta', `${isC() ? SUBJ[it.sj].name + ' · ' : ''}${it.w}-апта · ${it.t}` + (it.s ? ` · Оқулық: ${it.s}` : '')));
  b.appendChild(h);
  const q = el('div', 'hqt'); hpText(q, it.q, it); b.appendChild(q);
  if (it.tbl) b.appendChild(tblEl(it.tbl, 'htbl'));
  if (it.qa) b.appendChild(el('div', 'hqt', it.qa));
  if (it.img) it.img.forEach(src => { const im = el('img', 'hfig'); im.src = src; b.appendChild(im); });
  if (it.code) b.appendChild(el('pre', 'hcode', it.code));
  const os = el('div', 'hopts'); it.o.forEach((_, i) => os.appendChild(hpOpt(it, i))); b.appendChild(os);
  if (it.e) { const e = el('div', 'hex'); e.appendChild(el('b', null, (sbOf(it).tex || sbOf(it).ftex) ? 'Шешуі: ' : 'Түсіндірме: ')); const sp = el('span'); hpText(sp, it.e, it); e.appendChild(sp); b.appendChild(e); }
  if (it.f) { const f = el('div', 'hfx'); f.appendChild(el('b', null, 'Формула: ')); const sp = el('span'); tex(sp, it.f, true); f.appendChild(sp); b.appendChild(f); }
  if (!it.e && !it.f && !(it.n && it.n.some(Boolean))) b.appendChild(el('div', 'hex mute', 'Бұл сұраққа түсіндірме әзірге қосылмаған.'));
  return b;
}
function hpPage(num, it) {
  const cls = sbOf(it).cls, pg = el('div', 'hpage' + (cls ? ' ' + cls : ''));
  const top = el('div', 'hptop');
  top.append(el('b', null, 'Кураторға көмекші'), el('span', null, `${isC() ? (blocks() ? SUBJ[it.sj].name + ' · ' + weeksLabel(partOf(it).weeks, true, partOf(it)) : setName(false)) : setName(true)} · Нұсқа №${meta.seed} · ${(st.name || 'Куратор').trim()}`));
  const body = el('div', 'hpbody'), foot = el('div', 'hpfoot', 'JUZ40 · ' + num + '-бет');
  pg.append(top, body, foot);
  return pg;
}
async function buildHelper() {
  const P = $('#print'); P.innerHTML = '';
  P.style.cssText = 'display:block;position:absolute;left:-30000px;top:0';
  await document.fonts.ready;
  const imgs = sel.flatMap(it => it.img || []);
  await Promise.all(imgs.map(src => new Promise(r => { const im = new Image(); im.onload = im.onerror = r; im.src = src; })));
  let n = 1, pg = hpPage(n, sel[0]); P.appendChild(pg);
  let body = pg.querySelector('.hpbody');
  sel.forEach((it, i) => {
    const b = hpBlock(it, i + 1);
    if (isC() && blocks() && i && sel[i - 1].sj !== it.sj) { pg = hpPage(++n, it); P.appendChild(pg); body = pg.querySelector('.hpbody'); }   // әр пән жаңа беттен
    body.appendChild(b);
    if (body.scrollHeight > body.clientHeight + 1 && body.children.length > 1) {
      body.removeChild(b);
      pg = hpPage(++n, it); P.appendChild(pg); body = pg.querySelector('.hpbody'); body.appendChild(b);
    }
  });
  return [...P.querySelectorAll('.hpage')];
}
async function downloadHelper() {
  if (busy || !sel.length) return;
  if (!window.html2canvas || !window.jspdf) { alert('PDF кітапханасы жүктелмеді.'); return; }
  busy = true;
  const btns = document.querySelectorAll('#dl button'); btns.forEach(b => b.disabled = true);
  const pr = $('#prog'), bar = pr.querySelector('i'), lab = pr.querySelector('span'); pr.hidden = false;
  try {
    lab.textContent = 'Көмекші беттер дайындалуда…';
    const pages = await buildHelper();
    const pdf = new jspdf.jsPDF({orientation: 'portrait', unit: 'px', format: [HP_W, HP_H], hotfixes: ['px_scaling'], compress: true});
    for (let i = 0; i < pages.length; i++) {
      lab.textContent = `Көмекші PDF: ${i + 1} / ${pages.length}`;
      bar.style.width = ((i + 1) / pages.length * 100) + '%';
      const cv = await html2canvas(pages[i], {scale: 1, width: HP_W, height: HP_H, backgroundColor: '#ffffff', logging: false, windowWidth: HP_W, windowHeight: HP_H});
      if (i) pdf.addPage([HP_W, HP_H], 'portrait');
      pdf.addImage(cv.toDataURL('image/jpeg', 0.9), 'JPEG', 0, 0, HP_W, HP_H, undefined, 'FAST');
      if (i % 4 === 3) await new Promise(r => setTimeout(r, 0));
    }
    pdf.save(fileTag() + '_кураторға_көмекші.pdf');
    lab.textContent = `Дайын: ${pages.length} бет ✓`;
  } catch (e) {
    console.error(e); lab.textContent = 'Қате шықты: көмекші PDF жасалмады.';
  } finally {
    $('#print').style.cssText = ''; $('#print').innerHTML = '';
    btns.forEach(b => b.disabled = false); busy = false;
  }
}

/* ---------- жинақ панелі ---------- */
const keepPart = () => parts.find(p => p.subj === st.subj) || parts[0];
function endCombo() { combo = false; if (parts.length > 1) parts = [keepPart()]; compose(); }
function clearGrid(msg) { $('#grid').innerHTML = ''; $('#dl').hidden = true; $('#summary').textContent = msg; }
function redo() { compose(); if (sel.length) render(); else { clearGrid('Апта мен сұрақ санын таңдап, батырманы бас.'); comboUI(); } }
function pickSubj() {
  const box = $('#exBody'); box.innerHTML = ''; box.append(el('h3', null, 'Қай пәнді қосасың?'), el('p', 'exw', 'Пәнді таңдаған соң оның апталары мен сұрақ санын бөлек белгілейсің.'));
  const g = el('div', 'cmpick');
  HOME.filter(([k]) => SUBJ[k]).forEach(([k, name, ic]) => { const p = parts.find(x => x.subj === k), b = el('button', p ? 'has' : ''); b.type = 'button'; b.append(el('i', null, ic), el('span', null, name)); if (p) b.appendChild(el('small', null, `✓ ${p.items.length}`)); b.onclick = () => { $('#exDlg').close(); location.hash = k; }; g.appendChild(b); });
  box.appendChild(g); $('#exDlg').showModal();
}
function comboUI() {
  const B = $('#combo'); B.innerHTML = ''; B.classList.toggle('on', combo);
  const has = parts.find(p => p.subj === st.subj);
  $('#go').textContent = !combo ? 'Сұрақтарды құрастыру' : has ? 'Осы пәнді жаңарту' : 'Жинаққа қосу';
  if (!combo) {
    const b = el('button', 'cmadd', '＋ Басқа пәнмен біріктіру'); b.type = 'button';
    b.onclick = async () => { combo = true; if (!parts.length && !(await build())) { combo = false; comboUI(); return; } comboUI(); pickSubj(); };
    B.appendChild(b); return;
  }
  const n = parts.reduce((s, p) => s + p.items.length, 0);
  B.appendChild(el('b', null, parts.length ? `Жинақ: ${parts.length} пән · ${n} сұрақ` : 'Жинақ әзірге бос'));
  parts.forEach(p => {
    const r = el('div', 'cmrow' + (p.subj === st.subj ? ' cur' : '')), a = el('button', 'cmgo'), x = el('button', 'cmx', '✕'); a.type = x.type = 'button';
    a.append(el('span', null, SUBJ[p.subj].name), el('small', null, `${weeksLabel(p.weeks, false, p)} · ${p.items.length} сұрақ`)); a.title = 'Осы пәннің баптауын ашу'; a.onclick = () => { location.hash = p.subj; };
    x.title = 'Жинақтан алып тастау'; x.setAttribute('aria-label', SUBJ[p.subj].name + ' пәнін жинақтан алып тастау'); x.onclick = () => { parts = parts.filter(y => y !== p); redo(); };
    r.append(a, x); B.appendChild(r);
  });
  if (!has) B.appendChild(el('div', 'cmnew', `${S().name}: апталар мен сұрақ санын таңдап, «Жинаққа қосу» бас.`));
  if (parts.length > 1) {
    const s = el('div', 'seg'); [['blk', 'Пән-пәнімен'], ['mix', 'Бәрін араластыру']].forEach(([v, t]) => { const l = el('label'), i = el('input'); i.type = 'radio'; i.name = 'cmix'; i.checked = (v === 'mix') === !blocks(); i.onchange = () => { st.cmix = v; save(); redo(); }; l.append(i, document.createTextNode(' ' + t)); s.appendChild(l); }); B.appendChild(s);
  }
  const f = el('div', 'cmft'), a = el('button', 'cmadd', '＋ Пән қосу'), c = el('button', 'cmend', 'Біріктіруді тоқтату'); a.type = c.type = 'button'; a.onclick = pickSubj;
  c.onclick = () => { if (parts.length > 1 && !confirm(`Жинақ тарайды, тек «${SUBJ[keepPart().subj].name}» пәнінің сұрақтары қалады. Тоқтатамыз ба?`)) return; endCombo(); redo(); };
  f.append(a, c); B.appendChild(f);
}

function home() {
  $('#cmHome').textContent = combo ? 'Біріктіруді тоқтату' : '＋ Бірнеше пәнді біріктіру'; $('#cmHome').classList.toggle('on', combo);
  $('#cmHint').textContent = !combo ? '' : parts.length ? `Жинақта: ${parts.map(p => `${SUBJ[p.subj].name} (${p.items.length})`).join(', ')}. Келесі пәнді таңда.` : 'Біріктіру режимі: алдымен бірінші пәнді таңда, сосын басқаларын қосасың.';
  const g = $('#subjGrid'); g.innerHTML = '';
  HOME.forEach(([k, name, ic]) => {
    const ok = !!SUBJ[k];
    const c = el(ok ? 'a' : 'div', 'sc-card ' + (ok ? 'on c-' + k : 'off'));
    if (ok) c.href = '#' + k;
    const wk = ok && SUBJ[k].weeks() ? SUBJ[k].weeks().filter(x => !x.soon).length : 0;
    c.append(el('i', null, ic), el('b', null, name), el('small', null, ok ? (combo && parts.some(p => p.subj === k) ? `✓ жинақта ${parts.find(p => p.subj === k).items.length} сұрақ` : `${wk} апта · сұрақ слайдтары`) : 'Жақында'));
    g.appendChild(c);
  });
}
function route(onChange) {
  const k = location.hash.slice(1);
  const on = !!SUBJ[k];
  $('#home').hidden = on; $('#cons').hidden = !on;
  document.body.classList.toggle('t-hist', on && k === 'hist');
  document.body.classList.toggle('t-math', on && k === 'math');
  document.body.classList.toggle('t-bio', on && k === 'bio');
  document.body.classList.toggle('t-chem', on && k === 'chem');
  document.body.classList.toggle('t-ms', on && k === 'msav');
  document.body.classList.toggle('t-geom', on && k === 'geom');
  document.body.classList.toggle('t-geo', on && k === 'geo');
  document.body.classList.toggle('t-wh', on && k === 'wh');
  document.body.classList.toggle('t-adeb', on && k === 'adeb');
  document.body.classList.toggle('t-kaz', on && k === 'kaz');
  document.body.classList.toggle('t-law', on && k === 'law');
  document.body.classList.toggle('t-phys', on && k === 'phys');
  document.body.classList.toggle('t-rus', on && k === 'rus');
  document.body.classList.toggle('t-eng', on && k === 'eng');
  document.body.classList.toggle('t-lit', on && k === 'lit');
  if (!on) { home(); $('#subTitle').textContent = 'Пәнді таңда'; return; }
  if (st.subj !== k && onChange) onChange();
  if (st.subj !== k) { st.tpBy = st.tpBy || {}; st.tpBy[st.subj] = st.tp; st.tp = st.tpBy[k] || [1]; }          // әр пәннің таңдалған тақырыптары бөлек сақталады
  if (SUBJ[k].topics) st.tp = st.tp.filter(n => SUBJ[k].topics().some(t => t.n === n));
  st.subj = k; if (!st.wk[k]) st.wk[k] = [1];
  const cp = combo && parts.find(p => p.subj === k); if (cp) ['A', 'B', 'C'].forEach(L => { st['n' + L] = cp.cnt[L]; $('#n' + L).value = cp.cnt[L]; });   // жинақтағы пәннің сақталған саны
  save(); fillWeeks(); comboUI();
  window.scrollTo(0, 0);
}
gate().then(() => { bind(); route(); });
})();
