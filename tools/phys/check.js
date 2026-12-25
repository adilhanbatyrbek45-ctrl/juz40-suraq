// Тексеру: node tools/phys/check.js   (барлық дайын апталар)  немесе  node tools/phys/check.js 3
const fs = require('fs'), path = require('path');
global.window = global;
const root = path.join(__dirname, '..', '..'), dir = path.join(root, 'data', 'phys');
const katex = require(path.join(root, 'assets', 'lib', 'katex', 'katex.min.js'));
require(path.join(dir, 'pweeks.js'));
const only = process.argv[2] ? +process.argv[2] : null;
let bad = 0; const all = [];
const norm = s => s.toLowerCase().replace(/[«»"“”().,:;!?–—-]/g, ' ').split(/\s+/).filter(w => w.length > 2);
const tex = (s, id, errs) => {
  if ((s.match(/\$/g) || []).length % 2) errs.push(id + ': $ тақ');
  (s.match(/\$[^$]*\$/g) || []).forEach(t => {
    try { katex.renderToString(t.slice(1, -1), {throwOnError: true, strict: false}); }
    catch (e) { errs.push(`${id}: KaTeX ${e.message.slice(0, 80)}`); }
  });
  const plain = s.replace(/\$[^$]*\$/g, ' ');
  if (/\\[a-z]|undefined|NaN|<[a-zA-Z(]|[~|]/.test(plain)) errs.push(`${id}: қалдық таңба — ${plain.slice(0, 60)}`);
  if (/[а-яәіңғүұқөһ][a-z]|[a-z][а-яәіңғүұқөһ]/i.test(plain)) errs.push(`${id}: латын/кирилл аралас — ${plain.match(/\S*([а-яәіңғүұқөһ][a-z]|[a-z][а-яәіңғүұқөһ])\S*/i)[0]}`);
};
const vis = s => s.replace(/\$([^$]*)\$/g, (_, t) => t.replace(/\\[a-zA-Z]+|[{}^_\\]/g, '')).length;
for (const w of PWEEKS) {
  const f = path.join(dir, `p${String(w.n).padStart(2, '0')}.js`), has = fs.existsSync(f);
  if (has === !!w.soon) { console.log(`✗ ${w.n}-апта: файл ${has ? 'бар' : 'жоқ'}, бірақ soon=${!!w.soon}`); bad++; }
  if (!has) continue;
  require(f);
  const b = QBANK['p' + w.n];
  if (!b) { console.log(`✗ ${w.n}: QBANK["p${w.n}"] жоқ`); bad++; continue; }
  b.items.forEach(x => all.push({id: x.id, w: w.n, g: x.g, q: x.q, c: x.o[x.a], f: x.q + '|' + [...x.o].sort().join('|'), k: new Set(norm(x.q + ' ' + x.o[x.a]))}));
  if (only && w.n !== only) continue;
  const it = b.items, cnt = {A: 0, B: 0, C: 0}, pos = [0, 0, 0, 0], errs = []; let longest = 0;
  it.forEach(x => {
    cnt[x.l]++; pos[x.a]++;
    if (!x.id || !x.t || !x.q || !x.s || !Array.isArray(x.o) || x.o.length !== 4) errs.push(x.id + ': құрылым');
    if (w.topics.indexOf(x.t) < 0) errs.push(x.id + ': тақырып тізімде жоқ — ' + x.t);
    if (!Array.isArray(x.n) || x.n.length !== 4 || x.n[x.a] !== '' || x.n.some((v, i) => i !== x.a && !v)) errs.push(x.id + ': n (көмекші)');
    if (new Set(x.o).size !== 4) errs.push(x.id + ': нұсқалар қайталанады');
    [x.q, x.e || '', ...x.o, ...x.n].forEach(s => tex(s, x.id, errs));
    const cl = vis(x.o[x.a]), ml = Math.max(...x.o.filter((_, i) => i !== x.a).map(vis));
    if (cl > ml + 1) longest++;
    if (cl > ml + 5 && !/[$\d]/.test(x.o[x.a])) errs.push(x.id + ': дұрыс жауап ең ұзын — ' + x.o[x.a]);
  });
  const gc = {}; it.forEach(x => { if (x.g) gc[x.g] = (gc[x.g] || 0) + 1; });
  const mx = Math.max(0, ...Object.values(gc)), two = Object.values(gc).filter(v => v === 2).length;
  if (mx > 2) errs.push(`бір типтегі есеп ${mx} рет (ең көбі 2)`);
  ['A', 'B', 'C'].forEach(l => { if (cnt[l] !== w.cnt[l]) errs.push(`${l}: ${cnt[l]} != ${w.cnt[l]}`); });
  console.log(`${errs.length ? '✗' : '✓'} ${w.n}-апта: ${it.length} сұрақ, A/B/C ${cnt.A}/${cnt.B}/${cnt.C}, жауап орны ${pos.join('/')}, екі рет кездесетін тип: ${two}, дұрысы ұзынырақ: ${longest} (${Math.round(100 * longest / it.length)}%)`);
  errs.slice(0, 20).forEach(e => console.log('   ' + e)); bad += errs.length;
}
// қайталану: бір үлгінің (g) сан нұсқалары есепке алынбайды, бірақ дәл сол сұрақ болмауы керек
const jac = (a, b) => { let i = 0; for (const x of a) if (b.has(x)) i++; return i / (a.size + b.size - i || 1); };
let dup = 0; const pair = new Set();
for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) {
  const a = all[i], c = all[j];
  if (only && a.w !== only && c.w !== only) continue;
  const same = a.f === c.f || (a.q === c.q && a.c === c.c);
  if (!same && a.w === c.w && a.g && a.g === c.g) continue;
  if (!same && a.g && c.g) { const pk = [a.w + ':' + a.g, c.w + ':' + c.g].sort().join(); if (pair.has(pk) || a.w === c.w) continue; if (jac(a.k, c.k) >= 0.75) pair.add(pk); else continue; dup++; console.log(`! ұқсас үлгі: ${a.id} ~ ${c.id} — ${a.q.slice(0, 80)} | ${c.q.slice(0, 80)}`); continue; }
  if (same) bad++;
  if (same || a.q === c.q && a.q.length > 60 || jac(a.k, c.k) >= 0.75) { dup++; if (dup <= 80) console.log(`! ұқсас: ${a.id} ~ ${c.id} — ${a.q.slice(0, 70)} | ${c.q.slice(0, 70)}`); }
}
if (dup) console.log(`ескерту, ұқсас жұптар: ${dup}`);
process.exit(bad ? 1 : 0);
