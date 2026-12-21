// Тексеру: node tools/adeb/check.js   (барлық дайын апталар)  немесе  node tools/adeb/check.js 3
const fs = require('fs'), path = require('path');
global.window = global;
const dir = path.join(__dirname, '..', '..', 'data', 'adeb');
require(path.join(dir, 'aweeks.js'));
const only = process.argv[2] ? +process.argv[2] : null;
let bad = 0; const all = [];
const norm = s => s.toLowerCase().replace(/[«»"“”().,:;!?–—-]/g, ' ').split(/\s+/).filter(w => w.length > 2);
for (const w of AWEEKS) {
  const f = path.join(dir, `a${String(w.n).padStart(2, '0')}.js`);
  const has = fs.existsSync(f);
  if (has === !!w.soon) { console.log(`✗ ${w.n}-апта: файл ${has ? 'бар' : 'жоқ'}, бірақ soon=${!!w.soon}`); bad++; }
  if (!has) continue;
  require(f);
  const b = QBANK['a' + w.n];
  if (!b) { console.log(`✗ ${w.n}: QBANK["a${w.n}"] жоқ`); bad++; continue; }
  b.items.forEach(x => all.push({id: x.id, w: w.n, q: x.q, k: new Set(norm(x.q + ' ' + x.o[x.a]))}));
  if (only && w.n !== only) continue;
  const it = b.items, cnt = {A: 0, B: 0, C: 0}, pos = [0, 0, 0, 0], errs = []; let longest = 0;
  it.forEach(x => {
    cnt[x.l]++; pos[x.a]++;
    if (!x.id || !x.t || !x.q || !Array.isArray(x.o) || x.o.length !== 4) errs.push(x.id + ': құрылым');
    if (!Array.isArray(x.n) || x.n.length !== 4 || x.n[x.a] !== '' || x.n.some((v, i) => i !== x.a && !v)) errs.push(x.id + ': n (көмекші)');
    if (new Set(x.o).size !== 4) errs.push(x.id + ': нұсқалар қайталанады');
    const cl = x.o[x.a].length, ml = Math.max(...x.o.filter((_, i) => i !== x.a).map(s => s.length));
    if (cl > ml) errs.push(x.id + ': дұрыс жауап ең ұзын');
    if (cl > ml) longest++;
  });
  ['A', 'B', 'C'].forEach(l => { if (cnt[l] !== w.cnt[l]) errs.push(`${l}: ${cnt[l]} != ${w.cnt[l]}`); });
  console.log(`${errs.length ? '✗' : '✓'} ${w.n}-апта: ${it.length} сұрақ, A/B/C ${cnt.A}/${cnt.B}/${cnt.C}, жауап орны ${pos.join('/')}, дұрыс жауап ең ұзын: ${longest} (${Math.round(100 * longest / it.length)}%)`);
  errs.slice(0, 20).forEach(e => console.log('   ' + e)); bad += errs.length;
}
// қайталану: дәл сол сұрақ немесе сөздері ≥70% ұқсас (сұрақ + дұрыс жауап)
const jac = (a, b) => { let i = 0; for (const x of a) if (b.has(x)) i++; return i / (a.size + b.size - i || 1); };
let dup = 0;
for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) {
  const a = all[i], c = all[j];
  if (only && a.w !== only && c.w !== only) continue;
  if (a.q === c.q || jac(a.k, c.k) >= 0.7) { dup++; if (dup <= 30) console.log(`! ұқсас сұрақтар: ${a.id} ~ ${c.id} — ${a.q.slice(0, 50)} | ${c.q.slice(0, 50)}`); }
}
if (dup) console.log(`ұқсас жұптар: ${dup}`);
process.exit(bad || dup ? 1 : 0);
