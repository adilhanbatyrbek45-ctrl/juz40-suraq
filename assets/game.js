/* «Миллионға жол» — куратор өз экранында жүргізетін викторина (проектор, тақта, Zoom). Оқушыға сілтеме жоқ.
   MGame.open({pools: {A,B,C}, title, multi, name(it), q(it), o(it,i), t(it,txt)}) — app.js ашады */
window.MGame = (() => {
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const btn = (c, x, f) => { const b = el('button', c, x); b.type = 'button'; b.onclick = f; return b; };
const LV = {15: {sum: [1000, 2000, 3000, 5000, 10000, 20000, 40000, 60000, 80000, 100000, 150000, 250000, 400000, 600000, 1000000], safe: [5, 10], n: [5, 5, 5]},
  10: {sum: [5000, 10000, 20000, 40000, 80000, 150000, 250000, 400000, 600000, 1000000], safe: [4, 7], n: [4, 3, 3]}};
const money = v => String(v).replace(/\B(?=(\d{3})+$)/g, '\u00A0') + '\u00A0₸';
const HINT = {half: ['50 : 50', 'Екі қате нұсқа жойылады'], vote: ['Топ дауысы', 'Қол көтергендерді санап, диаграмма шығарасың'], tip: ['Кеңес', 'Бір қате нұсқаның неге қате екені ашылады'], swap: ['Ауыстыру', 'Дәл осы деңгейден басқа сұрақ']};
const USED = 'juz40-game-used', CFG = 'juz40-game-cfg';
const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }, store = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
let X, C, R, G = null, ac = null, tick = null, wait = null;

/* ---- дыбыс: бәрі браузерде синтезделеді ---- */
function tone(list) {
  if (!C.snd) return;
  try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume();
    list.forEach(([f, at, d, v = .12, type = 'triangle']) => { const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + at; o.type = type; o.frequency.value = f; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .02); g.gain.exponentialRampToValueAtTime(.0001, t + d); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + d + .05); }); } catch (e) {}
}
const S = {pick: () => tone([[330, 0, .15], [440, .08, .2]]), final: () => tone([[147, 0, .5, .14], [147, .55, .5, .14], [165, 1.1, .6, .14]]), ok: () => tone([[523, 0, .25], [659, .12, .25], [784, .24, .5]]), no: () => tone([[220, 0, .35, .13, 'sawtooth'], [165, .25, .6, .12, 'sawtooth']]), safe: () => tone([[523, 0, .2], [659, .1, .2], [784, .2, .2], [1047, .32, .7]]), beep: () => tone([[880, 0, .08, .07]])};

/* ---- сұрақ таңдау: апта мен пән бойынша кезекпен, бұрынғы ойындарда шықпағандар алдымен ---- */
function order(pool) {
  const old = new Set(load(USED, [])), by = new Map(); shuf(pool).sort((a, b) => old.has(a.id) - old.has(b.id)).forEach(x => { const k = x.sj + x.w; if (!by.has(k)) by.set(k, []); by.get(k).push(x); });
  const L = shuf([...by.values()]), sj = new Map(); L.forEach(a => { const k = a[0].sj; if (!sj.has(k)) sj.set(k, []); sj.get(k).push(a); });
  const seq = [], S1 = shuf([...sj.values()]); for (let i = 0; seq.length < L.length; i++) S1.forEach(a => a[i] && seq.push(a[i]));
  const out = []; for (let i = 0, any = true; any; i++) { any = false; seq.forEach(a => { if (a[i]) { out.push(a[i]); any = true; } }); }
  return out.sort((a, b) => old.has(a.id) - old.has(b.id));
}
function deal() {
  const q = {}; 'ABC'.split('').forEach(l => { q[l] = order(X.pools[l]); });
  G = {q, taken: new Set(), gs: new Set(), log: []};
  const lv = LV[C.len], levels = 'ABC'.split('').flatMap((l, i) => Array(lv.n[i]).fill(l));
  G.teams = C.names.slice(0, C.teams).map((n, i) => ({name: n.trim() || `${i + 1}-команда`, step: 0, done: false, won: 0, hints: {}, qs: []}));
  if (C.teams === 1) G.teams[0].name = 'Топ';
  levels.forEach((l, s) => G.teams.forEach(t => { t.qs[s] = draw(l); })); G.turn = 0;
  return G.teams.every(t => t.qs.every(Boolean));
}
function draw(l) {          // деңгейде сұрақ жетпесе, көршісінен
  for (const k of {A: 'ABC', B: 'BAC', C: 'CBA'}[l]) for (const strict of [1, 0]) { const x = G.q[k].find(y => !G.taken.has(y.id) && (!strict || !y.g || !G.gs.has(y.sj + y.g))); if (x) { G.taken.add(x.id); if (x.g) G.gs.add(x.sj + x.g); return x; } }
  return null;
}
const need = () => C.len * C.teams, have = () => X.pools.A.length + X.pools.B.length + X.pools.C.length;

/* ---- терезе ---- */
function open(ctx) {
  X = ctx; C = Object.assign({len: 15, teams: 1, names: ['1-команда', '2-команда', '3-команда', '4-команда'], sec: 60, snd: true}, load(CFG, {}));
  if (R) R.remove(); R = el('div', 'mg'); R.setAttribute('role', 'dialog'); R.setAttribute('aria-modal', 'true'); R.setAttribute('aria-label', 'Миллионға жол ойыны'); document.body.appendChild(R); document.body.style.overflow = 'hidden';
  addEventListener('keydown', key); addEventListener('beforeunload', guard); addEventListener('resize', fit); setup();
}
const playing = () => G && G.live;
const guard = e => { if (playing()) { e.preventDefault(); e.returnValue = ''; } };
function close() {
  if (playing() && !confirm('Ойын аяқталмады. Жауып тастаймыз ба?')) return;
  stop(); clearTimeout(wait); G = null; R.remove(); R = null; document.body.style.overflow = ''; removeEventListener('keydown', key); removeEventListener('beforeunload', guard); removeEventListener('resize', fit);
  if (document.fullscreenElement) document.exitFullscreen();
}
const full = () => { document.fullscreenElement ? document.exitFullscreen() : R.requestFullscreen && R.requestFullscreen().catch(() => {}); };
function bar(mid) {
  const h = el('header', 'mgh'), lg = el('img'); lg.src = 'assets/logo.png'; lg.alt = 'JUZ40'; const r = el('div', 'mgt');
  const s = btn('mgi', C.snd ? 'Дыбыс: бар' : 'Дыбыс: жоқ', () => { C.snd = !C.snd; store(CFG, C); s.textContent = C.snd ? 'Дыбыс: бар' : 'Дыбыс: жоқ'; if (C.snd) S.pick(); });
  r.append(s, btn('mgi', 'Толық экран', full), btn('mgi', 'Жабу', close)); h.append(lg, mid || el('b', null, 'Миллионға жол'), r); return h;
}
function setup() {
  G = null; R.innerHTML = ''; const m = el('main', 'mgs'), c = el('div', 'mgc'); R.append(bar(), m); m.appendChild(c);
  c.append(el('h2', null, 'Миллионға жол'), el('p', 'sub', X.title));
  const seg = (lab, key, vals, after) => { const f = el('fieldset'); f.appendChild(el('legend', null, lab)); const d = el('div', 'mgseg'); vals.forEach(([v, t]) => { const b = btn(C[key] === v ? 'on' : '', t, () => { C[key] = v; store(CFG, C); setup(); }); b.setAttribute('aria-pressed', C[key] === v); d.appendChild(b); }); f.appendChild(d); if (after) f.appendChild(after); return f; };
  const nm = el('div', 'mgn'); if (C.teams > 1) C.names.slice(0, C.teams).forEach((n, i) => { const x = el('input'); x.type = 'text'; x.maxLength = 18; x.value = n; x.setAttribute('aria-label', `${i + 1}-команданың аты`); x.oninput = () => { C.names[i] = x.value; store(CFG, C); }; nm.appendChild(x); });
  c.append(seg('Кім ойнайды', 'teams', [[1, 'Бүкіл топ бірге'], [2, '2 команда'], [3, '3 команда'], [4, '4 команда']], nm), seg('Ұзақтығы', 'len', [[10, '10 қадам'], [15, '15 қадам']]), seg('Бір сұраққа уақыт', 'sec', [[0, 'Шектеусіз'], [30, '30 с'], [60, '1 мин'], [90, '1,5 мин'], [120, '2 мин']]));
  const few = have() < need(), p = el('p', few ? 'warn' : 'sub', few ? `Бұл ойынға кемінде ${need()} сұрақ керек, таңдалған апталарда ${have()} ғана. Апта қос не команда санын азайт.` : `Сұрақтар таңдалған апталардан алынады, жеңілден қиынға қарай: A → B → C. ${C.teams > 1 ? 'Әр команданың өз сұрақтары бар, кезекпен жауап береді.' : 'Топ ақылдасып бір жауап айтады, сен экранда басасың.'}`);
  const go = btn('mgp', 'Ойынды бастау', () => { deal(); G.live = true; if (!document.fullscreenElement) full(); turn(); }), pv = btn('mgo', 'Сұрақтарды алдын ала қарау', preview); go.disabled = pv.disabled = few;
  const g = el('div', 'mga'); g.append(go, pv); c.append(p, g);
  const d = el('details', 'mgr'); d.appendChild(el('summary', null, 'Ережесі мен батырмалар')); const u = el('ul');
  ['Нұсқаны бас, сосын «Соңғы жауап» бас. Оған дейін ойды өзгертуге болады.', 'Қате жауап берсе, соңғы жанбайтын сомаға түседі. Кез келген сәтте соманы алып тоқтауға болады.', 'Төрт көмек бар, әрқайсысы бір рет: 50 : 50, топ дауысы, кеңес, сұрақты ауыстыру.', 'Пернелер: Space — нұсқаларды ашу және келесі сұрақ, A B C D не 1–4 — таңдау, Enter — соңғы жауап, F — толық экран.'].forEach(t => u.appendChild(el('li', null, t))); d.appendChild(u); c.appendChild(d);
}
function preview() {
  deal(); G.live = false; R.innerHTML = ''; const m = el('main', 'mgs'), c = el('div', 'mgc wide'); R.append(bar(), m); m.appendChild(c);
  c.append(el('h2', null, 'Сұрақтар мен жауаптар'), el('p', 'warn', 'Бұл бетте жауаптар көрініп тұр. Экранды оқушыларға көрсетпей тұрып қара.'));
  G.teams.forEach(t => { if (C.teams > 1) c.appendChild(el('h3', null, t.name)); const o = el('ol', 'mgl'); t.qs.forEach((it, s) => { const li = el('li'); const draw1 = x => { li.innerHTML = ''; const b = el('div'); b.append(X.q(x)); const a = el('p', 'ans'); a.append('Жауабы: ', X.o(x, x.a)); b.appendChild(a); li.append(el('span', 'lv' + x.l, x.l), b, btn('mgi', 'Ауыстыру', () => { const y = draw(x.l); if (y) { t.qs[s] = y; draw1(y); } })); }; draw1(it); o.appendChild(li); }); c.appendChild(o); });
  const g = el('div', 'mga stick'); g.append(btn('mgp', 'Осы сұрақтармен бастау', () => { G.live = true; if (!document.fullscreenElement) full(); turn(); }), btn('mgo', 'Артқа', setup)); c.appendChild(g);
}

/* ---- ойын барысы ---- */
const T = () => G.teams[G.turn];
const safe = t => { const k = LV[C.len].safe.filter(x => x <= t.step).pop(); return k ? LV[C.len].sum[k - 1] : 0; };
function stop() { clearInterval(tick); tick = null; }
function turn() {
  stop(); const t = T(); G.st = 'read'; G.it = t.qs[t.step]; G.sel = -1; G.off = new Set(); G.left = C.sec; paint();
  const u = load(USED, []).filter(x => x !== G.it.id); u.push(G.it.id); store(USED, u.slice(-1500));
}
function paint() {
  const t = T(), lv = LV[C.len], it = G.it; R.innerHTML = '';
  let mid = el('b', null, 'Миллионға жол');
  if (C.teams > 1) { mid = el('div', 'mgteams'); G.teams.forEach((x, i) => { const d = el('div', (i === G.turn ? 'cur' : '') + (x.done ? ' out' : '')); d.append(el('b', null, x.name), el('span', null, money(x.done ? x.won : x.step ? lv.sum[x.step - 1] : 0))); mid.appendChild(d); }); }
  const m = el('main', 'mgb'), L = el('section', 'mgq'), hd = el('div', 'mgqh'); R.append(bar(mid), m); m.appendChild(L);
  hd.append(el('b', null, `${t.step + 1}-сұрақ · ${money(lv.sum[t.step])}`), el('span', null, X.name(it))); const ck = el('span', 'mgck'); ck.id = 'mgck'; hd.appendChild(ck); L.appendChild(hd);
  const card = el('div', 'mgcard'), body = el('div', 'mgtext'); body.appendChild(X.q(it)); card.appendChild(body); L.appendChild(card);
  const os = el('div', 'mgos'); it.o.forEach((_, i) => { const b = btn('mgopt', null, () => pick(i)); b.append(el('b', null, 'ABCD'[i])); b.appendChild(X.o(it, i)); os.appendChild(b); }); L.appendChild(os);
  const ex = el('div', 'mgex'); ex.id = 'mgex'; ex.setAttribute('role', 'status'); L.appendChild(ex);
  const ft = el('div', 'mgf'); ft.id = 'mgf'; L.appendChild(ft);
  const ld = el('aside', 'mgld'); ld.setAttribute('aria-label', 'Сома баспалдағы'); lv.sum.map((s, i) => { const d = el('div', (i < t.step ? 'past' : i === t.step ? 'cur' : '') + (lv.safe.includes(i + 1) ? ' safe' : '') + (i === lv.sum.length - 1 ? ' mln' : '')); d.append(el('span', null, i + 1), el('b', null, money(s))); return d; }).reverse().forEach(d => ld.appendChild(d)); m.appendChild(ld);
  state(); fit();
}
function state() {
  const t = T(), it = G.it, f = R.querySelector('#mgf'), st = G.st; f.innerHTML = '';
  const os = R.querySelector('.mgos'); os.classList.toggle('hid', st === 'read');
  os.querySelectorAll('.mgopt').forEach((b, i) => { const off = G.off.has(i); b.className = 'mgopt' + (off ? ' off' : '') + (G.sel === i ? ' sel' : '') + (st === 'end' && i === it.a ? ' ok' : '') + (st === 'end' && G.sel === i && i !== it.a ? ' no' : '') + (st === 'susp' && G.sel === i ? ' susp' : ''); b.disabled = off || st !== 'ask'; b.setAttribute('aria-pressed', G.sel === i); });
  if (st === 'read') { f.append(btn('mgp', 'Нұсқаларды ашу', reveal)); }
  if (st === 'ask') {
    const h = el('div', 'mghs'); Object.entries(HINT).forEach(([k, [n, d]]) => { const b = btn('mgh1', n, () => hint(k)); b.title = d; b.disabled = !!t.hints[k] || (k === 'tip' && (G.off.size > 1 || !tipOf().length)) || (k === 'half' && G.off.size > 1); if (t.hints[k]) b.classList.add('used'); h.appendChild(b); });
    const a = el('div', 'mga'), fin = btn('mgp', 'Соңғы жауап', final); fin.disabled = G.sel < 0; a.append(fin, btn('mgo', t.step ? `${money(LV[C.len].sum[t.step - 1])} алып тоқтау` : 'Ойынды тоқтату', walk)); f.append(h, a);
  }
  if (st === 'end') {
    const good = G.sel === it.a, last = t.step === C.len - 1;
    f.append(btn('mgp', G.over() ? 'Қорытынды' : good && !last && C.teams === 1 ? 'Келесі сұрақ' : 'Жалғастыру', next));
  }
  clock();
}
const tipOf = () => G.it.o.map((_, i) => i).filter(i => i !== G.it.a && !G.off.has(i) && G.it.n && G.it.n[i]);
function clock() { const c = R && R.querySelector('#mgck'); if (!c) return; c.hidden = !C.sec || G.st === 'read'; c.textContent = Math.max(0, G.left); c.classList.toggle('low', G.left <= 10); }
function reveal() { if (G.st !== 'read') return; G.st = 'ask'; state(); fit(); run(); }
function run() { stop(); if (!C.sec) return; tick = setInterval(() => { G.left--; clock(); if (G.left <= 5 && G.left > 0) S.beep(); if (G.left <= 0) { stop(); if (G.sel >= 0) final(); else timeout(); } }, 1000); }
function pick(i) { if (G.st !== 'ask' || G.off.has(i)) return; G.sel = G.sel === i ? -1 : i; S.pick(); state(); }
function final() { if (G.st !== 'ask' || G.sel < 0) return; stop(); G.st = 'susp'; S.final(); state(); wait = setTimeout(show, 1900); }
function timeout() { G.sel = -1; G.late = true; show(); }
function show() {
  const t = T(), it = G.it, ok = G.sel === it.a, lv = LV[C.len]; G.st = 'end'; G.log.push({it, ok, sel: G.sel, team: t.name});
  if (ok) { t.step++; if (t.step === C.len) { t.done = true; t.won = lv.sum[C.len - 1]; } lv.safe.includes(t.step) || t.done ? S.safe() : S.ok(); } else { S.no(); t.won = safe(t); t.done = true; }
  G.over = () => G.teams.every(x => x.done);
  const e = R.querySelector('#mgex'); e.innerHTML = ''; e.className = 'mgex ' + (ok ? 'ok' : 'no');
  e.appendChild(el('b', null, ok ? (t.done ? `${t.name === 'Топ' ? '' : t.name + ': '}Миллион! ` : lv.safe.includes(t.step) ? `Дұрыс! ${money(lv.sum[t.step - 1])} енді жанбайды. ` : `Дұрыс! Сомада ${money(lv.sum[t.step - 1])}. `) : `${G.late ? 'Уақыт бітті' : 'Қате'}. Дұрыс жауап: ${'ABCD'[it.a]}. Қолда қалғаны: ${money(t.won)}. `)); G.late = false;
  const n = !ok && G.sel >= 0 && it.n && it.n[G.sel]; if (n) { const p = el('p'); p.append(`${'ABCD'[G.sel]}: `, X.t(it, n)); e.appendChild(p); } if (it.e) { const p = el('p'); p.appendChild(X.t(it, it.e)); e.appendChild(p); }
  const ld = R.querySelectorAll('.mgld>div'); if (ok) { const k = C.len - t.step; ld[k].className = ld[k].className.replace('cur', 'past pop'); }
  state(); fit();
}
function walk() { const t = T(), s = t.step ? LV[C.len].sum[t.step - 1] : 0; if (!confirm(s ? `${money(s)} алып, ойынды тоқтатамыз ба?` : 'Ойынды тоқтатамыз ба?')) return; stop(); t.done = true; t.won = s; G.over = () => G.teams.every(x => x.done); next(); }
function next() {
  if (G.over && G.over()) return finish(); const n = G.teams.length; let k = G.turn; do { k = (k + 1) % n; } while (G.teams[k].done); G.turn = k; G.over = null; turn();
}
function hint(k) {
  const t = T(), it = G.it, e = R.querySelector('#mgex'); if (G.st !== 'ask' || t.hints[k]) return; t.hints[k] = 1; S.pick();
  if (k === 'half') { const w = shuf([0, 1, 2, 3].filter(i => i !== it.a && !G.off.has(i))); while (w.length > 1) G.off.add(w.pop()); if (G.off.has(G.sel)) G.sel = -1; }
  if (k === 'tip') { const i = shuf(tipOf())[0]; G.off.add(i); if (G.sel === i) G.sel = -1; e.className = 'mgex tip'; e.innerHTML = ''; e.append(el('b', null, `${'ABCD'[i]} емес: `), X.t(it, it.n[i])); }
  if (k === 'swap') { const y = draw(it.l); if (!y) { delete t.hints[k]; return; } t.qs[t.step] = y; turn(); return; }
  if (k === 'vote') { stop(); return vote(e); }
  state(); fit();
}
function vote(e) {          // қол көтеріп дауыс беру: куратор сандарды енгізеді, уақыт тоқтап тұрады
  const v = [0, 0, 0, 0]; e.className = 'mgex vote'; e.innerHTML = ''; e.appendChild(el('b', null, 'Әр нұсқаға қанша қол көтерілді?')); const d = el('div', 'mgv'), bars = [];
  const upd = () => { const s = v.reduce((a, b) => a + b, 0); bars.forEach(([i, h, n, p]) => { n.textContent = v[i]; p.textContent = s ? Math.round(v[i] / s * 100) + '%' : '0%'; h.style.width = (s ? v[i] / s * 100 : 0) + '%'; }); };
  [0, 1, 2, 3].filter(i => !G.off.has(i)).forEach(i => { const c = el('div'), w = el('div', 'mgvb'), h = el('i'), n = el('b', null, 0), p = el('small', null, '0%'), r = el('div', 'mgvr'); w.appendChild(h); const mi = btn('', '−', () => { v[i] = Math.max(0, v[i] - 1); upd(); }), pl = btn('', '+', () => { v[i]++; upd(); }); mi.setAttribute('aria-label', 'ABCD'[i] + ' азайту'); pl.setAttribute('aria-label', 'ABCD'[i] + ' қосу'); r.append(mi, n, pl); r.prepend(el('span', null, 'ABCD'[i])); r.appendChild(p); c.append(r, w); d.appendChild(c); bars.push([i, h, n, p]); });
  e.append(d); if (C.sec) d.appendChild(btn('mgo', 'Санап болдық', x => { x.target.remove(); run(); })); state(); fit();
}
function finish() {
  stop(); G.live = false; R.innerHTML = ''; const m = el('main', 'mgs'), c = el('div', 'mgc wide'), W = G.teams.slice().sort((a, b) => b.won - a.won || b.step - a.step), one = W.length === 1, tie = !one && W[0].won === W[1].won; R.append(bar(), m); m.appendChild(c);
  c.append(el('h2', 'win', one ? (W[0].won === 1000000 ? 'Миллион сендердікі!' : `Топтың ұтысы: ${money(W[0].won)}`) : tie ? 'Тең ойын!' : `Жеңімпаз: ${W[0].name}`));
  if (!one) { const o = el('ol', 'mgw'); W.forEach(t => { const li = el('li'); li.append(el('b', null, t.name), el('span', null, `${t.step} дұрыс жауап`), el('strong', null, money(t.won))); o.appendChild(li); }); c.appendChild(o); } else c.appendChild(el('p', 'sub', `${W[0].step} / ${C.len} дұрыс жауап`));
  const g = el('div', 'mga'); g.append(btn('mgp', 'Жаңа сұрақтармен қайта ойнау', setup), btn('mgo', 'Жабу', close)); c.appendChild(g);
  const bad = G.log.filter(x => !x.ok); if (bad.length) { c.appendChild(el('h3', null, 'Бірге талдайтын сұрақтар')); const o = el('ol', 'mgl'); bad.forEach(({it, sel, team}) => { const li = el('li'), b = el('div'); if (!one) b.appendChild(el('small', null, team)); b.appendChild(X.q(it)); const a = el('p', 'ans'); a.append('Дұрыс жауап: ', X.o(it, it.a)); b.appendChild(a); if (sel >= 0) { const w = el('p', 'was'); w.append('Берілген жауап: ', X.o(it, sel)); if (it.n && it.n[sel]) w.append(' — ', X.t(it, it.n[sel])); b.appendChild(w); } if (it.e) { const p = el('p'); p.appendChild(X.t(it, it.e)); b.appendChild(p); } li.append(el('span', 'lv' + it.l, it.l), b); o.appendChild(li); }); c.appendChild(o); }
  if (W[0].won >= 100000) S.safe();
}
/* сұрақ ұзын болса, мәтін экранға сыйғанша кішірейеді */
function fit() { const q = R && R.querySelector('.mgq'); if (!q) return; for (let z = 100; z >= 46; z -= 6) { q.style.setProperty('--z', z / 100); if (q.scrollHeight <= q.clientHeight + 1 && [...q.querySelectorAll('.mgcard,.mgopt')].every(x => x.scrollWidth <= x.clientWidth + 2)) return; } }
function key(e) {
  if (!R || e.ctrlKey || e.metaKey || e.altKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
  if (e.code === 'KeyF') { full(); return; } if (!playing() || !R.querySelector('.mgq')) return;
  const i = {KeyA: 0, KeyB: 1, KeyC: 2, KeyD: 3, Digit1: 0, Digit2: 1, Digit3: 2, Digit4: 3}[e.code];
  if (i != null) { pick(i); return; }
  if (e.code === 'Space' || e.code === 'Enter') { e.preventDefault(); if (G.st === 'read') reveal(); else if (G.st === 'ask' && e.code === 'Enter') final(); else if (G.st === 'end') next(); }
}
return {open};
})();
