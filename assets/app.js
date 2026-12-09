/* JUZ40 сұрақ конструкторы */
(() => {
const READY = Array.from({length: 20}, (_, i) => i + 1);                       // weeks whose data/wNN.js exists
const NEED = {A: 100, B: 60, C: 40};
const $ = s => document.querySelector(s);
const LS = 'juz40-qgen-v1';
const st = Object.assign({weeks: [1], name: '', tag: 'SMART', nA: 10, nB: 6, nC: 4, ord: 'level'}, JSON.parse(localStorage.getItem(LS) || '{}'));
if (!Array.isArray(st.weeks) || !st.weeks.length) st.weeks = [st.week || 1];
let sel = [];          // selected items in order
let meta = null;       // {weeks, seed, cnt}
let showAll = false;

/* ---------- helpers ---------- */
const pad = n => String(n).padStart(2, '0');
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, r) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function el(tag, cls, txt) { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
function save() { localStorage.setItem(LS, JSON.stringify(st)); }
function loadWeek(w) {
  return new Promise((ok, bad) => {
    if (window.QBANK && QBANK[w]) return ok(QBANK[w]);
    const s = document.createElement('script'); s.src = `data/w${pad(w)}.js`;
    s.onload = () => (window.QBANK && QBANK[w]) ? ok(QBANK[w]) : bad(); s.onerror = bad; document.head.appendChild(s);
  });
}

/* ---------- slide builders ---------- */
function frame() {
  const s = el('div', 'slide');
  const bg = el('img', 'bg'); bg.src = 'assets/bg.svg'; s.appendChild(bg);
  const h = el('div', 'hdr'), c = el('div', 'hcard'), sub = el('div', 'subj');
  const ic = el('img'); ic.src = 'assets/icon.png'; sub.append(ic, el('i'), el('span', null, 'Информатика'));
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
  const qt = el('div', 'qt', item.q);
  if (item.code) { const pre = el('pre', null, item.code); qt.appendChild(pre); }
  card.appendChild(qt);
  const opts = el('div', item.code ? 'opts mono' : 'opts');
  item.o.forEach((o, i) => { const r = el('div', 'opt'); r.append(el('b', null, 'ABCD'[i]), el('span', null, o)); opts.appendChild(r); });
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
  if (ws.length === 20) return 'Барлық 20 апта';
  if (ws.length === 1) { const W = WEEKS.find(w => w.n === ws[0]); return `${ws[0]}-апта` + (long && W ? ` · ${W.title}` : ''); }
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
      el('p', null, `${weeksLabel(meta.weeks, true)} · ${list.length} сұрақ · A ${meta.cnt.A} / B ${meta.cnt.B} / C ${meta.cnt.C} · Нұсқа №${meta.seed}`));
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
  const box = $('#weeks');
  st.weeks = st.weeks.filter(w => READY.includes(w)); if (!st.weeks.length) st.weeks = [1];
  WEEKS.forEach(x => {
    const lab = el('label', 'wk'); lab.title = `${x.m}-ай, ${x.w}-апта. ${x.topics.join(', ')}`;
    const cb = el('input'); cb.type = 'checkbox'; cb.value = x.n; cb.checked = st.weeks.includes(x.n); cb.disabled = !READY.includes(x.n);
    cb.onchange = () => { st.weeks = [...box.querySelectorAll('input:checked')].map(i => +i.value).sort((a, b) => a - b); save(); showWeek(); };
    lab.append(cb, el('b', null, x.n), el('span', null, x.title));
    box.appendChild(lab);
  });
  showWeek();
}
function setAll(on) { document.querySelectorAll('#weeks input').forEach(i => { if (!i.disabled) i.checked = on; }); st.weeks = on ? READY.slice() : []; save(); showWeek(); }
function showWeek() {
  const k = st.weeks.length;
  if (!k) { $('#weekInfo').textContent = 'Кемінде бір апта таңда.'; }
  else if (k === 1) { const x = WEEKS.find(w => w.n === st.weeks[0]); $('#weekInfo').textContent = `${x.m}-ай, ${x.w}-апта. Тақырыптар: ${x.topics.join(', ')}.`; }
  else $('#weekInfo').textContent = `${weeksLabel(st.weeks)} таңдалды (${k}). Сұрақтар апталар арасында тең бөлінеді. Қолжетімді: A ${100 * k} · B ${60 * k} · C ${40 * k}.`;
  $('#wkCount').textContent = k ? `${k} / 20` : '0';
  ['A', 'B', 'C'].forEach(L => { const inp = $('#n' + L); inp.max = NEED[L] * Math.max(1, k); inp.nextElementSibling.textContent = '/ ' + NEED[L] * Math.max(1, k); });
}
function bind() {
  $('#name').value = st.name; $('#tag').value = st.tag;
  ['nA', 'nB', 'nC'].forEach(k => $('#' + k).value = st[k]);
  document.querySelector(`input[name=ord][value=${st.ord}]`).checked = true;
  $('#seed').value = Math.floor(Math.random() * 9000) + 1000;
  $('#wkAll').onclick = () => setAll(true);
  $('#wkNone').onclick = () => setAll(false);
  $('#name').oninput = e => { st.name = e.target.value; save(); relabel(); };
  $('#tag').oninput = e => { st.tag = e.target.value; save(); relabel(); };
  ['nA', 'nB', 'nC'].forEach(k => $('#' + k).oninput = e => { st[k] = clamp(k, e.target.value); save(); });
  document.querySelectorAll('input[name=ord]').forEach(r => r.onchange = e => { st.ord = e.target.value; save(); });
  document.querySelectorAll('.presets button').forEach(b => b.onclick = () => {
    const m = Math.max(1, st.weeks.length);
    let [a, bb, c] = b.dataset.p.split(',').map(Number);
    if (b.dataset.all) { a = 100 * m; bb = 60 * m; c = 40 * m; }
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
}
function clamp(k, v) { const m = NEED[k[1]] * Math.max(1, st.weeks.length); return Math.max(0, Math.min(m, parseInt(v) || 0)); }
function relabel() {
  document.querySelectorAll('.slide .who').forEach(e => e.textContent = st.name.trim() || 'Куратор');
  document.querySelectorAll('.slide .tag').forEach(e => e.textContent = st.tag.trim() || 'SMART');
}

async function build() {
  if (!st.weeks.length) { $('#summary').textContent = 'Кемінде бір апта таңда.'; return; }
  ['nA', 'nB', 'nC'].forEach(k => { st[k] = clamp(k, $('#' + k).value); $('#' + k).value = st[k]; });
  save();
  if (!(st.nA + st.nB + st.nC)) { $('#summary').textContent = 'Кемінде 1 сұрақ таңда.'; return; }
  $('#summary').textContent = 'Сұрақтар жүктелуде…';
  try { await Promise.all(st.weeks.map(loadWeek)); } catch (e) { $('#summary').textContent = 'Кейбір апталардың сұрақтары жүктелмеді.'; return; }
  const seed = parseInt($('#seed').value) || 1;
  const r = rng(seed * 7919 + st.weeks.reduce((s, w) => s * 31 + w, 7));
  const ws = st.weeks.slice();
  let pick = [];
  for (const [L, n] of [['A', st.nA], ['B', st.nB], ['C', st.nC]]) {
    // share n between weeks as evenly as possible; leftovers go to random weeks
    const share = {}; ws.forEach(w => share[w] = Math.floor(n / ws.length));
    shuffle(ws, r).slice(0, n % ws.length).forEach(w => share[w]++);
    let lv = [];
    for (const w of ws) {
      const pool = shuffle(QBANK[w].items.filter(i => i.l === L), r).slice(0, share[w]);
      lv = lv.concat(pool.map(i => Object.assign({w}, i)));
    }
    pick = pick.concat(ws.length > 1 ? shuffle(lv, r) : lv);
  }
  if (st.ord === 'mix') pick = shuffle(pick, r);
  sel = pick; showAll = false;
  meta = {weeks: ws, seed, cnt: {A: st.nA, B: st.nB, C: st.nC}};
  render();
}
function render() {
  const g = $('#grid'); g.innerHTML = '';
  $('#summary').innerHTML = '';
  const b = el('b', null, weeksLabel(meta.weeks, true));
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
  const pool = QBANK[cur.w].items.filter(x => x.l === cur.l && !used.has(x.id));
  if (!pool.length) { alert('Бұл апта мен деңгейде бос сұрақ қалмады.'); return; }
  sel[i] = Object.assign({w: cur.w}, pool[Math.floor(Math.random() * pool.length)]);
  if (!String(meta.seed).endsWith('*')) meta.seed = meta.seed + '*';     // selection no longer reproducible by seed alone
  render();
}
function fileTag() {
  const w = meta.weeks.length === 20 ? 'барлық-апта' : meta.weeks.length === 1 ? `${pad(meta.weeks[0])}-апта` : `апталар-${weeksLabel(meta.weeks).replace('-апталар', '').replace(/, /g, '_').replace(/–/g, '-')}`;
  return `JUZ40_${w}_${(st.name || 'Куратор').trim().replace(/\s+/g, '_')}_${sel.length}сұрақ`;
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
  const lines = [`JUZ40 · Информатика · ${weeksLabel(meta.weeks, true)}`, `Куратор: ${st.name || '—'}`, `Сұрақ саны: ${sel.length} (A ${meta.cnt.A} · B ${meta.cnt.B} · C ${meta.cnt.C}) · Нұсқа №${meta.seed}`, '',
    ...sel.map((it, i) => `${i + 1}. ${'ABCD'[it.a]}    (${it.w}-апта · ${it.l}-деңгей · ${it.id})`)];
  const b = new Blob([lines.join('\r\n')], {type: 'text/plain;charset=utf-8'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(b);
  a.download = fileTag() + '_жауаптар.txt'; a.click();
}

fillWeeks(); bind();
})();
