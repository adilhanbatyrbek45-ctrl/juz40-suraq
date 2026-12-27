/* JUZ40 сұрақ конструкторы — Google Forms, Kahoot, Quizizz (Wayground) экспорты.
   Сервер жоқ: файлдар браузерде жасалады. window.JExport = {tex2txt, prepare, kahoot, wayground, forms} */
window.JExport = (() => {
/* ---------- LaTeX → қарапайым мәтін (Unicode). Мәтінмен берілмейтін өрнек (матрица т.б.) → қате ---------- */
const SYM = {cdot: '·', times: '×', pm: '±', mp: '∓', infty: '∞', cup: '∪', cap: '∩', in: '∈', notin: '∉', leq: '≤', le: '≤', geq: '≥', ge: '≥', ne: '≠', neq: '≠', approx: '≈',
  gg: '≫', ll: '≪', to: '→', rightarrow: '→', Rightarrow: '⇒', angle: '∠', perp: '⊥', parallel: '∥', varnothing: '∅', emptyset: '∅', ldots: '…', dots: '…', cdots: '…', circ: '°', vert: '|', mid: '|',
  triangle: '△', sim: '∼', subset: '⊂', setminus: '∖', partial: '∂', degree: '°', div: ':', prime: '′',
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', varepsilon: 'ε', epsilon: 'ε', eta: 'η', theta: 'θ', lambda: 'λ', mu: 'μ', nu: 'ν', pi: 'π', rho: 'ρ', sigma: 'σ', tau: 'τ', varphi: 'φ', phi: 'φ',
  chi: 'χ', psi: 'ψ', omega: 'ω', Gamma: 'Γ', Delta: 'Δ', Lambda: 'Λ', Sigma: 'Σ', Phi: 'Φ', Psi: 'Ψ', Omega: 'Ω', '%': '%', '{': '{', '}': '}', '$': '$', '#': '#', '&': '&', _: '_'};
const FN = new Set('sin cos tg ctg tan cot arcsin arccos arctg arcctg log ln lg lim max min'.split(' '));
const SKIP = new Set(['displaystyle', 'textstyle', 'limits', 'nolimits', '!', 'left', 'right', 'big', 'Big', 'bigl', 'bigr', 'Bigl', 'Bigr']);
const SPACE = new Set([',', ';', ':', ' ', 'quad', 'qquad']);
const mk = (a, b) => { const o = {}; [...a].forEach((c, i) => { o[c] = [...b][i]; }); return o; };
const SUP = mk('0123456789+−-()nixyabcdekmpt', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾ⁿⁱˣʸᵃᵇᶜᵈᵉᵏᵐᵖᵗ');
const SUB = mk('0123456789+−-()aeoxhklmnpstir', '₀₁₂₃₄₅₆₇₈₉₊₋₋₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢᵣ');
const BB = {R: 'ℝ', N: 'ℕ', Z: 'ℤ', Q: 'ℚ', C: 'ℂ'};
const bad = m => { throw new Error('tex: ' + m); };
const toks = s => (s.match(/\\[a-zA-Z]+\s*|\\[\s\S]|[\s\S]/g) || []).map(t => /^\\[a-zA-Z]/.test(t) ? t.trim() : t);
const simple = s => /^[\p{L}\p{N}°′₀-₉ₐₑₒₓₙ⁰¹²³⁴-⁹ⁿˣ\u0305\u20D7]+$/u.test(s) || /^√[\p{L}\p{N}]+$/u.test(s) || /^\p{L}_(?:\p{L}|\([\p{L}\p{N}]+\))$/u.test(s) || /^[\p{N},]+$/u.test(s);
const denom = s => /^[\p{N},]+$/u.test(s) || /^\p{L}(?:[₀-₉ₐ-ₜ⁰-ⁿ²³ˣ\u0305\u20D7]*|_\p{L}|_\([\p{L}\p{N}]+\))$/u.test(s) || /^√\p{N}+$/u.test(s);
const mapAll = (s, M) => (t => t.every(c => M[c]) ? t.map(c => M[c]).join('') : null)([...s.replace(/ /g, '')]);
const comb = (s, ch) => [...s.replace(/\s/g, '')].map(c => c + ch).join('');
function tex2txt(src) {
  const T = toks(src); let p = 0;
  const arg = () => {
    while (T[p] === ' ') p++;
    if (p >= T.length) bad('arg');
    if (T[p] === '{') { p++; const r = seq('}'); p++; return r; }
    return one();
  };
  const raw = () => { while (T[p] === ' ') p++; if (T[p] !== '{') return T[p++]; let d = 1, r = ''; p++; while (p < T.length) { if (T[p] === '{') d++; if (T[p] === '}' && !--d) break; r += T[p++]; } p++; return r; };
  const FR = '\uE000', FE = '\uE001', FUN = '\uE002', ENDF = '\uE003';      // белгілер: бөлшек басы/соңы, функция аты
  const clean = s => s.replace(/[\uE000-\uE003]/g, '');
  function one() {
    const t = T[p++];
    if (t === '{') { p--; return arg(); }
    if (t[0] !== '\\') return t === '-' ? '−' : t === '~' ? ' ' : t === "'" ? '′' : t;
    const c = t.slice(1);
    if (SPACE.has(c)) return ' ';
    if (SKIP.has(c)) { if (c === 'left' || c === 'right') { while (T[p] === ' ') p++; if (T[p] === '.') p++; } return ''; }
    if (FN.has(c)) return FUN + c + ENDF;
    if (c === 'dfrac' || c === 'frac' || c === 'tfrac') {
      const a = tidy(arg()).trim(), b = tidy(arg()).trim();
      return FR + (simple(a) ? a : `(${a})`) + '/' + (denom(b) ? b : `(${b})`) + FE;
    }
    if (c === 'sqrt') {
      let n = '';
      if (T[p] === '[') { p++; while (T[p] !== ']') n += T[p++]; p++; }
      const a = tidy(arg()).trim(), r = !n || n === '2' ? '√' : n === '3' ? '∛' : n === '4' ? '∜' : (mapAll(n, SUP) || bad('root')) + '√';
      return r + (/^[\p{L}\p{N}]$|^\p{N}+$/u.test(a) ? a : `(${a})`);
    }
    if (c === 'text' || c === 'mathrm' || c === 'operatorname' || c === 'textbf' || c === 'mathbf') return raw().replace(/\\[,; ]/g, ' ').replace(/\\/g, '');
    if (c === 'mathbb') return BB[tidy(arg())] || bad('mathbb');
    if (c === 'mathcal') { const a = tidy(arg()); return {E: 'ℰ', F: 'ℱ', L: 'ℒ'}[a] || a; }
    if (c === 'vec' || c === 'overrightarrow') return comb(tidy(arg()), '\u20D7');
    if (c === 'overline' || c === 'bar') { const a = tidy(arg()); return a.replace(/\s/g, '').length > 3 ? bad('overline') : comb(a, '\u0305'); }
    if (c === 'widehat' || c === 'hat') { const a = tidy(arg()).trim(); return a.length > 1 ? '∠' + a : bad('hat'); }
    if (c === 'underbrace') { const a = arg(); if (T[p] === '_') { p++; return `${a} (${tidy(arg())})`; } return a; }
    if (c === 'int') {
      let lo = '', hi = '';
      for (let k = 0; k < 2; k++) { while (T[p] === ' ') p++; if (T[p] === '_') { p++; lo = tidy(arg()).trim(); } else if (T[p] === '^') { p++; hi = tidy(arg()).trim(); } }
      if (!lo && !hi) return '∫ ';
      const a = mapAll(lo, SUB), b = mapAll(hi, SUP);
      return a && b ? `∫${a}${b} ` : `∫[${lo}; ${hi}] `;
    }
    if (c === 'begin') {
      const e = raw(); if (e !== 'cases') bad(e);
      const rows = []; let r = '';
      while (p < T.length) {
        if (T[p] === '\\end') { p++; raw(); break; }
        if (T[p] === '\\\\') { rows.push(r); r = ''; p++; continue; }
        if (T[p] === '&') { p++; r += ' '; continue; }
        r += atom();
      }
      rows.push(r);
      return '{ ' + rows.map(x => tidy(x)).join('; ') + ' }';
    }
    if (c in SYM) return SYM[c];
    return bad(c);
  }
  function atom() {          // бір элемент + оның дәрежесі / индексі
    let b = T[p] === '^' || T[p] === '_' ? '' : one();
    while (T[p] === '^' || T[p] === '_') {
      const up = T[p] === '^'; p++;
      const a = tidy(arg()).trim(), m = mapAll(a, up ? SUP : SUB);
      const s = up && (a === '°' || /^′+$/.test(a)) ? a : m || (up ? '^' : '_') + (/^\p{N}+$|^\p{L}$/u.test(a) ? a : `(${a})`);
      if (b.endsWith(ENDF)) b = b.slice(0, -1) + s + ENDF;
      else if (b.startsWith(FR)) b = '(' + clean(b) + ')' + s;
      else b += s;
    }
    return b;
  }
  function seq(end) { let r = ''; while (p < T.length && T[p] !== end) r += atom(); if (end && p >= T.length) bad('brace'); return r; }
  function tidy(s) {
    // функция атынан кейін бос орын: sin x, log₂ 8, sin²x → sin² x; алдында да: 2 sin x
    s = s.replace(/([\p{L}\p{N}])\uE002/gu, '$1 \uE002').replace(/\uE003(?=[\p{L}\p{N}√∛\uE000\uE002])/gu, '\uE003 ');
    // бөлшек көршілермен шатаспауы үшін: 2 1/3 (аралас сан), әйтпесе (a/b)x
    let o = '';
    for (let i = 0; i < s.length; i++) {
      if (s[i] !== FR) { o += s[i]; continue; }
      const e = s.indexOf(FE, i), f = s.slice(i + 1, e), prev = clean(o).slice(-1), next = clean(s.slice(e + 1))[0] || '';
      const num = /^\p{N}+\/\p{N}+$/u.test(f), left = /[\p{L}\p{N}₀-₉²³¹⁰-⁹√)°]/u.test(prev), right = /[\p{L}\p{N}√∛(]/u.test(next);
      if (num && /\p{N}/u.test(prev) && !right) o += ' ' + f; else o += left || right ? `(${f})` : f;
      i = e;
    }
    return clean(o).replace(/[ \t]+/g, ' ').replace(/\s*([=<>≤≥≠≈∈⇒∪∩])\s*/g, ' $1 ').replace(/([\p{L}\p{N})°²³ₐ-ₜ₀-₉⁰-ⁿ\u20D7\u0305])\s*([+−±])\s*(?=[\p{L}\p{N}(√∛])/gu, '$1 $2 ').replace(/\(\s+/g, '(').replace(/\s+([),;.])/g, '$1').replace(/^\s*([=<>≤≥])\s/, '$1 ')
      .replace(/\s*·\s*/g, '·').replace(/([({;[=<>≤≥:]\s*|^)([−+])\s+/g, '$1$2').trim();
  }
  return tidy(seq());
}
/* "мәтін $формула$ мәтін" */
const mixed = s => String(s).split('$').map((x, i) => i % 2 ? tex2txt(x) : x.replace(/([\p{L}])\^([23])/gu, (_, a, b) => a + SUP[b])).join('').replace(/[ \u00A0]+/g, ' ').trim();

/* Kahoot / Wayground <тег> мен &nbsp; сияқты жазбаны HTML деп түсінеді (қате береді не жасырып қояды) → ұқсас таңбалар: ‹p›, ＆nbsp; */
const noHtml = s => s.replace(/<(\/?[a-zA-Z!?][^<>]*)>/g, '‹$1›').replace(/<(?=[a-zA-Z\/!?])/g, '< ').replace(/&(?=#?\w+;)/g, '＆');
/* ---------- бір сұрақты сервиске лайықтау ---------- */
function conv(it, c, to) {
  const q0 = c.tex ? mixed(it.q) : it.q.trim(), o = it.o.map(x => c.tex ? (c.mixed ? mixed(x) : tex2txt(x)) : String(x).trim());
  if (o.some(x => !x) || new Set(o.map(x => x.replace(/\s+/g, ' '))).size < o.length) throw new Error('options');
  const soft = x => { try { return c.tex ? mixed(x) : x; } catch (e) { return ''; } };
  let ex = it.e ? soft(it.e) : '';
  if (!ex && it.n) ex = it.n.map((n, i) => n && i !== it.a ? `${o[i]} — ${soft(n)}` : '').filter(x => x && !/— $/.test(x)).join('\n');
  const r = {id: it.id, a: it.a, o, q: q0, ex: ex.slice(0, 900), help: '', img: it.img || null};
  if (to === 'forms') {
    const h = [];
    if (it.code) h.push(it.code.replace(/^ +/gm, m => '\u00A0'.repeat(m.length)));
    if (it.tbl) h.push(it.tbl.map(x => x.join(' | ')).join('\n'));
    if (it.qa) h.push(it.qa);
    r.help = h.join('\n');
    return r;
  }
  if (it.img || it.tbl) throw new Error('image');
  if (it.qa) r.q += ' ' + it.qa;
  if (it.code) {
    if (to === 'kahoot') { if (/\n/.test(it.code.trim())) throw new Error('code'); r.q += ' ' + it.code.trim(); }
    else r.q += '\n' + it.code.replace(/^ +/gm, m => '\u00A0'.repeat(m.length));
  }
  r.q = noHtml(r.q); r.o = r.o.map(noHtml); r.ex = noHtml(r.ex);
  if (to === 'kahoot' && (r.q.length > 120 || r.o.some(x => x.length > 75))) throw new Error('length');
  return r;
}
/* sel — таңдалған сұрақтар; pool(it) — орнына қоюға болатын сұрақтар (сол апта, сол деңгей) */
function prepare(sel, pool, cf, to, max) {          // cf — {tex, mixed} немесе сұраққа қарай беретін функция (жинақта пәндер әртүрлі)
  const c = typeof cf === 'function' ? cf : () => cf;
  const used = new Set(sel.map(x => x.id)), items = [], swapped = [], dropped = [];
  sel.slice(0, max).forEach((it, i) => {
    try { items.push(Object.assign(conv(it, c(it), to), {sec: c(it).sec})); return; } catch (e) { /* төменде ауыстырамыз */ }
    const P = pool(it).filter(x => !used.has(x.id)), same = P.filter(x => x.t === it.t), rest = P.filter(x => x.t !== it.t);
    for (const x of [...same, ...rest]) {
      try { const r = Object.assign(conv(x, c(x), to), {sec: c(x).sec}); used.add(x.id); items.push(r); swapped.push(i + 1); return; } catch (e) { /* келесісі */ }
    }
    dropped.push(i + 1);
  });
  return {items, swapped, dropped, cut: Math.max(0, sel.length - max)};
}

/* ---------- xlsx (бір парақ, кітапханасыз) ---------- */
const X = s => String(s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const CRC = (() => { const t = []; for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return b => { let c = 0xFFFFFFFF; for (const x of b) c = t[(c ^ x) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }; })();
function zip(files) {
  const enc = new TextEncoder(), out = [], dir = []; let off = 0, dl = 0;
  const hd = (sig, a) => { const b = new Uint8Array(a.reduce((s, x) => s + x[1], 4)), d = new DataView(b.buffer); d.setUint32(0, sig, true); let p = 4; a.forEach(([v, n]) => { n === 4 ? d.setUint32(p, v, true) : d.setUint16(p, v, true); p += n; }); return b; };
  for (const [name, txt] of files) {
    const n = enc.encode(name), b = enc.encode(txt), crc = CRC(b), com = [[20, 2], [0x800, 2], [0, 2], [0, 2], [0x5C21, 2], [crc, 4], [b.length, 4], [b.length, 4], [n.length, 2], [0, 2]];
    out.push(hd(0x04034B50, com), n, b);
    const c = hd(0x02014B50, [[20, 2], ...com, [0, 2], [0, 2], [0, 2], [0, 4], [off, 4]]);
    dir.push(c, n); dl += c.length + n.length; off += 30 + n.length + b.length;
  }
  return new Blob([...out, ...dir, hd(0x06054B50, [[0, 2], [0, 2], [files.length, 2], [files.length, 2], [dl, 4], [off, 4], [0, 2]])], {type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
}
function xlsx(rows, widths) {
  const ss = new Map(), si = s => { if (!ss.has(s)) ss.set(s, ss.size); return ss.get(s); };
  const body = rows.map((r, i) => `<row r="${i + 1}">` + (r || []).map((v, j) => {
    if (v == null || v === '') return '';
    const ref = 'ABCDEFGHIJK'[j] + (i + 1);
    return typeof v === 'number' ? `<c r="${ref}" s="1"><v>${v}</v></c>` : `<c r="${ref}" s="1" t="s"><v>${si(v)}</v></c>`;
  }).join('') + '</row>').join('');
  const H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n', M = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main', R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships', P = 'http://schemas.openxmlformats.org/package/2006/';
  const CT = 'application/vnd.openxmlformats-officedocument.spreadsheetml.';
  return zip([
    ['[Content_Types].xml', `${H}<Types xmlns="${P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="${CT}sharedStrings+xml"/></Types>`],
    ['_rels/.rels', `${H}<Relationships xmlns="${P}relationships"><Relationship Id="rId1" Type="${R}/officeDocument" Target="xl/workbook.xml"/></Relationships>`],
    ['xl/workbook.xml', `${H}<workbook xmlns="${M}" xmlns:r="${R}"><sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>`],
    ['xl/_rels/workbook.xml.rels', `${H}<Relationships xmlns="${P}relationships"><Relationship Id="rId1" Type="${R}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${R}/styles" Target="styles.xml"/><Relationship Id="rId3" Type="${R}/sharedStrings" Target="sharedStrings.xml"/></Relationships>`],
    ['xl/styles.xml', `${H}<styleSheet xmlns="${M}"><fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs></styleSheet>`],
    ['xl/sharedStrings.xml', `${H}<sst xmlns="${M}" count="${ss.size}" uniqueCount="${ss.size}">${[...ss.keys()].map(s => `<si><t xml:space="preserve">${X(s)}</t></si>`).join('')}</sst>`],
    ['xl/worksheets/sheet1.xml', `${H}<worksheet xmlns="${M}"><cols>${widths.map((w, i) => `<col min="${i + 1}" max="${i + 1}" width="${w}" customWidth="1"/>`).join('')}</cols><sheetData>${body}</sheetData></worksheet>`]]);
}
/* Kahoot ресми шаблоны: 8-жол — тақырыптар, сұрақтар 9-жолдан, A бағаны — нөмір */
const kahoot = (items, sec) => xlsx([null,
  [null, 'Quiz template (download the file to use it)'],
  [null, 'Add questions, at least two answer alternatives, time limit and choose correct answers (at least one). Have fun creating your awesome quiz!'],
  [null, 'Remember: questions have a limit of 120 characters and answers can have 75 characters max. Text will turn red in Excel or Google Docs if you exceed this limit. If several answers are correct, separate them with a comma.'],
  [null, "See an example question below (don't forget to overwrite this with your first question!)"],
  [null, "And remember,  if you're not using Excel you need to export to .xlsx format before you upload to Kahoot!"], null,
  [null, 'Question - 120 max length', 'Answer 1 - 75 max length', 'Answer 2 - 75 max length', 'Answer 3 - 75 max length', 'Answer 4 - 75 max length', 'Time limit', 'Correct answer(s)'],
  ...items.map((x, i) => [i + 1, x.q, ...x.o, sec, x.a + 1])], [5, 60, 32, 32, 32, 32, 12, 18]);
/* Quizizz / Wayground ресми шаблоны (QuizizzSampleSpreadsheetUpdated_v2): 1-жол — тақырыптар, 2-жол — түсіндірме */
const wayground = (items, sec) => xlsx([
  ['Question Text', 'Question Type', 'Option 1', 'Option 2', 'Option 3', 'Option 4', 'Option 5', 'Correct Answer', 'Time in seconds', 'Image Link', 'Answer explanation'],
  ['Text of the question\n\n(required)\n\n\n', 'Question Type\n\n(default is Multiple Choice)\n\n', 'Text for option 1\n\n(required in all cases except open-ended & draw questions)', 'Text for option 2\n\n(required in all cases except open-ended & draw questions)', 'Text for option 3\n\n(optional)\n\n\n', 'Text for option 4\n\n(optional)\n\n\n', 'Text for option 5\n\n(optional)\n\n\n', 'The correct option choice (between 1-5).\n\nLeave blank for "Open-Ended", "Poll", "Draw" and "Fill-in-the-Blank".', 'Time in seconds\n\n(optional, default value is 30 seconds)\n', 'Link of the image\n\n(optional)\n\n\n', 'Explanation for the answer\n(optional)\n\n\n'],
  ...items.map(x => [x.q, 'Multiple Choice', ...x.o, null, x.a + 1, sec, null, x.ex])], [60, 18, 26, 26, 26, 26, 12, 14, 12, 14, 50]);

/* Google Forms: куратордың өз аккаунтында іске қосылатын Apps Script мәтіні */
function forms(items, title, desc) {
  const J = v => JSON.stringify(v).replace(/[\u2028\u2029]/g, ' ').replace(/<\//g, '<\\/');
  return `/* JUZ40 · Сұрақ конструкторы → Google Forms тесті
   1) Осы мәтінді script.new бетіне толық қой  2) ▶ Run (Выполнить) бас  3) рұқсат бер
   Төмендегі журналда (Execution log) тест сілтемесі шығады. */
var TITLE = ${J(title)};
var DESC = ${J(desc)};
var Q = [
${items.map((x, i) => J({q: x.q, o: x.o, a: x.a, h: x.help || undefined, f: x.ex || undefined, img: x.img || undefined, s: x.sec && (!i || items[i - 1].sec !== x.sec) ? x.sec : undefined})).join(',\n')}
];
function createTest() {
  var form = FormApp.create(TITLE);
  form.setIsQuiz(true).setDescription(DESC).setProgressBar(true);
  form.addTextItem().setTitle('Аты-жөнің').setRequired(true);
  for (var i = 0; i < Q.length; i++) {
    var x = Q[i], n = (i + 1) + '. ';
    if (x.s) form.addSectionHeaderItem().setTitle(x.s);
    (x.img || []).forEach(function (d) {
      var m = d.match(/^data:(image\\/[a-z+]+);base64,(.*)$/);
      if (m) form.addImageItem().setTitle((i + 1) + '-сұрақтың суреті').setImage(Utilities.newBlob(Utilities.base64Decode(m[2]), m[1], 'q' + (i + 1)));
    });
    var it = form.addMultipleChoiceItem().setTitle(n + x.q).setPoints(1);
    if (x.h) it.setHelpText(x.h);
    it.setChoices(x.o.map(function (t, k) { return it.createChoice(t, k === x.a); }));
    if (x.f) it.setFeedbackForIncorrect(FormApp.createFeedback().setText(x.f).build());
  }
  try { form.setPublished(true); } catch (e) { Logger.log('Форманы қолмен жарияла: Publish / Опубликовать'); }
  Logger.log('ДАЙЫН ✓ ' + Q.length + ' сұрақ');
  Logger.log('ОҚУШЫЛАРҒА СІЛТЕМЕ: ' + form.getPublishedUrl());
  Logger.log('ӨҢДЕУ (өзіңе): ' + form.getEditUrl());
}
`;
}
return {noHtml, tex2txt, mixed, conv, prepare, kahoot, wayground, forms};
})();
