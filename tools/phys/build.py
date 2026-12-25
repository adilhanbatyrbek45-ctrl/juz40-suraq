#!/usr/bin/env python3
"""Физика аптасын жинау: python3 tools/phys/build.py N файл.txt     (файл реподан тыс сақталады)
Файл форматы:
  #3 10-сынып, §7            – тақырып нөмірі (pweeks.js ретімен) және оқулықтағы орны (көмекшіде шығады)
  Сұрақ|Дұрыс|Қате1~түсіндірме|Қате2~…|Қате3~…[|e:…]          – мәтіндік сұрақ (алдындағы ##A/##B/##C деңгейі)
  @fam                       – ұғымдар тобы: аты[*]|анықтама|формула(TeX)|бірлік   (* – тәуелдік жалғаулы атау)
  @st Тақырып                – тұжырымдар: «+ дұрыс» / «- қате~себебі»
  =A3|айнымалылар|шарт <x>|жауап|бірлік|қате~себеп|…|e:шешуі    – есеп шаблоны, 3 нұсқа, жауабын код есептейді
    айнымалылар: m=R(2,9);a=C(2,4,5);?m*a<40 ; <өрнек> – мәні, <!> – жауап; жауап "мәтін <x>" түрінде де бола алады"""
import json, random, sys, os, re, math
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
wp = os.path.join(root, 'data', 'phys', 'pweeks.js')
W = json.loads(open(wp, encoding='utf8').read().split('=', 1)[1].rstrip().rstrip(';'))
UN = {'Н': 'күштің', 'Дж': 'жұмыс пен энергияның', 'Вт': 'қуаттың', 'Па': 'қысымның', 'кг': 'массаның', 'м/с': 'жылдамдықтың', 'м/с²': 'үдеудің', 'с': 'уақыттың', 'кг/м³': 'тығыздықтың',
      'Кл': 'электр зарядының', 'В': 'кернеудің', 'А': 'ток күшінің', 'Ом': 'кедергінің', 'Ф': 'электрсыйымдылықтың', 'Тл': 'магнит индукциясының', 'Вб': 'магнит ағынының', 'Гн': 'индуктивтіліктің', 'Гц': 'жиіліктің', 'К': 'температураның', 'моль': 'зат мөлшерінің'}
V = 'аәеэоөұүыіуияюё'
def suf(w, kind):
    poss = w.endswith('*'); w = w.rstrip('*'); l = w[-1].lower()
    hv = [c for c in w.lower() if c in 'аәеэоөұүыіияю']; fr = bool(hv) and hv[-1] in 'әеэөүіи'
    i = 'і' if fr else 'ы'
    if kind == 'acc': return w + ('н' if poss else ('н' if l in V and l != 'у' else 'д' if l in 'мнңлрйзжув' else 'т') + i)
    return w + ('н' if (l in V and l != 'у') or l in 'мнң' else 'д' if l in 'лрйзжув' else 'т') + i + 'ң'
low = lambda s: s[0].lower() + s[1:] if len(s) > 1 and not s[1].isupper() and not s.startswith(('ХБЖ', '$')) else s
EQ = [{'Н/Кл', 'В/м'}, {'Н·м', 'Дж'}, {'Па', 'Н/м²', 'Дж/м³'}, {'Вт', 'Дж/с', 'В·А'}, {'Н/м', 'Дж/м²', 'кг/с²'}, {'Вб', 'Тл·м²', 'В·с'}, {'Н·с', 'кг·м/с'}, {'Ом', 'В/А'}, {'Ф', 'Кл/В'}, {'м/с²', 'Н/кг'}, {'Гц', 'с⁻¹'}]   # тең бірліктер бір сұрақта қатар тұрмайды
def num(v, tex):
    if isinstance(v, str): return v
    if v == 0: return '0'
    a = abs(v); r = next((float(f'{v:.{k}g}') for k in (3, 4, 5) if abs(float(f'{v:.{k}g}') - v) < 1e-9 * a), round(v) if a >= 1000 else float(f'{v:.3g}'))
    if a >= 1000 and abs(v - round(v)) < 1e-6 * a: r = round(v)
    if a >= 1e5 or a < 1e-3:
        ex = math.floor(math.log10(abs(r)) + 1e-12); m = float(f'{r / 10 ** ex:.3g}'); ms = f'{m:g}'
        t = ('' if ms == '1' else '-' if ms == '-1' else ms.replace('.', '{,}') + r'\cdot ') + '10^{%d}' % ex
        return t if tex else f'${t}$'
    s = f'{r:.10g}'
    if tex: return s.replace('.', '{,}')
    return s.replace('.', ',').replace('-', '−')
exact = lambda v: isinstance(v, str) or v == 0 or abs(float(f'{v:.5g}') - v) < 1e-9 * abs(v) or 1000 <= abs(v) < 1e5 and abs(v - round(v)) < 1e-6
def fill(s, env, ans=None):
    if ans is not None and not exact(ans): s = s.replace('=<!>', r'\approx<!>')
    out = ''; i = 0; tx = False
    for m in re.finditer(r'\$|<([^<>]+)>', s):
        out += s[i:m.start()]; i = m.end()
        if m[0] == '$': tx = not tx; out += '$'; continue
        out += (ans if tx else ans) if m[1] == '!' and isinstance(ans, str) else num(ans if m[1] == '!' else eval(m[1], G, env), tx)
    return re.sub(r'(?<![\d,.}c])1(?=t(?:\^|\W|$))', '', (out + s[i:]).replace('$$', ''))
G = {'pi': math.pi, 'sqrt': math.sqrt, 'sin': lambda d: round(math.sin(math.radians(d)), 12) + 0.0, 'cos': lambda d: round(math.cos(math.radians(d)), 12) + 0.0, 'tan': lambda d: math.tan(math.radians(d)), 'abs': abs, 'round': round, 'log2': math.log2, 'min': min, 'max': max, 'int': int, 'str': str}
def vis(s):   # көзге көрінетін ұзындығы (TeX ескеріле)
    s = re.sub(r'\\(d?frac|sqrt|cdot|vec|text|mathrm|left|right|,|;)', '', s); s = re.sub(r'\\[a-zA-Z]+', 'x', s); return len(re.sub(r'[{}$^_\\ ]', '', s)) if '$' in s else len(s)

fx.num = num
def build(week, src, write=True):
    info = next(w for w in W if w['n'] == week); rng = random.Random(20400000 + week); errs = []; rows = {'A': [], 'B': [], 'C': []}; warn = []
    lv, top, ref, gid = 'A', None, '', [0]
    G['R'] = lambda a, b, s=1: rng.randrange(0, int(round((b - a) / s)) + 1) * s + a if isinstance(s, int) else round(rng.randrange(0, int(round((b - a) / s)) + 1) * s + a, 6)
    G['C'] = lambda *x: rng.choice(x)
    def add(L, q, cor, wr, e=None, g=None, f=None, chk=True):
        o = [x[0] for x in wr]; n = [x[1] for x in wr]
        if len({x.lower() if '$' not in x else x for x in o + [cor]}) != 4: errs.append(f'нұсқалар қайталанады: {q[:60]} {o + [cor]}'); return
        if chk and vis(cor) > max(map(vis, o)) + (5 if vis(cor) <= 24 else 2): errs.append(f'дұрыс жауап ең ұзын: {q[:70]} → {cor}')
        rows[L].append(dict(t=top, s=ref, q=q, c=cor, o=o, n=n, e=e, g=g))
    def newg(): gid[0] += 1; return gid[0]
    def fam(B):
        E = [[x.strip() for x in r.split('|')] + [''] * 3 for r in B]; E = [r[:4] for r in E]; L = lv
        for i, (nm, d, f, u) in enumerate(E):
            oth = [x for j, x in enumerate(E) if j != i]; nn = nm.rstrip('*'); cap = lambda s: s[0].upper() + s[1:]
            if d and not d.startswith('!'):
                pool = [x for x in oth if x[1]]; 
                for _ in range(200):
                    p = rng.sample(pool, 3)
                    if len(nn) <= max(len(x[0].rstrip('*')) for x in p) + 2: break
                add(L, d + ' қалай аталады?', cap(nn), [(cap(x[0].rstrip('*')), 'Ол – ' + low(x[1].lstrip('!'))) for x in p])
            if d.startswith('!'): continue
            if f:
                pool = []; 
                for x in rng.sample(oth, len(oth)):
                    if x[2] and x[2] != f and all(x[2] != y[2] for y in pool): pool.append(x)
                if len(pool) < 3: errs.append('формула жетпейді: ' + nn); continue
                add(L, f'{cap(suf(nm, "acc"))} анықтайтын формуланы көрсетіңіз', f'${f}$', [(f'${x[2]}$', f'Бұл – {suf(x[0], "gen")} формуласы') for x in pool[:3]], chk=False)
            if u:
                us = [(k, v) for k, v in UN.items() if k != u]; own = [(x[3], suf(x[0], 'gen')) for x in oth if x[3] and x[3] != u]; z = {}
                for k, v in rng.sample(own, len(own)) + rng.sample(us, len(us)):
                    if not any(u in e and k in e for e in EQ): z.setdefault(k, v)
                add(L, f'ХБЖ-дағы {suf(nm, "gen")} өлшем бірлігі', u, [(k, f'Бұл – {v} бірлігі') for k, v in list(z.items())[:3]], chk=False)
    def st(subj, B):
        T = [x[1:].strip() for x in B if x[0] == '+']; F = [[y.strip() for y in x[1:].split('~')] for x in B if x[0] in '-–']
        if any(len(x) != 2 for x in F): errs.append('тұжырым форматы: ' + subj); return
        T = rng.sample(T, len(T)); F = rng.sample(F, len(F)); T0 = list(T)
        dot = lambda s: s.rstrip('.')
        while len(T) >= 2 and len(F) >= 2:
            S = [(T.pop(), None), (T.pop(), None)] + [tuple(F.pop()) for _ in range(2)]; rng.shuffle(S)
            good = [i for i, x in enumerate(S) if not x[1]]; pairs = [(i, j) for i in range(4) for j in range(i + 1, 4) if [i, j] != good]
            wr = []
            for i, j in rng.sample(pairs, 3):
                bad = [k for k in (i, j) if S[k][1]]; wr.append((f'{i + 1} және {j + 1}', '; '.join(f'{k + 1}-тұжырым қате: {low(S[k][1])}' for k in bad)))
            add('C', f'{subj} туралы дұрыс тұжырымдардың нөмірлерін көрсетіңіз:\n' + '\n'.join(f'{i + 1}) {dot(x[0])}' for i, x in enumerate(S)), f'{good[0] + 1} және {good[1] + 1}', wr,
                e='Қателері: ' + '; '.join(f'{i + 1}) {low(x[1])}' for i, x in enumerate(S) if x[1]) + '.')
        while T and len(F) >= 3:
            for t in sorted(T, key=len):
                c = sorted(F, key=lambda x: -len(x[0]))
                if vis(dot(t)) <= vis(dot(c[0][0])):
                    p = [c[0]] + rng.sample(c[1:], 2); break
            else: errs.append(f'{subj}: дұрысы ең ұзын: {T}'); return
            T.remove(t); [F.remove(x) for x in p]
            add('B', f'{subj} туралы дұрыс тұжырымды таңдаңыз', dot(t), [(dot(a), b) for a, b in p])
        if F and len(T0) >= 3 and len(T) >= 1:
            for f in F:
                c = sorted(T0, key=lambda x: -len(x))
                if vis(dot(f[0])) <= vis(dot(c[0])):
                    p = [c[0]] + rng.sample(c[1:], 2)
                    add('B', f'{subj} туралы қате тұжырымды табыңыз', dot(f[0]), [(dot(a), 'Оқулық бойынша бұл – дұрыс тұжырым') for a in p], e=f[1] + '.'); break
    seenq = {}; tpl = []
    def calc(r, more=0):
        p = [x.strip() for x in r[1:].split('|')]; L, n = p[0][0], 1; e = p.pop()[2:].strip() if p[-1].startswith('e:') else None
        if len(p) != 8 or not e: errs.append(f'есеп форматы ({len(p)}): {r[:90]}'); return
        _, vs, q, an, un, *wr = p
        if not more and p[0][-1] != '!': tpl.append((L, n, r, top, ref, gid[0] + 1))
        g = more or newg(); seen = seenq.setdefault(g, set()); k = 0; n = 1 if more else n
        for _try in range(4000):
            if k >= n: break
            env = {}; ok = True
            try:
                for a in filter(None, (x.strip() for x in vs.split(';'))):
                    if a[0] == '?':
                        if not eval(a[1:], G, env): ok = False; break
                    else: x, y = a.split('=', 1); env[x.strip()] = eval(y, G, env)
                if not ok: continue
                val = lambda s: fill(s[1:-1], env) if s[0] == '"' else eval(s, G, env)
                A = val(an); O = [(val(x.rsplit('~', 1)[0].strip()), x.rsplit('~', 1)[1].strip()) for x in wr]
            except (ZeroDivisionError, ValueError, OverflowError): continue
            except Exception as ex: errs.append(f'{type(ex).__name__} {ex}: {r[:100]}'); return
            Z = [A] + [x[0] for x in O]
            if any(isinstance(z, (int, float)) and z != 0 and isinstance(y, (int, float)) and abs(z - y) < 0.03 * max(abs(z), abs(y)) for i, z in enumerate(Z) for y in Z[:i]): continue
            Q = fill(q, env)
            for x in re.findall(r'<([^<>]+)>', q):
                if not exact(eval(x, G, env)): errs.append('шартта дөңгелектелген сан <' + x + '>: ' + Q[:90])
            if len({str(z) for z in Z}) < 4 or Q in seen: continue
            pre = '' if all(isinstance(z, str) for z in Z) or exact(A) else '≈ '
            u = (' ' + un) if un and un not in '°%' else un
            sh = lambda z: z if isinstance(z, str) else pre + num(z, False) + u
            D = [sh(z) for z in Z]
            if len(set(D)) < 4: continue
            seen.add(Q); k += 1
            add(L, Q, D[0], [(d, fill(w[1], env)) for d, w in zip(D[1:], O)], e=fill(e, env, A), g=g, chk=False)
        if k < n and more: return False
        if k < n: errs.append(f'нұсқа аз ({k}/{n}): {r[:110]}')
    txt = [l.rstrip() for l in open(src, encoding='utf8')]; i = 0
    while i < len(txt):
        r = txt[i].strip(); i += 1
        if not r or r.startswith('//'): continue
        if r.startswith('##'): lv = r[2:].strip(); continue
        m = re.fullmatch(r'#(\d+)\s*(.*)', r)
        if m: top = info['topics'][int(m[1]) - 1]; ref = m[2] or ref; continue
        if r[0] == '@':
            B = []
            while i < len(txt) and txt[i].strip() and txt[i].strip()[0] not in '@#=': B.append(txt[i].strip()); i += 1
            fam(B) if r == '@fam' else st(r[3:].strip(), B); continue
        if r[0] == '=': calc(r); continue
        p = [x.strip() for x in r.split('|')]; e = p.pop()[2:].strip() if p[-1].startswith('e:') else None
        if len(p) != 5 or any(x.count('~') != 1 for x in p[2:]): errs.append('формат: ' + r[:90]); continue
        add(lv, p[0], p[1], [tuple(y.strip() for y in x.split('~')) for x in p[2:]], e)
    # формуладан шығатын жаңа типтер (fx.py), сосын ғана екінші нұсқалар: бір типтен ең көбі 2 сұрақ
    fsrc = os.path.join(os.path.dirname(src), os.path.basename(src).replace('w', 'f', 1)); CD = []
    if os.path.exists(fsrc):
        for fi, r in enumerate(l.strip() for l in open(fsrc, encoding='utf8') if l.strip() and l[0] == '%'):
            try: F = fx.parse(r)
            except Exception as ex: errs.append(f'fx: {ex}: {r[:90]}'); continue
            T = fx.make(F, rng, num, exact); rng.shuffle(T)
            for j, (lv_, g_, kd) in enumerate(T): CD.append([(1 if kd in 'et' else 0) * 10 + j + fi / 100, lv_, g_, F, newg(), 0])
    refs = {}
    for rr in (l.strip() for l in open(src, encoding='utf8')):
        m = re.fullmatch(r'#(\d+)\s*(.*)', rr)
        if m and m[2]: refs[int(m[1])] = m[2]
    def use(c, L):
        nonlocal top, ref
        for _ in range(8):
            z = c[2]()
            if z and not any(x['q'] == z[0] for l in rows.values() for x in l) and len({z[1], *[d for d, _ in z[2]]}) == 4: break
        else: c[5] = 9; return False
        top, ref = info['topics'][c[3]['top'] - 1], c[3]['ref'] or refs.get(c[3]['top'], ref); add(L, z[0], z[1], z[2], e=z[3], g=c[4], chk=False); c[5] += 1; c.append(L); return True
    CD.sort(key=lambda c: c[0]); NEED = (('A', 100), ('B', 60), ('C', 40))
    for L, rank in (('A', 0), ('C', 0), ('A', 1), ('B', 0), ('B', 1), ('C', 1), ('A', 2)):
        for c in CD:
            if len(rows[L]) < dict(NEED)[L] and not c[5] and len(c[1]) > rank and c[1][rank] == L: use(c, L)
    for L, need in NEED:                                # екінші нұсқа
        for c in CD:
            if len(rows[L]) < need and c[5] == 1 and c[-1] == L: use(c, L)
        for l, n, r, t0, r0, g in tpl:
            if l == L and len(rows[L]) < need and sum(x['g'] == g for x in rows[L]) < 2: top, ref = t0, r0; calc(r, g)
        rows[L].sort(key=lambda x: info['topics'].index(x['t']))
    if '-v' in sys.argv: print({L: len(rows[L]) for L in rows}, 'типтер:', len(CD), 'қолданылмаған:', sum(not c[5] for c in CD), '2 рет:', {L: sum(v == 2 for v in Counter(x['g'] for x in rows[L] if x['g']).values()) for L in rows})
    items = []
    for L, need in (('A', 100), ('B', 60), ('C', 40)):
        X = rows[L]
        if len(X) < need: errs.append(f'{L}: {len(X)}, кемі {need} керек')
        pos = [j % 4 for j in range(len(X))]; rng.shuffle(pos)
        for k, (x, a) in enumerate(zip(X, pos), 1):
            z = list(zip(x['o'], x['n'])); rng.shuffle(z); o = [y[0] for y in z]; n = [y[1] for y in z]; o.insert(a, x['c']); n.insert(a, '')
            it = {'id': f'P{week:02d}-{L}-{k:03d}', 'l': L, 't': x['t'], 'q': x['q'][:1].upper() + x['q'][1:], 'o': o, 'a': a, 'n': n, 's': x['s']}
            if x['e']: it['e'] = x['e']
            if x['g']: it['g'] = x['g']
            for z in [it['q'], *o, *n, it.get('e', '')]:
                pl = re.sub(r'\$[^$]*\$', ' ', z)
                if z.count('$') % 2: errs.append('$ тақ: ' + z[:80])
                if re.search(r'[а-яәіңғүұқөһ][a-z]|[a-z][а-яәіңғүұқөһ]|\\', pl) or '<' in pl and '>' in pl: errs.append('латын/кирилл аралас: ' + z[:90])
            items.append(it)
    c = Counter(i['q'] + '|' + i['o'][i['a']] for i in items); errs += ['қайталанды: ' + k[:80] for k, v in c.items() if v > 1]
    tc = Counter(i['t'] for i in items); errs += ['сұрақ жоқ тақырып: ' + t for t in info['topics'] if t not in tc]
    cnt = {L: len(rows[L]) for L in 'ABC'}
    for x in errs: print(f'ҚАТЕ[{week}]', x)
    print(week, cnt, sum(cnt.values()), dict(tc) if errs else '')
    if errs or not write: return False
    open(os.path.join(root, 'data', 'phys', f'p{week:02d}.js'), 'w', encoding='utf8').write(f'window.QBANK=window.QBANK||{{}};QBANK["p{week}"]=' + json.dumps({'week': week, 'items': items}, ensure_ascii=False, separators=(',', ':')) + ';\n')
    info['cnt'] = cnt; info.pop('soon', None)
    open(wp, 'w', encoding='utf8').write('window.PWEEKS=' + json.dumps(W, ensure_ascii=False) + ';\n'); return True
if __name__ == '__main__': sys.exit(0 if build(int(sys.argv[1]), sys.argv[2]) else 1)
