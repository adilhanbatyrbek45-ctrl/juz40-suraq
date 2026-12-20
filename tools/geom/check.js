// node tools/geom/check.js [N]  — Геометрия базасын тексеру (ашық .js керек: tools/crypt.py unlock немесе build.py)
const fs = require('fs'); global.window = global;
const katex = require(__dirname + '/../../assets/lib/katex/katex.min.js');
eval(fs.readFileSync(__dirname + '/../../data/geom/gweeks.js', 'utf8'));
const MAC = {'\\tg': '\\operatorname{tg}', '\\ctg': '\\operatorname{ctg}'};
const only = process.argv[2] ? +process.argv[2] : null;
let bad = 0, tot = 0; const seen = new Map();
function texOk(s, whole) {
  const parts = whole ? ['', s] : s.split('$');
  if (!whole && parts.length % 2 === 0) return 'жұп емес $';
  for (let i = 1; i < parts.length; i += 2) {
    try { katex.renderToString(parts[i], {macros: MAC, throwOnError: true, strict: 'ignore'}); } catch (e) { return 'KaTeX: ' + parts[i].slice(0, 50) + ' → ' + e.message.slice(0, 80); }
  }
  return '';
}
for (const wk of GWEEKS) {
  if (only && wk.n !== only) continue;
  const f = __dirname + `/../../data/geom/g${String(wk.n).padStart(2, '0')}.js`;
  if (!fs.existsSync(f)) { if (!wk.soon) { console.log(`✗ ${wk.n}-апта: файл жоқ`); bad++; } continue; }
  eval(fs.readFileSync(f, 'utf8'));
  const it = QBANK['g' + wk.n].items, c = {A: 0, B: 0, C: 0}, pos = [0, 0, 0, 0];
  for (const q of it) {
    tot++; c[q.l]++; pos[q.a]++; const err = [];
    if (!wk.topics) err.push('topics');
    if (!q.q || q.q.length < 8) err.push('q');
    if (!Array.isArray(q.o) || q.o.length !== 4) err.push('o4');
    else if (new Set(q.o.map(s => s.replace(/\s/g, ''))).size !== 4) err.push('dupopt');
    if (!(q.a >= 0 && q.a < 4)) err.push('a');
    if (!q.e && !(q.n && q.n.filter(Boolean).length === 3)) err.push('e');
    if (!q.n || q.n.length !== 4 || q.n[q.a] || q.n.some((x, i) => i !== q.a && !x)) err.push('n');
    for (const s of [q.q, q.e || '', ...q.o, ...(q.n || [])]) { const m = texOk(s); if (m) err.push(m); }
    if (q.f) { const m = texOk(q.f, true); if (m) err.push('f ' + m); }
    const k = q.q + '|' + [...q.o].sort().join('|');
    if (seen.has(k)) err.push('dup:' + seen.get(k)); else seen.set(k, q.id);
    if (err.length) { bad++; console.log(q.id, err.join('; '), '|', q.q.slice(0, 70)); }
  }
  const ok = c.A === wk.cnt.A && c.B === wk.cnt.B && c.C === wk.cnt.C;
  if (!ok) bad++;
  console.log(`${ok ? '✓' : '✗'} ${wk.n}-апта: ${it.length} (A ${c.A} · B ${c.B} · C ${c.C}) жауап орны A/B/C/D: ${pos.join('/')}${wk.soon ? '  [soon белгісі тұр]' : ''}`);
}
console.log(bad ? `✗ ${bad} қате` : `✓ барлығы ${tot} сұрақ`);
