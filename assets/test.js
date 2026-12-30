/* JUZ40 онлайн тест — оқушы беті */
(async () => {
const {el} = Quiz, $ = s => document.querySelector(s), M = $('#m');
const fail = (h, p, retry) => { M.innerHTML = ''; const c = el('div', 'card'); c.append(el('h1', null, h), el('p', 'mut', p)); if (retry) { const b = el('button', 'main full', 'Қайта жүктеу'); b.onclick = () => location.reload(); c.appendChild(b); } M.appendChild(c); };
window.addEventListener('hashchange', () => location.reload());
if (!window.crypto || !crypto.subtle) return fail('Браузер ескі', 'Сілтемені Chrome немесе Safari браузерінде аш.');
let T, items;
try { T = await Quiz.decodeTest(location.hash.slice(1).split('&')[0]); }
catch (e) { return fail('Сілтеме толық емес', 'Сілтеме бөлініп қалған сияқты. Кураторыңнан сілтемені қайта сұра да, толық көшіріп аш.'); }
document.documentElement.style.setProperty('--c', T.color);
$('#hT').textContent = T.title || T.subject; document.title = (T.title || T.subject) + ' · JUZ40';
const script = src => new Promise((r, j) => { const s = document.createElement('script'); s.src = src; s.onload = r; s.onerror = j; document.head.appendChild(s); });
try {
  if (T.tex) { const l = el('link'); l.rel = 'stylesheet'; l.href = 'assets/lib/katex/katex.min.css'; document.head.appendChild(l); }
  [items] = await Promise.all([Quiz.loadTest(T), T.tex ? script('assets/lib/katex/katex.min.js') : 0]);
} catch (e) {
  console.error(e);
  return e.message === 'gone' || e.name === 'OperationError' ? fail('Тест ескірген', 'Бұл тесттің сұрақтары жаңартылған. Кураторыңнан жаңа сілтеме сұра.') : fail('Тест жүктелмеді', 'Интернетті тексеріп, қайта көр.', true);
}
/* информатика: нәтижедегі тақырып атауы data/itopics.js картасынан */
if (window.ITMAP) items.forEach(it => { const m = /^W(\d\d)-([ABC])-(\d+)$/.exec(it.id || ''); if (!m) return; const W = ITMAP[+m[1]] || {}, n = Object.keys(W).find(k => W[k].split(' ').includes(m[2] + m[3])); if (n) it.t = ITOPICS.find(x => x.n === +n).title; });
const N = items.length, LS = 'juz40t-' + T.tid;
let st = null; try { st = JSON.parse(localStorage.getItem(LS)); } catch (e) {}
if (!st || !Array.isArray(st.ans)) st = {name: '', attempt: 0, ans: []};
const save = () => { try { localStorage.setItem(LS, JSON.stringify(st)); } catch (e) {} };
const now = () => Math.floor(Date.now() / 1000);
/* бірнеше пән қатар-қатар тұрса, араластыру әр пәннің ішінде ғана болады */
const runs = T.q.reduce((a, q, i) => { if (i && T.q[i - 1].L === q.L) a[a.length - 1].push(i); else a.push([i]); return a; }, []);
const order = () => T.multi && runs.length === T.subs.length ? runs.flatMap(r => shuf(r.length).map(i => r[i])) : shuf(N);
const shuf = n => { const a = Array.from({length: n}, (_, i) => i); if (T.shuffle) for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
let tick = null;

function intro() {
  $('#clock').hidden = true; M.innerHTML = '';
  M.append(el('h1', null, T.title || T.subject), el('p', 'mut', T.subject + (T.curator ? ' · Куратор: ' + T.curator : '')));
  const f = el('div', 'facts'); [[N, 'сұрақ'], [T.min || '∞', T.min ? 'минут' : 'уақыт шектеусіз']].forEach(([a, b]) => { const d = el('div'); d.append(el('b', null, a), document.createTextNode(b)); f.appendChild(d); }); M.appendChild(f);
  const c = el('form', 'card'), lb = el('label', null, 'Аты-жөнің'), i = el('input'); i.type = 'text'; i.id = lb.htmlFor = 'nm'; i.maxLength = 40; i.autocomplete = 'name'; i.placeholder = 'Мысалы: Айым Серікқызы'; i.value = st.name || '';
  let pick = null;
  if (T.names.length) {
    pick = el('select'); pick.id = 'pk'; lb.htmlFor = 'pk'; lb.textContent = 'Тізімнен өзіңді тап';
    const o = (v, t) => { const x = el('option', null, t); x.value = v; pick.appendChild(x); }; o('', 'Аты-жөніңді таңда'); T.names.forEach(n => o(n, n)); o('*', 'Тізімде жоқпын');
    pick.value = T.names.includes(st.name) ? st.name : st.name ? '*' : ''; i.setAttribute('aria-label', 'Аты-жөнің'); i.style.marginTop = '10px';
    pick.onchange = () => { i.hidden = pick.value !== '*'; er.textContent = ''; if (!i.hidden) i.focus(); };
  }
  const er = el('p', 'err'); er.setAttribute('role', 'alert'); const b = el('button', 'main full', 'Тестті бастау'); b.type = 'submit';
  c.append(lb); if (pick) { c.append(pick); i.hidden = pick.value !== '*'; } c.append(i, er, b); M.appendChild(c);
  M.appendChild(el('p', 'mut', T.min ? 'Уақыт «Тестті бастау» басылған сәттен есептеледі және бетті жапсаң да тоқтамайды.' : 'Бетті жауып қойсаң, жауаптарың осы телефонда сақталады.')).style.marginTop = '14px';
  c.onsubmit = e => { e.preventDefault(); if (pick && !pick.value) { er.textContent = 'Алдымен тізімнен аты-жөніңді таңда.'; pick.focus(); return; }
    const n = pick && pick.value !== '*' ? pick.value : i.value.trim().replace(/\s+/g, ' '); if (n.length < 2) { er.textContent = 'Аты-жөніңді жаз — кураторың нәтижені танысын.'; i.focus(); return; }
    st = {name: n, attempt: (st.attempt || 0) + 1, ans: Array(N).fill(-1), ord: order(), op: items.map(() => shuf(4)), start: now(), cur: 0}; save(); run(); };
}
const left = () => T.min * 60 - (now() - st.start);
function run() {
  clearInterval(tick);
  if (T.min) {
    const ck = $('#clock'); ck.hidden = false;
    const upd = () => { const s = left(); if (s <= 0) { clearInterval(tick); finish(T.min * 60); return false; } ck.textContent = Quiz.mmss(s); ck.classList.toggle('low', s < 60); return true; };
    if (!upd()) return; tick = setInterval(upd, 500);
  }
  show();
}
function show() {
  const k = st.cur, qi = st.ord[k], it = items[qi], op = st.op[qi]; M.innerHTML = '';
  const top = el('div', 'top'); top.append(el('b', null, `${k + 1} / ${N}`)); const all = el('button', null, `Барлық сұрақ · ${st.ans.filter(x => x >= 0).length} жауап`); all.onclick = map; top.appendChild(all);
  const pb = el('div', 'pb'), bi = el('i'); bi.style.width = (k + 1) / N * 100 + '%'; pb.appendChild(bi);
  const card = el('div', 'card'); card.appendChild(Quiz.question(it, T));
  const os = el('div', 'opts'); os.setAttribute('role', 'radiogroup'); os.setAttribute('aria-label', 'Жауап нұсқалары');
  op.forEach((o, i) => { const b = el('button', 'opt'); b.type = 'button'; b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', st.ans[qi] === o); b.append(el('b', null, 'ABCD'[i]), Quiz.option(it, o, T));
    b.onclick = () => { st.ans[qi] = o; save(); os.querySelectorAll('.opt').forEach(x => x.setAttribute('aria-checked', x === b)); all.textContent = `Барлық сұрақ · ${st.ans.filter(x => x >= 0).length} жауап`; }; os.appendChild(b); });
  const nav = el('div', 'nav'), p = el('button', null, '← Артқа'), n = el('button', 'main', k < N - 1 ? 'Келесі →' : 'Тестті аяқтау');
  p.disabled = !k; p.onclick = () => go(k - 1); n.onclick = () => k < N - 1 ? go(k + 1) : ask(); nav.append(p, n);
  M.append(top, pb, card, os, nav); window.scrollTo(0, 0);
}
const go = k => { st.cur = k; save(); show(); };
function dlg() { const d = el('dialog'); document.body.appendChild(d); d.onclose = () => d.remove(); d.onclick = e => { if (e.target === d) d.close(); }; return d; }
function map() {
  const d = dlg(), g = el('div', 'nums'); d.appendChild(el('b', null, 'Сұрақтар'));
  st.ord.forEach((q, i) => { const b = el('button', (st.ans[q] >= 0 ? 'on' : '') + (i === st.cur ? ' cur' : ''), i + 1); b.setAttribute('aria-label', `${i + 1}-сұрақ, ${st.ans[q] >= 0 ? 'жауап берілген' : 'жауап жоқ'}`); b.onclick = () => { d.close(); go(i); }; g.appendChild(b); });
  const f = el('button', 'main full', 'Тестті аяқтау'); f.onclick = () => { d.close(); ask(); }; const c = el('button', 'full', 'Жабу'); c.onclick = () => d.close(); d.append(g, f, c); d.showModal();
}
function ask() {
  const e = st.ord.map((q, i) => st.ans[q] < 0 ? i : -1).filter(i => i >= 0), d = dlg();
  d.append(el('h1', null, 'Тестті аяқтайсың ба?'), el('p', 'mut', e.length ? `${e.length} сұраққа жауап берілмеген. Олар қате болып есептеледі.` : 'Барлық сұраққа жауап берілді. Аяқтаған соң өзгерте алмайсың.'));
  if (e.length) { const g = el('button', 'full', 'Жауапсыз сұраққа өту'); g.onclick = () => { d.close(); go(e[0]); }; d.appendChild(g); }
  const y = el('button', 'main full', 'Иә, аяқтау'), n = el('button', 'full', 'Жоқ, қайта оралу'); y.onclick = () => { d.close(); finish(); }; n.onclick = () => d.close(); d.append(y, n); d.showModal();
}
function finish(sec) { clearInterval(tick); document.querySelectorAll('dialog').forEach(d => d.close()); st.end = now(); st.sec = Math.min(sec || Infinity, st.end - st.start); st.sent = false; save(); result(); }
async function result() {
  $('#clock').hidden = true; M.innerHTML = '';
  const ok = items.map((it, i) => st.ans[i] === it.a), sc = ok.filter(Boolean).length, pc = Math.round(sc / N * 100);
  const code = await Quiz.encodeResult(T, {ok, sec: st.sec, attempt: st.attempt, ts: st.end, name: st.name});
  const tp = new Map(); items.forEach((it, i) => { const x = tp.get(it.t) || [0, 0]; x[0] += ok[i] ? 1 : 0; x[1]++; tp.set(it.t, x); });
  const bySub = T.multi ? T.subs.map(L => { const ix = items.map((x, i) => i).filter(i => T.q[i].L === L); return [Quiz.S[L][0], ix.filter(i => ok[i]).length, ix.length]; }) : [];
  const weak = [...tp].filter(([, x]) => x[0] < x[1]).sort((a, b) => (b[1][1] - b[1][0]) - (a[1][1] - a[1][0]) || a[1][0] / a[1][1] - b[1][0] / b[1][1]);
  const time = st.sec < 60 ? `${st.sec} сек` : `${Math.round(st.sec / 60)} мин`;
  const msg = `📝 JUZ40 тест: ${T.title || T.subject}\n👤 ${st.name}\n✅ Нәтиже: ${sc} / ${N} (${pc}%)\n⏱ ${time}, ${st.attempt}-талпыныс` + (bySub.length ? `\n📚 ${bySub.map(x => `${x[0]}: ${x[1]}/${x[2]}`).join('; ')}` : '') + (weak.length ? `\n📌 Қайталау керек: ${weak.slice(0, 3).map(x => x[0]).join('; ')}` : '') + `\n\n${code}`;
  const c = el('div', 'card score'), big = el('div', 'big', sc); big.appendChild(el('small', null, ' / ' + N)); const me = el('div', 'meter'), mi = el('i'); mi.style.width = pc + '%'; me.appendChild(mi);
  c.append(el('p', null, st.name), big, el('p', 'mut', `${pc}% дұрыс · ${time} · ${st.attempt}-талпыныс`), me); c.firstChild.style.margin = '0 0 12px';
  const w = el('a', 'btn wa full', 'Нәтижені кураторға жіберу'); w.href = Quiz.wa(T.phone, msg); w.target = '_blank'; w.rel = 'noopener';
  const cp = el('button', 'full', 'Нәтижені көшіру'); cp.onclick = async () => { try { await navigator.clipboard.writeText(msg); } catch (e) { const t = el('textarea'); t.value = msg; document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); } cp.textContent = 'Көшірілді ✓'; };
  const hint = el('p', 'mut', 'WhatsApp ашылады, дайын хабарламаны жіберу ғана қалады. Соңындағы кодты өшірме.');
  if (T.sheet) {
    const s = el('p', 'send'); s.setAttribute('role', 'status'); c.appendChild(s);
    const good = () => { s.className = 'send ok'; s.textContent = 'Нәтиже кураторға жіберілді ✓'; w.classList.remove('wa'); w.textContent = 'WhatsApp арқылы да жіберу'; hint.hidden = true; };
    const push = async () => {
      s.className = 'send'; s.textContent = 'Нәтиже кураторға жіберілуде… Бетті жаппа.';
      const data = {c: code, tid: T.tid, t: T.title || T.subject, n: st.name, s: sc, k: N, sec: st.sec, ts: st.end, w: weak.slice(0, 5).map(x => x[0]).join('; ')}, id = st.end;
      for (let a = 0; a < 4; a++) {
        try { const r = await Quiz.callSheet(T.sheet, data); if (r && r.ok) { if (st.end === id) { st.sent = true; save(); } good(); return; } } catch (e) { console.warn(e); }
        await new Promise(r => setTimeout(r, 1500 * (a + 1) + Math.random() * 1500)); if (!s.isConnected) return;
      }
      s.className = 'send no'; s.textContent = 'Автоматты түрде жіберілмеді. Төмендегі батырмамен WhatsApp арқылы жібер.';
      const re = el('button', 'full', 'Қайта жіберіп көру'); re.onclick = () => { re.remove(); push(); }; s.after(re);
    };
    st.sent ? good() : push();
  }
  M.append(c, w, hint, cp); M.children[2].style.margin = '8px 0 0';
  if (bySub.length) { M.appendChild(el('h2', null, 'Пәндер бойынша')); const sc2 = el('div', 'card'); bySub.forEach(x => { const r = el('div', 'tp'); r.append(el('span', null, x[0]), el('b', null, `${x[1]} / ${x[2]}`)); sc2.appendChild(r); }); M.appendChild(sc2); }
  M.appendChild(el('h2', null, 'Тақырыптар бойынша')); const tc = el('div', 'card'); [...tp].sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]).forEach(([t, x]) => { const r = el('div', 'tp'); r.append(el('span', null, t), el('b', null, `${x[0]} / ${x[1]}`)); tc.appendChild(r); }); M.appendChild(tc);
  if (T.answers) {
    M.appendChild(el('h2', null, 'Жауаптарды талдау'));
    const fl = el('div', 'fl'), box = el('div'); let only = sc < N; const mk = (t, v) => { const b = el('button', null, t); b.onclick = () => { only = v; draw(); }; b.v = v; return b; };
    fl.append(mk(`Қателер · ${N - sc}`, true), mk(`Барлығы · ${N}`, false)); M.append(fl, box);
    const draw = () => { [...fl.children].forEach(b => b.setAttribute('aria-pressed', b.v === only)); box.innerHTML = '';
      st.ord.forEach((q, k) => { if (only && ok[q]) return; const it = items[q], a = st.ans[q], r = el('div', 'card rv');
        r.append(el('div', 'st ' + (ok[q] ? 'ok' : 'no'), `${k + 1}-сұрақ · ${ok[q] ? 'дұрыс' : a < 0 ? 'жауап берілмеген' : 'қате'}`), Quiz.question(it, T));
        st.op[q].forEach((o, i) => { const right = o === it.a, mine = o === a, d = el('div', 'ro' + (right ? ' ok' : mine ? ' no' : '')), b = el('div'); b.style.minWidth = 0; b.appendChild(Quiz.option(it, o, T)); if (mine && !right && it.n && it.n[o]) b.appendChild(Quiz.text(el('small'), it.n[o], it.tx)); d.append(el('b', null, 'ABCD'[i]), b); if (right || mine) d.appendChild(el('em', null, right ? 'дұрыс' : 'сенің жауабың')); r.appendChild(d); });
        if (it.e) r.appendChild(Quiz.text(el('div', 'ex'), it.e, it.tx)); box.appendChild(r); });
      if (!box.children.length) box.appendChild(el('p', 'mut', 'Бірде-бір қате жоқ. Керемет!')); };
    draw();
  }
  const re = el('button', 'full', 'Тестті қайта тапсыру'); re.style.marginTop = '24px'; re.onclick = () => { st.start = st.end = 0; save(); intro(); window.scrollTo(0, 0); }; M.appendChild(re); window.scrollTo(0, 0);
}
st.end ? result() : st.start ? run() : intro();
})();
