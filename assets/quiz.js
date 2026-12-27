/* JUZ40 онлайн тест — ортақ бөлік: сілтеме, сұрақ пакеті, нәтиже коды, сұрақты көрсету.
   Сервер жоқ. Сілтеменің # бөлігінде тесттің параметрлері мен тек осы сұрақтардың кілттері тұр (tools/crypt.py қараңыз). */
window.Quiz = (() => {
const S = {W: ['Информатика', '#17404E', ''], H: ['Қазақстан тарихы', '#AE2A00', 'hist/'], M: ['Математика', '#1B36B0', 'math/', 'tex'], B: ['Биология', '#00763A', 'bio/'], C: ['Химия', '#0062CA', 'chem/'],
  S: ['Математикалық сауаттылық', '#0B7280', 'ms/'], G: ['Геометрия', '#007A6E', 'geom/', 'mixed'], E: ['География', '#00427B', 'geo/'], D: ['Дүниежүзі тарихы', '#B84A10', 'wh/'],
  A: ['Қазақ әдебиеті', '#80592A', 'adeb/'], K: ['Қазақ тілі', '#9C3750', 'kaz/'], L: ['Құқық негіздері', '#00625C', 'law/'], P: ['Физика', '#742F85', 'phys/', 'mixed'],
  R: ['Русский язык', '#46559A', 'rus/'], N: ['Ағылшын тілі', '#BE2D4E', 'eng/'], T: ['Русская литература', '#00625C', 'lit/']};
const SH = {W: 'Инф', H: 'Тарих', M: 'Мат', B: 'Био', C: 'Хим', S: 'МСау', G: 'Геом', E: 'Гео', D: 'ДТ', A: 'Әдеб', K: 'ҚТіл', L: 'Құқ', P: 'Физ', R: 'Рус', N: 'Ағыл', T: 'Лит'};
const te = new TextEncoder(), td = new TextDecoder(), sub = crypto.subtle;
const cat = (...a) => { const o = new Uint8Array(a.reduce((s, x) => s + x.length, 0)); let p = 0; a.forEach(x => { o.set(x, p); p += x.length; }); return o; };
const sha = async b => new Uint8Array(await sub.digest('SHA-256', b));
const hmac = async (k, m) => new Uint8Array(await sub.sign('HMAC', await sub.importKey('raw', k, {name: 'HMAC', hash: 'SHA-256'}, false, ['sign']), m));
const b64u = u => btoa(String.fromCharCode(...u)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const ub64u = t => Uint8Array.from(atob(t.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const u32 = n => [n >>> 24, n >>> 16 & 255, n >>> 8 & 255, n & 255];
const hex = u => [...u].map(x => x.toString(16).padStart(2, '0')).join('');

/* ---- топ тізімі: сілтеме қысқа болуы үшін әр әріп 1 байт ---- */
const AL = (c => c + c.toLowerCase())('АӘБВГҒДЕЁЖЗИЙКҚЛМНҢОӨПРСТУҰҮФХҺЦЧШЩЪЫІЬЭЮЯABCDEFGHIJKLMNOPQRSTUVWXYZ') + " \n-'’.0123456789()";
const packNames = a => Uint8Array.from([...a.join('\n')].flatMap(c => { const i = AL.indexOf(c), v = c.charCodeAt(0); return i >= 0 ? [i] : [255, v >> 8, v & 255]; }));
const unpackNames = b => { let s = ''; for (let i = 0; i < b.length; i++) s += b[i] === 255 ? String.fromCharCode(b[++i] << 8 | b[++i]) : AL[b[i]] || ''; return s.split('\n').filter(Boolean); };
const parseNames = s => { const seen = new Set(); return String(s).split(/[\n;]+/).map(x => x.replace(/^[\s\d.)№•*–-]+/, '').replace(/\s+/g, ' ').trim().slice(0, 40)).filter(x => { const k = x.toLowerCase(); return x.length > 1 && !seen.has(k) && seen.add(k); }).slice(0, 100); };
/* ---- тест сілтемесі: 1, белгілер, минут u16, уақыт u32, пән әрпі, саны, (апта, деңгей<<14|нөмір, кілт 9)…, мәтін (атауы, нөмір, куратор, кесте), [0, топ тізімі] ---- */
async function encodeTest(master, ids, o) {
  const L = ids.every(x => x[0] === ids[0][0]) ? ids[0][0] : '*', parts = [];          // '*' — бірнеше пән: әр сұрақтың алдында пән әрпі (1 байт)
  for (const id of ids) {
    const m = /^([A-Z])(\d\d)-([ABC])-(\d+)$/.exec(id); if (!m || !S[m[1]]) throw new Error('id');
    if (L === '*') parts.push(Uint8Array.of(m[1].charCodeAt(0)));
    const n = 'ABC'.indexOf(m[3]) << 14 | +m[4];
    parts.push(Uint8Array.from([+m[2], n >> 8, n & 255]), (await hmac(master, te.encode('q:' + id))).slice(0, 9));
  }
  const head = Uint8Array.from([1, (o.shuffle ? 1 : 0) | (o.answers ? 2 : 0), o.min >> 8, o.min & 255, ...u32(o.ts || Math.floor(Date.now() / 1000)), L.charCodeAt(0), ids.length]);
  return b64u(cat(head, ...parts, te.encode([o.title, o.phone, o.curator, o.sheet].map(x => String(x || '').replace(/[\n\0]/g, ' ')).join('\n')), ...(o.names && o.names.length ? [Uint8Array.of(0), packNames(o.names)] : [])));
}
async function decodeTest(code) {
  const b = ub64u(code); if (b[0] !== 1 || b.length < 22) throw new Error('code');
  const dv = new DataView(b.buffer), n = b[9], q = []; let p = 10;
  const multi = b[8] === 42;
  for (let i = 0; i < n; i++, p += 12) { const L = String.fromCharCode(multi ? b[p++] : b[8]); if (!S[L]) throw new Error('code'); const v = dv.getUint16(p + 1), l = 'ABC'[v >> 14]; q.push({L, w: b[p], l, v, id: `${L}${String(b[p]).padStart(2, '0')}-${l}-${String(v & 16383).padStart(3, '0')}`, k: b.slice(p + 3, p + 12)}); }
  const z = b.indexOf(0, p), [title, phone, curator, sheet] = td.decode(b.slice(p, z < 0 ? b.length : z)).split('\n'), names = z < 0 ? [] : unpackNames(b.slice(z + 1));
  const subs = [...new Set(q.map(x => x.L))], letter = subs[0]; if (!q.length) throw new Error('code');
  return {shuffle: !!(b[1] & 1), answers: !!(b[1] & 2), min: dv.getUint16(2), ts: dv.getUint32(4), letter, subs, multi: subs.length > 1, subject: subs.length > 1 ? subs.map(x => S[x][0]).join(' + ') : S[letter][0], color: subs.length > 1 ? '#17404E' : S[letter][1], tex: subs.some(x => S[x][3]) ? 'any' : '', q, title: title || '', phone: (phone || '').replace(/\D/g, ''), curator: curator || '', sheet: /^[\w-]{20,120}$/.test(sheet || '') ? sheet : '', names,
    tid: hex((await sha(b)).slice(0, 5)), rk: await sha(cat(b, te.encode('result')))};
}
/* ---- сұрақтарды жүктеу: пакет үлкен болса, тек керек бөліктері (Range) ---- */
async function openQ(ct, k) {
  const ak = await sub.importKey('raw', await sha(cat(k, te.encode('juz40q'))), 'AES-GCM', false, ['decrypt']);
  return JSON.parse(td.decode(await sub.decrypt({name: 'AES-GCM', iv: ct.slice(0, 12)}, ak, ct.slice(12))));
}
async function loadPack(letter, w, qs, base) {
  const url = `${base || ''}data/q/${letter.toLowerCase()}${String(w).padStart(2, '0')}.bin`;
  const get = async (a, z) => { const r = await fetch(url, a == null ? {cache: 'no-cache'} : {cache: 'no-store', headers: {Range: `bytes=${a}-${z}`}}); if (!r.ok) throw new Error('net'); return {full: r.status !== 206, total: +((r.headers.get('Content-Range') || '').split('/')[1] || 0), b: new Uint8Array(await r.arrayBuffer())}; };
  let h = await get(0, 8191);
  if (!h.full && !(h.total > 300000 || qs.length < 3)) h = await get();
  const dv = new DataView(h.b.buffer), n = dv.getUint16(4), at = new Map();
  for (let i = 0; i < n; i++) at.set(dv.getUint16(6 + i * 10), [dv.getUint32(8 + i * 10), dv.getUint32(12 + i * 10)]);
  return Promise.all(qs.map(async q => {
    const e = at.get(q.v); if (!e) throw new Error('gone');
    const ct = h.full || e[0] + e[1] <= h.b.length ? h.b.slice(e[0], e[0] + e[1]) : (r => r.full ? r.b.slice(e[0], e[0] + e[1]) : r.b)(await get(e[0], e[0] + e[1] - 1));
    return Object.assign(await openQ(ct, q.k), {w: q.w});
  }));
}
async function loadTest(t, base) {
  const by = new Map(); t.q.forEach((q, i) => { const k = q.L + q.w; if (!by.has(k)) by.set(k, []); by.get(k).push([q, i]); });
  const out = [];
  await Promise.all([...by.values()].map(async a => (await loadPack(a[0][0].L, a[0][0].w, a.map(x => x[0]), base)).forEach((it, j) => { const L = a[j][0].L; out[a[j][1]] = Object.assign(it, {L, tx: S[L][3] || ''}); })));
  return out;
}
/* ---- нәтиже коды: JZ1.<тест 5, саны, талпыныс, секунд u16, уақыт u32, дұрыс биттері, аты, қол 5> ---- */
async function encodeResult(t, r) {
  const n = t.q.length, bits = new Uint8Array(Math.ceil(n / 8)); r.ok.forEach((x, i) => { if (x) bits[i >> 3] |= 128 >> (i & 7); });
  const s = Math.min(65535, r.sec), b = cat(Uint8Array.from([...t.tid.match(/../g).map(x => parseInt(x, 16)), n, Math.min(255, r.attempt), s >> 8, s & 255, ...u32(r.ts)]), bits, te.encode(r.name.slice(0, 60)));
  return 'JZ1.' + b64u(cat(b, (await hmac(t.rk, b)).slice(0, 5)));
}
async function decodeResult(code, tests) {        // tests: Map tid → decodeTest()
  const b = ub64u(code.replace(/^JZ1\./, '')), dv = new DataView(b.buffer), n = b[5], nb = Math.ceil(n / 8); if (b.length < 13 + nb + 6 || !n) throw new Error('code');
  const tid = hex(b.slice(0, 5)), t = tests && tests.get(tid), body = b.slice(0, -5);
  const ok = Array.from({length: n}, (_, i) => !!(b[13 + (i >> 3)] & 128 >> (i & 7)));
  return {tid, n, attempt: b[6], sec: dv.getUint16(7), ts: dv.getUint32(9), ok, score: ok.filter(Boolean).length, name: td.decode(b.slice(13 + nb, -5)),
    valid: t ? hex((await hmac(t.rk, body)).slice(0, 5)) === hex(b.slice(-5)) : null};
}
/* ---- Google кесте (куратордың Apps Script веб-қолданбасы) ---- */
const sheetId = u => (/\/s\/([\w-]{20,120})\/exec/.exec(u) || [])[1] || '';
async function callSheet(id, data) {
  const r = await fetch(`https://script.google.com/macros/s/${id}/exec`, {method: 'POST', headers: {'Content-Type': 'text/plain;charset=utf-8'}, body: JSON.stringify(data)});
  return r.json();
}
/* ---- көрсету ---- */
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const MAC = {'\\tg': '\\operatorname{tg}', '\\ctg': '\\operatorname{ctg}', '\\arctg': '\\operatorname{arctg}', '\\arcctg': '\\operatorname{arcctg}', '\\lg': '\\operatorname{lg}'};
function text(node, src, tex, whole) {
  if (!tex || !window.katex) { node.textContent = tex ? String(src).replace(/\$/g, '') : src; return node; }
  (whole ? ['', src] : String(src).split('$')).forEach((p, i) => {
    if (!p) return;
    if (i % 2 === 0) { node.appendChild(document.createTextNode(p)); return; }
    const sp = el('span'); try { katex.render(p, sp, {macros: MAC, throwOnError: false, strict: 'ignore'}); } catch (e) { sp.textContent = p; } node.appendChild(sp);
  });
  return node;
}
function question(it, t) {
  const d = el('div', 'q'); if (t && t.multi) d.appendChild(el('div', 'sbj', S[it.L][0])); d.appendChild(text(el('div', 'qt'), it.q, it.tx));
  if (it.code) d.appendChild(el('pre', 'code', it.code));
  if (it.tbl) { const w = el('div', 'tw'), tb = el('table'); it.tbl.forEach(r => { const tr = el('tr'); r.forEach(c => tr.appendChild(el('td', null, c))); tb.appendChild(tr); }); w.appendChild(tb); d.appendChild(w); }
  if (it.qa) d.appendChild(el('div', 'qt', it.qa));
  (it.img || []).forEach(s => { if (!/^data:image\//.test(s)) return; const im = el('img', 'fig'); im.src = s; im.alt = 'Сұрақтың суреті'; d.appendChild(im); });
  return d;
}
const option = (it, i, t) => text(el('span', 'ot' + (it.code ? ' mono' : '')), it.o[i], it.tx, it.tx === 'tex');
const phone = s => { let d = String(s || '').replace(/\D/g, ''); if (d.length === 11 && d[0] === '8') d = '7' + d.slice(1); if (d.length === 10 && d[0] === '7') d = '7' + d; return d; };
const wa = (p, msg) => `https://wa.me/${p}?text=${encodeURIComponent(msg)}`;
const mmss = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
return {SH, parseNames, sheetId, callSheet, S, encodeTest, decodeTest, loadTest, encodeResult, decodeResult, el, text, question, option, phone, wa, mmss, hex, b64u, ub64u};
})();
