// Тексеру: node tools/chem/check.js   (барлық дайын апталар)  немесе  node tools/chem/check.js 3
const fs = require('fs'), path = require('path');
global.window = global;
const dir = path.join(__dirname, '..', '..', 'data', 'chem');
require(path.join(dir, 'cweeks.js'));
const only = process.argv[2] ? +process.argv[2] : null;
let bad = 0, allQ = new Map();
for (const w of CWEEKS) {
  const f = path.join(dir, `c${String(w.n).padStart(2, '0')}.js`);
  const has = fs.existsSync(f);
  if (has === !!w.soon) { console.log(`✗ ${w.n}-апта: файл ${has ? 'бар' : 'жоқ'}, бірақ soon=${!!w.soon}`); bad++; }
  if (!has) continue;
  require(f);
  const b = QBANK['c' + w.n];
  if (!b) { console.log(`✗ ${w.n}: QBANK["c${w.n}"] жоқ`); bad++; continue; }
  b.items.forEach(x => { const k = x.q; if (!allQ.has(k)) allQ.set(k, []); allQ.get(k).push(x.id); });
  if (only && w.n !== only) continue;
  const it = b.items, cnt = { A: 0, B: 0, C: 0 }, pos = [0, 0, 0, 0], errs = [];
  it.forEach(x => {
    cnt[x.l]++; pos[x.a]++;
    if (!x.id || !x.t || !x.q || !Array.isArray(x.o) || x.o.length !== 4) errs.push(x.id + ': құрылым');
    if (!Array.isArray(x.n) || x.n.length !== 4 || x.n[x.a] !== '' || x.n.some((v, i) => i !== x.a && !v)) errs.push(x.id + ': n (көмекші)');
    if (new Set(x.o).size !== 4) errs.push(x.id + ': нұсқалар қайталанады');
    const cl = x.o[x.a].length, ml = Math.max(...x.o.filter((_, i) => i !== x.a).map(s => s.length));
    if (cl > ml + 2) errs.push(x.id + ': дұрыс жауап ең ұзын');
  });
  ['A', 'B', 'C'].forEach(l => { if (cnt[l] !== w.cnt[l]) errs.push(`${l}: ${cnt[l]} != ${w.cnt[l]}`); });
  console.log(`${errs.length ? '✗' : '✓'} ${w.n}-апта: ${it.length} сұрақ, A/B/C ${cnt.A}/${cnt.B}/${cnt.C}, жауап орны ${pos.join('/')}`);
  errs.slice(0, 20).forEach(e => console.log('   ' + e)); bad += errs.length;
}
for (const [q, ids] of allQ) if (ids.length > 1) console.log(`! басқа аптамен қайталанған сұрақ: ${ids.join(', ')} — ${q.slice(0, 60)}`);
process.exit(bad ? 1 : 0);
