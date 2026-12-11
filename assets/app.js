/* JUZ40 сұрақ конструкторы */
(() => {
const $ = s => document.querySelector(s);
const LS = 'juz40-qgen-v1';
/* subjects: each has its own weeks list, data files and slide theme */
const SUBJ = {
  inf: {name: 'Информатика', short: 'Информатика', file: w => `data/w${pad(w)}.js`, key: w => w, weeks: () => window.WEEKS, cls: '', icon: 'assets/icon.png'},
  hist: {name: 'Қазақстан тарихы', short: 'Тарих', file: w => `data/hist/h${pad(w)}.js`, key: w => 'h' + w, weeks: () => window.HWEEKS, cls: 'hist', icon: 'assets/icon_hist.png', eras: () => window.HERAS},
  math: {name: 'Математика', short: 'Математика', file: w => `data/math/m${pad(w)}.js`, key: w => 'm' + w, weeks: () => window.MWEEKS, cls: 'math', icon: 'assets/icon_math.png', tex: true},
  bio: {name: 'Биология', short: 'Биология', file: w => `data/bio/b${pad(w)}.js`, key: w => 'b' + w, weeks: () => window.BWEEKS, cls: 'bio', icon: 'assets/icon_bio.png'}
};
/* all subjects on the home page; only those in SUBJ are ready */
const HOME = [['math', 'Математика', '∑'], ['inf', 'Информатика', '</>'], ['hist', 'Қазақстан тарихы', '⌛'], ['bio', 'Биология', '❦'],
  ['msav', 'Математикалық сауаттылық', '%'], ['geom', 'Геометрия', '△'], ['chem', 'Химия', '⚗'],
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
const st = Object.assign({subj: 'inf', wk: {}, mode: 'week', eras: [1], name: '', tag: 'SMART', nA: 10, nB: 6, nC: 4, ord: 'level'}, JSON.parse(localStorage.getItem(LS) || '{}'));
if (!SUBJ[st.subj]) st.subj = 'inf';
if (!st.tag || !st.tag.trim()) st.tag = 'SMART';
if (!st.wk.inf) st.wk.inf = Array.isArray(st.weeks) && st.weeks.length ? st.weeks : [1];
if (!st.wk.hist) st.wk.hist = [1];
if (!st.wk.math) st.wk.math = [1];
if (!st.wk.bio) st.wk.bio = [1];
delete st.weeks;
const S = () => SUBJ[st.subj];
const WK = () => S().weeks();
const eraMode = () => !!SUBJ[st.subj].eras && st.mode === 'era';
/* currently selected weeks (in era mode: all weeks of the chosen eras) */
function curWeeks() {
  if (eraMode()) return [...new Set(st.eras.flatMap(e => (HERAS.find(x => x.n === e) || {weeks: []}).weeks))].sort((a, b) => a - b);
  return st.wk[st.subj].slice();
}
const wInfo = n => WK().find(x => x.n === n);
const cntOf = (n, L) => { const x = wInfo(n); return x && x.cnt ? x.cnt[L] : {A: 100, B: 60, C: 40}[L]; };
const avail = L => curWeeks().reduce((s, n) => s + cntOf(n, L), 0);
let sel = [];          // selected items in order
let meta = null;       // {weeks, seed, cnt}
let showAll = false;

/* ---------- helpers ---------- */
const pad = n => String(n).padStart(2, '0');
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, r) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function el(tag, cls, txt) { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
function save() { localStorage.setItem(LS, JSON.stringify(st)); }
function bank(w, subj) { const sb = SUBJ[subj || st.subj]; return window.QBANK && QBANK[sb.key(w)]; }
function loadWeek(w) {
  const subj = st.subj, sb = SUBJ[subj];
  return new Promise((ok, bad) => {
    if (bank(w, subj)) return ok(bank(w, subj));
    const s = document.createElement('script'); s.src = sb.file(w);
    s.onload = () => bank(w, subj) ? ok(bank(w, subj)) : bad(); s.onerror = bad; document.head.appendChild(s);
  });
}

/* ---------- slide builders ---------- */
function frame(subj) {
  const sb = SUBJ[subj || (meta && meta.subj) || st.subj];
  const s = el('div', 'slide' + (sb.cls ? ' ' + sb.cls : ''));
  const bg = el('img', 'bg'); bg.src = sb.cls ? `assets/bg_${sb.cls}.svg` : 'assets/bg.svg'; s.appendChild(bg);
  const h = el('div', 'hdr'), c = el('div', 'hcard'), sub = el('div', 'subj');
  const ic = el('img'); ic.src = sb.icon; sub.append(ic, el('i'), el('span', null, sb.name));
  c.append(sub, el('div', 'who', st.name.trim() || 'Куратор'));
  h.append(c, el('div', 'tag', st.tag.trim() || 'SMART'));
  const lg = el('img', 'logo'); lg.src = 'assets/logo.png';
  s.append(h, lg);
  return s;
}
function qSlide(item, n) {
  const s = frame();
  const card = el('div', 'qcard');
  card.append(el('div', 'qn', `${n}-сұрақ`));
  const isTex = SUBJ[(meta && meta.subj) || st.subj].tex;
  const qt = isTex ? tex(el('div', 'qt tex'), item.q) : el('div', 'qt', item.q);
  if (item.code) { const pre = el('pre', null, item.code); qt.appendChild(pre); }
  card.appendChild(qt);
  const opts = el('div', item.code ? 'opts mono' : 'opts');
  item.o.forEach((o, i) => { const r = el('div', 'opt'); r.append(el('b', null, 'ABCD'[i]), isTex ? tex(el('span', 'tex'), o, true) : el('span', null, o)); opts.appendChild(r); });
  s.append(card, opts);
  return s;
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
function weeksLabel(ws, long) {
  if (meta && meta.eras && meta.eras.length && ws === meta.weeks) {
    const names = meta.eras.map(e => HERAS.find(x => x.n === e).title);
    return meta.eras.length === 5 ? 'Барлық дәуірлер' : names.join(', ');
  }
  if (ws.length === 20) return 'Барлық 20 апта';
  if (ws.length === 1) { const W = WK().find(w => w.n === ws[0]); return `${ws[0]}-апта` + (long && W ? ` · ${W.title}` : ''); }
  // compress ranges: 1-3, 5, 7-9
  const parts = []; let a = ws[0], b = ws[0];
  for (const w of ws.slice(1).concat([null])) {
    if (w === b + 1) { b = w; continue; }
    parts.push(a === b ? `${a}` : `${a}–${b}`); a = b = w;
  }
  return parts.join(', ') + '-апталар';
}
function keySlides(list) {
  const out = [];
  for (let p = 0; p < list.length; p += 100) {
    const s = frame(), part = list.slice(p, p + 100);
    const hd = el('div', 'akhead');
    hd.append(el('h2', null, 'Жауаптар кілті' + (list.length > 100 ? ` (${p / 100 + 1}/${Math.ceil(list.length / 100)})` : '')),
      el('p', null, `${SUBJ[meta.subj].name} · ${weeksLabel(meta.weeks, true)} · ${list.length} сұрақ · A ${meta.cnt.A} / B ${meta.cnt.B} / C ${meta.cnt.C} · Нұсқа №${meta.seed}`));
    const g = el('div', 'akgrid');
    const multi = meta.weeks.length > 1;
    part.forEach((it, i) => {
      const c = el('div', 'ak');
      c.append(el('span', 'n', (p + i + 1) + '.'), el('span', 'l', 'ABCD'[it.a]), el('span', 'lv', multi ? `${it.l}·${it.w}` : it.l));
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
  $('#modeBar').hidden = !SUBJ[st.subj].eras;
  document.querySelectorAll('#modeBar button').forEach(b => b.classList.toggle('on', b.dataset.m === st.mode));
  $('#selTitle').textContent = eraMode() ? '1. Дәуірлер' : '1. Апталар (тақырыптар)';
  $('#subTitle').textContent = S().name;
  if (eraMode()) {
    HERAS.forEach(e => {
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
  if (eraMode()) st.eras = on ? HERAS.map(e => e.n) : [];
  else st.wk[st.subj] = on ? WK().filter(x => !x.soon).map(x => x.n) : [];
  save(); showWeek();
}
function showWeek() {
  const ws = curWeeks(), k = ws.length;
  const av = {A: avail('A'), B: avail('B'), C: avail('C')};
  if (!k) { $('#weekInfo').textContent = eraMode() ? 'Кемінде бір дәуір таңда.' : 'Кемінде бір апта таңда.'; }
  else if (eraMode()) $('#weekInfo').textContent = `${st.eras.length} дәуір · ${k} апта (${ws[0]}–${ws[k - 1]}). Сұрақтар апталар арасында тең бөлінеді. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`;
  else if (k === 1) { const x = wInfo(ws[0]); $('#weekInfo').textContent = `${x.m}-ай, ${x.w}-апта. Тақырыптар: ${x.topics.join('; ')}. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`; }
  else $('#weekInfo').textContent = `${weeksLabel(ws)} таңдалды (${k}). Сұрақтар апталар арасында тең бөлінеді. Қолжетімді: A ${av.A} · B ${av.B} · C ${av.C}.`;
  $('#wkCount').textContent = eraMode() ? `${st.eras.length} / 5` : (k ? `${k} / 20` : '0');
  ['A', 'B', 'C'].forEach(L => { const inp = $('#n' + L); inp.max = Math.max(0, av[L]); inp.nextElementSibling.textContent = '/ ' + av[L]; if (k && +inp.value > av[L]) { inp.value = av[L]; st['n' + L] = av[L]; } });
}
function bind() {
  $('#name').value = st.name; $('#tag').value = st.tag;
  ['nA', 'nB', 'nC'].forEach(k => $('#' + k).value = st[k]);
  document.querySelector(`input[name=ord][value=${st.ord}]`).checked = true;
  $('#seed').value = Math.floor(Math.random() * 9000) + 1000;
  const reset = () => { sel = []; meta = null; $('#grid').innerHTML = ''; $('#dl').hidden = true; $('#summary').textContent = 'Апта мен сұрақ санын таңдап, «Сұрақтарды құрастыру» батырмасын бас.'; };
  window.onhashchange = () => route(reset);
  $('#back').onclick = () => { location.hash = ''; };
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
  $('#pdfAll').onclick = () => downloadPdf(true, true);
  $('#pdfQ').onclick = () => downloadPdf(true, false);
  $('#pdfA').onclick = () => downloadPdf(false, true);
  $('#prnt').onclick = () => printOut(true, true);
  $('#txtA').onclick = txt;
  $('#pdfH').onclick = downloadHelper;
}
function clamp(k, v) { return Math.max(0, Math.min(avail(k[1]), parseInt(v) || 0)); }
function relabel() {
  document.querySelectorAll('.slide .who').forEach(e => e.textContent = st.name.trim() || 'Куратор');
  document.querySelectorAll('.slide .tag').forEach(e => e.textContent = st.tag.trim() || 'SMART');
}

async function build() {
  const ws = curWeeks();
  if (!ws.length) { $('#summary').textContent = eraMode() ? 'Кемінде бір дәуір таңда.' : 'Кемінде бір апта таңда.'; return; }
  ['nA', 'nB', 'nC'].forEach(k => { st[k] = clamp(k, $('#' + k).value); $('#' + k).value = st[k]; });
  save();
  if (!(st.nA + st.nB + st.nC)) { $('#summary').textContent = 'Кемінде 1 сұрақ таңда.'; return; }
  $('#summary').textContent = 'Сұрақтар жүктелуде…';
  try { await Promise.all(ws.map(loadWeek)); } catch (e) { $('#summary').textContent = 'Кейбір апталардың сұрақтары жүктелмеді.'; return; }
  const seed = parseInt($('#seed').value) || 1;
  const r = rng(seed * 7919 + ws.reduce((s, w) => s * 31 + w, {hist: 11, bio: 13}[st.subj] || 7));
  let pick = [];
  for (const [L, n] of [['A', st.nA], ['B', st.nB], ['C', st.nC]]) {
    // share n between weeks as evenly as possible (weeks with fewer questions pass their rest on)
    const share = {}; ws.forEach(w => share[w] = 0);
    let left = n, open = ws.slice();
    while (left > 0 && open.length) {
      const per = Math.max(1, Math.floor(left / open.length));
      for (const w of shuffle(open, r)) { if (!left) break; const cap = bank(w).items.filter(i => i.l === L).length; const add = Math.min(per, cap - share[w], left); share[w] += add; left -= add; }
      open = open.filter(w => share[w] < bank(w).items.filter(i => i.l === L).length);
    }
    let lv = [];
    for (const w of ws) {
      const pool = shuffle(bank(w).items.filter(i => i.l === L), r).slice(0, share[w]);
      lv = lv.concat(pool.map(i => Object.assign({w}, i)));
    }
    pick = pick.concat(ws.length > 1 ? shuffle(lv, r) : lv);
  }
  if (st.ord === 'mix') pick = shuffle(pick, r);
  sel = pick; showAll = false;
  const cnt = {A: 0, B: 0, C: 0}; pick.forEach(i => cnt[i.l]++);
  meta = {subj: st.subj, weeks: ws, eras: eraMode() ? st.eras.slice() : null, seed, cnt};
  render();
}
function render() {
  const g = $('#grid'); g.innerHTML = '';
  $('#summary').innerHTML = '';
  const b = el('b', null, SUBJ[meta.subj].name + ' · ' + weeksLabel(meta.weeks, true));
  $('#summary').append(b, document.createTextNode(` — ${sel.length} сұрақ (A ${meta.cnt.A} · B ${meta.cnt.B} · C ${meta.cnt.C}) + жауаптар беті · Нұсқа №${meta.seed}`));
  const LIM = showAll ? sel.length : Math.min(sel.length, 60);
  sel.slice(0, LIM).forEach((it, i) => g.appendChild(thumb(qSlide(it, i + 1), it, i)));
  if (LIM < sel.length) {
    const more = el('button', 'more', `Тағы ${sel.length - LIM} сұрақты көрсету (PDF-ке бәрі кіреді)`);
    more.onclick = () => { showAll = true; render(); };
    g.appendChild(more);
  }
  keySlides(sel).forEach(s => g.appendChild(thumb(s)));
  requestAnimationFrame(scaleThumbs);
  $('#dl').hidden = false;
}
function thumb(s, it, idx) {
  const t = el('div', 'thumb'), sc = el('div', 'sc');
  sc.appendChild(s); t.appendChild(sc);
  const m = el('div', 'meta');
  if (it) {
    m.append(el('span', 'lv lvbg' + it.l, it.l), el('span', null, `${idx + 1}-сұрақ · ${it.w}-апта · ${it.t}`));
    const sw = el('button', null, '↻ ауыстыру'); sw.title = 'Осы апта мен деңгейдің басқа сұрағына ауыстыру';
    sw.onclick = () => swap(idx);
    m.append(el('span', 'ans', 'Жауап: ' + 'ABCD'[it.a]), sw);
  } else m.append(el('span', null, 'Жауаптар беті'));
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
  const pool = bank(cur.w, meta.subj).items.filter(x => x.l === cur.l && !used.has(x.id));
  if (!pool.length) { alert('Бұл апта мен деңгейде бос сұрақ қалмады.'); return; }
  sel[i] = Object.assign({w: cur.w}, pool[Math.floor(Math.random() * pool.length)]);
  if (!String(meta.seed).endsWith('*')) meta.seed = meta.seed + '*';     // selection no longer reproducible by seed alone
  render();
}
function fileTag() {
  const ws = meta.weeks;
  let w = ws.length === 20 ? 'барлық-апта' : ws.length === 1 ? `${pad(ws[0])}-апта` : `апталар-${weeksLabel(ws.slice()).replace('-апталар', '').replace(/, /g, '_').replace(/–/g, '-')}`;
  if (meta.eras) w = meta.eras.length === 5 ? 'барлық-дәуір' : 'дәуір-' + meta.eras.join('_');
  return `JUZ40_${SUBJ[meta.subj].short}_${w}_${(st.name || 'Куратор').trim().replace(/\s+/g, '_')}_${sel.length}сұрақ`;
}
async function printOut(q, a) {
  const P = $('#print'); P.innerHTML = '';
  if (q) sel.forEach((it, i) => P.appendChild(qSlide(it, i + 1)));
  if (a) keySlides(sel).forEach(s => P.appendChild(s));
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
  P.style.cssText = 'display:block;position:absolute;left:-30000px;top:0';
  await document.fonts.ready;
  await Promise.all([...P.querySelectorAll('img')].map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; })));
  P.querySelectorAll('.slide').forEach(s => s.querySelector('.qcard') && fit(s));
  return P;
}
let busy = false;
async function downloadPdf(q, a) {
  if (busy || !sel.length) return;
  if (!window.html2canvas || !window.jspdf) { printOut(q, a); return; }
  busy = true;
  try { await document.fonts.ready; } catch (e) {}
  const btns = document.querySelectorAll('#dl button'); btns.forEach(b => b.disabled = true);
  const pr = $('#prog'), bar = pr.querySelector('i'), lab = pr.querySelector('span'); pr.hidden = false;
  try {
    const P = await buildPrint(q, a);
    P.classList.add('cap');
    const slides = [...P.querySelectorAll('.slide')];
    const pdf = new jspdf.jsPDF({orientation: 'landscape', unit: 'px', format: [1920, 1080], hotfixes: ['px_scaling'], compress: true});
    for (let i = 0; i < slides.length; i++) {
      lab.textContent = `PDF дайындалуда: ${i + 1} / ${slides.length}`;
      bar.style.width = ((i + 1) / slides.length * 100) + '%';
      const cv = await html2canvas(slides[i], {scale: 1, width: 1920, height: 1080, backgroundColor: '#ffffff', logging: false, useCORS: true, windowWidth: 1920, windowHeight: 1080});
      if (i) pdf.addPage([1920, 1080], 'landscape');
      pdf.addImage(cv.toDataURL('image/jpeg', 0.88), 'JPEG', 0, 0, 1920, 1080, undefined, 'FAST');
      if (i % 5 === 4) await new Promise(r => setTimeout(r, 0));
    }
    lab.textContent = 'Файл сақталуда…';
    pdf.save(fileTag() + (q ? '' : '_жауаптар') + '.pdf');
    lab.textContent = `Дайын: ${slides.length} бет жүктелді ✓`;
  } catch (e) {
    console.error(e); lab.textContent = 'Қате шықты. «Браузер арқылы басып шығару» батырмасын қолданыңыз.';
  } finally {
    $('#print').style.cssText = ''; $('#print').innerHTML = ''; $('#print').classList.remove('cap');
    btns.forEach(b => b.disabled = false); busy = false;
  }
}
function txt() {
  const lines = [`JUZ40 · ${SUBJ[meta.subj].name} · ${weeksLabel(meta.weeks, true)}`, `Куратор: ${st.name || '—'}`, `Сұрақ саны: ${sel.length} (A ${meta.cnt.A} · B ${meta.cnt.B} · C ${meta.cnt.C}) · Нұсқа №${meta.seed}`, '',
    ...sel.map((it, i) => `${i + 1}. ${'ABCD'[it.a]}    (${it.w}-апта · ${it.l}-деңгей · ${it.id})`)];
  const b = new Blob([lines.join('\r\n')], {type: 'text/plain;charset=utf-8'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(b);
  a.download = fileTag() + '_жауаптар.txt'; a.click();
}

/* ---------- Кураторға көмекші: A4 pages with explanations ---------- */
const HP_W = 1240, HP_H = 1754, HP_BODY = 1754 - 2 * 70;
function hpText(node, src) { return S_tex() ? tex(node, src) : (node.textContent = src, node); }
function S_tex() { return !!SUBJ[meta.subj].tex; }
function hpOpt(it, i) {
  const ok = i === it.a, r = el('div', 'hopt' + (ok ? ' ok' : ''));
  r.appendChild(el('b', null, 'ABCD'[i]));
  const body = el('div', 'hob');
  const t = el('span', 'hot'); S_tex() ? tex(t, it.o[i], true) : (t.textContent = it.o[i]);
  body.appendChild(t);
  if (ok) body.appendChild(el('em', 'hok', ' ✓ дұрыс жауап'));
  const note = it.n && it.n[i];
  if (note) { const nn = el('div', 'hnote'); hpText(nn, note); body.appendChild(nn); }
  r.appendChild(body);
  return r;
}
function hpBlock(it, n) {
  const b = el('div', 'hq');
  const h = el('div', 'hqh');
  h.append(el('span', 'hn', n + '.'), el('span', 'hlv lvbg' + it.l, it.l), el('span', 'hmeta', `${it.w}-апта · ${it.t}`));
  b.appendChild(h);
  const q = el('div', 'hqt'); hpText(q, it.q); b.appendChild(q);
  if (it.code) b.appendChild(el('pre', 'hcode', it.code));
  const os = el('div', 'hopts'); it.o.forEach((_, i) => os.appendChild(hpOpt(it, i))); b.appendChild(os);
  if (it.e) { const e = el('div', 'hex'); e.appendChild(el('b', null, S_tex() ? 'Шешуі: ' : 'Түсіндірме: ')); const sp = el('span'); hpText(sp, it.e); e.appendChild(sp); b.appendChild(e); }
  if (it.f) { const f = el('div', 'hfx'); f.appendChild(el('b', null, 'Формула: ')); const sp = el('span'); tex(sp, it.f, true); f.appendChild(sp); b.appendChild(f); }
  if (!it.e && !it.f && !(it.n && it.n.some(Boolean))) b.appendChild(el('div', 'hex mute', 'Бұл сұраққа түсіндірме әзірге қосылмаған.'));
  return b;
}
function hpPage(num) {
  const pg = el('div', 'hpage' + (SUBJ[meta.subj].cls ? ' ' + SUBJ[meta.subj].cls : ''));
  const top = el('div', 'hptop');
  top.append(el('b', null, 'Кураторға көмекші'), el('span', null, `${SUBJ[meta.subj].name} · ${weeksLabel(meta.weeks, true)} · Нұсқа №${meta.seed} · ${(st.name || 'Куратор').trim()}`));
  const body = el('div', 'hpbody'), foot = el('div', 'hpfoot', 'JUZ40 · ' + num + '-бет');
  pg.append(top, body, foot);
  return pg;
}
async function buildHelper() {
  const P = $('#print'); P.innerHTML = '';
  P.style.cssText = 'display:block;position:absolute;left:-30000px;top:0';
  await document.fonts.ready;
  let n = 1, pg = hpPage(n); P.appendChild(pg);
  let body = pg.querySelector('.hpbody');
  sel.forEach((it, i) => {
    const b = hpBlock(it, i + 1);
    body.appendChild(b);
    if (body.scrollHeight > body.clientHeight + 1 && body.children.length > 1) {
      body.removeChild(b);
      pg = hpPage(++n); P.appendChild(pg); body = pg.querySelector('.hpbody'); body.appendChild(b);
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

function home() {
  const g = $('#subjGrid'); g.innerHTML = '';
  HOME.forEach(([k, name, ic]) => {
    const ok = !!SUBJ[k];
    const c = el(ok ? 'a' : 'div', 'sc-card ' + (ok ? 'on c-' + k : 'off'));
    if (ok) c.href = '#' + k;
    const wk = ok && SUBJ[k].weeks() ? SUBJ[k].weeks().length : 0;
    c.append(el('i', null, ic), el('b', null, name), el('small', null, ok ? `${wk} апта · сұрақ слайдтары` : 'Жақында'));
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
  if (!on) { home(); $('#subTitle').textContent = 'Пәнді таңда'; return; }
  if (st.subj !== k && onChange) onChange();
  st.subj = k; if (!st.wk[k]) st.wk[k] = [1]; save(); fillWeeks();
  window.scrollTo(0, 0);
}
bind(); route();
})();
