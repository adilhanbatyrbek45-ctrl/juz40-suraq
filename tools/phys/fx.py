"""Формуладан түрлі ТИПТЕГІ сұрақтар: әр белгісізді табу, бір/екі шама өзгергенде қатынас, кері сұрақ.
Жол:  %тақырып [§] контекст|y=0.5*m*v^2|y=tex:атауы:бірлік*1e-3|m:масса:кг:2,3,5|@g:еркін түсу үдеуі:м/с²:10|?шарт
Алдындағы белгі: ! – тура сұралмайды (бұрын үлгісі бар), ~ – қатынас сұралмайды, @ – тұрақты."""
import re, math
from fractions import Fraction as Fr
num = None              # build.py береді
cap = lambda s: s[:1].upper() + s[1:]
H = Fr(1, 2)
men = lambda w: w + (' пен' if w[-1] in 'пткқсшщфхцчбвгғд' else ' бен' if w[-1] in 'зж' else ' мен')
def parse(r):
    p = [x.strip() for x in r[1:].split('|')]; m = re.match(r'(\d+)\s*(?:\[(.*?)\]\s*)?(.*)', p[0])
    top, ref, ctx = int(m[1]), m[2], m[3]; y, ex = p[1].split('=', 1); P = {}; c = Fr(1); cp = {}
    for op, t, pw in re.findall(r'([*/]?)([A-Za-z]\w*|[\d.]+)(?:\^(\d*\.?\d+))?', ex.replace(' ', '')):
        q = Fr(pw or 1) * (-1 if op == '/' else 1)
        if re.match(r'[\d.]', t): c *= Fr(t) ** int(q) if q.denominator == 1 else 1; assert q.denominator == 1
        else: P[t] = P.get(t, 0) + q
    V = {}; cond = []
    for x in p[2:]:
        if x[0] == '?': cond.append(x[1:]); continue
        fl = ''
        while x[0] in '!~@': fl += x[0]; x = x[1:]
        f = x.split(':'); s, _, tx = f[0].partition('='); u, _, sc = f[2].partition('*')
        V[s] = dict(s=s, tex=tx or s, nm=f[1], u=u, sc=float(sc or 1), vals=[float(z) for z in f[3].split(',')] if len(f) > 3 else None, fl=fl)
    if 'pi' in P: V['pi'] = dict(s='pi', tex=r'\pi', nm='π', u='', sc=1.0, vals=[3.14], fl='@~')
    assert set(P) <= set(V) and y in V, r[:80]
    return dict(top=top, ref=ref, ctx=ctx, y=y, P=P, c=c, V=V, cond=cond)
def solve(F, t):                     # t = c^cp * Π x^q
    if t == F['y']: return dict(F['P']), Fr(1)
    pj = F['P'][t]; Q = {F['y']: 1 / pj}
    for k, v in F['P'].items():
        if k != t: Q[k] = -v / pj
    return Q, -1 / pj
def tex(F, Q, cp, val=None, num=None):
    out = {(a, b): [] for a in 'oi' for b in 'nd'}; c = F['c']
    def put(t, q, par=False):
        w = 'o' if q.denominator == 1 else 'i'; q = q if w == 'o' else q * 2; d = 'n' if q > 0 else 'd'; q = abs(q)
        out[w, d].append((t if q == 1 else ('(%s)' % t if par else t) + ('^%s' % q)))
    if c != 1:
        w = 'o' if cp.denominator == 1 else 'i'; k = c ** int(cp if w == 'o' else cp * 2)
        for d, z in (('n', k.numerator), ('d', k.denominator)):
            if z != 1: out[w, d].append(('%d' % z) if val is None else num(float(z), True))
    for k, q in Q.items():
        if not q: continue
        if val is None: put(F['V'][k]['tex'], q)
        else:
            v = F['V'][k]; n = round(math.log10(v['sc'])); t = num(val[k], True) + (r'\cdot10^{%d}' % n if n else ''); put(t, q, bool(n) or 'cdot' in t)
    J = r'\cdot ' if val is not None else ''; 
    def fr(w):
        n, d = out[w, 'n'], out[w, 'd']
        if val is None: jn = lambda a: ' '.join(a)
        else: jn = lambda a: r'\cdot'.join(a)
        return (r'\frac{%s}{%s}' % (jn(n) or '1', jn(d))) if d else jn(n)
    o, i = fr('o'), fr('i')
    return (o + (r'\cdot' if o and val is not None else '') + r'\sqrt{%s}' % i) if i else (o or '1')
def ev(F, Q, cp, val):
    r = float(F['c']) ** float(cp)
    for k, q in Q.items(): r *= (val[k] * F['V'][k]['sc']) ** float(q)
    return r
def make(F, rng, num, exact):
    """-> [(деңгейлер, тип, генератор)]; генератор() -> (сұрақ, дұрысы, [(қате, себеп)], шешуі)"""
    V, y, P = F['V'], F['y'], F['P']; var = [k for k in V if '@' not in V[k]['fl']]; cst = [k for k in V if '@' in V[k]['fl']]; res = []
    ctx = F['ctx'] + ': ' if F['ctx'] else ''; main = '$%s=%s$' % (V[y]['tex'], tex(F, P, Fr(1)))
    def direct(t):
        Q, cp = solve(F, t); others = [k for k in var if k != t]
        def g():
            best = None
            for _ in range(300):
                val = {k: rng.choice(V[k]['vals']) for k in V if V[k]['vals']}
                env = {k: val[k] * 1 for k in val}
                yv = ev(F, P, Fr(1), val) / V[y]['sc']; yv = float('%.10g' % yv); val[y] = yv; env[y] = yv
                if not all(eval(c, {}, env) for c in F['cond']): continue
                if not (t == y or exact(yv)): continue
                sc = len(('%.6g' % yv).strip('0.')) + (0 if exact(yv) else 5)
                if best is None or sc < best[0]: best = (sc, val)
                if sc <= 2: break
            if not best: return None
            val = best[1]; T = val[t]; ok = exact(T); D = []
            def d(x, why):
                if x and math.isfinite(x) and 1/300 < abs(x / T) < 300 and all(abs(x - z) > .03 * max(abs(x), abs(z)) for z in [T] + [z for z, _ in D]): D.append((float('%.10g' % x), why))
            Qv = {k: q for k, q in Q.items() if k in var}
            for k in rng.sample(list(Qv), len(Qv)):
                q = Qv[k]; n = V[k]['nm']; v = val[k]
                if abs(q) == 1: d(T * v ** (-2 * float(q)), (f'Бөлудің орнына көбейтілген: {n}' if q < 0 else f'Көбейтудің орнына бөлінген: {n}'))
                elif abs(q) == 2: d(T * v ** (-float(q) / 2), f'Квадрат ескерілмеген: {n}')
            if any(q.denominator == 2 for q in Q.values()): D[:0] = []; d(T * T, 'Квадрат түбір алынбаған')
            if F['c'] != 1:
                k = F['c'] ** 1; d(T / float(F['c']) ** float(cp), '$%s$ коэффициенті ескерілмеген' % (r'\frac{%d}{%d}' % (k.numerator, k.denominator) if k.denominator != 1 else k.numerator))
            for k in cst:
                if Q.get(k): d(T / val[k] ** float(Q[k]), '$%s$ ескерілмеген' % V[k]['tex'])
            rng.shuffle(D)
            for x, w in ((T / 2, '2-ге артық бөлінген'), (T * 2, '2-ге артық көбейтілген'), (T * 4, '4-ке артық көбейтілген')):
                if len(D) < 3: d(x, w)
            if len(D) < 3: return None
            D = D[:3]; pre = '' if ok else '≈ '; u = V[t]['u']; u = u if u in ('', '°', '%') else ' ' + u
            giv = '; '.join(f"{V[k]['nm']} – {num(val[k], False)}{'' if V[k]['u'] in ('', '%', '°') else ' '}{V[k]['u']}" for k in others)
            cs = [k for k in cst if Q.get(k) and k != 'pi']; pi = ['π = 3,14'] if 'pi' in Q else []
            cc = ', '.join([f"${V[k]['tex']}$ = {num(val[k], False)} {V[k]['u']}".strip() for k in cs] + pi)
            q = f"{cap(ctx + giv)}. {cap(V[t]['nm'])} неге тең?" + (f' ({cc})' if cc else '')
            n = round(math.log10(V[t]['sc'])); sub = tex(F, Q, cp, val, num); expr = tex(F, Q, cp); a = num(T, True)
            e = (main + ', ' if t != y else '') + f"${V[t]['tex']}={expr}{'=' + sub if sub != a else ''}{'=' if ok else chr(92) + 'approx '}{a}${u}" + (f" (1 {V[t]['u']} = $10^{{{n}}}$ ХБЖ бірлігі)" if n else '')
            return q, pre + num(T, False) + u, [(pre + num(x, False) + u, w) for x, w in D], e
        hard = sum(abs(q) != 1 for k, q in Q.items() if k in var) + max(0, len(others) - 2) + (0 if len(cst) < 2 else 1)
        return ('AB' if hard == 0 else 'BCA' if hard == 1 else 'CB'), g
    root_ok = lambda t: t == y or all(q.denominator <= 2 for q in solve(F, t)[0].values())
    for t in var:
        if t != y and t in P and not root_ok(t): continue
        if '!' not in V[t]['fl'] and (t == y or t in P): res.append((*direct(t), 'd' + t))
    R = [k for k in var if k in P and abs(P[k]) in (1, 2, H, 3) and '~' not in V[k]['fl'] and k != y]
    fmt = lambda f: 'өзгермейді' if abs(f - 1) < 1e-9 else f"{num(float('%.6g' % f), False)} есе артады" if f > 1 else f"{num(float('%.6g' % (1 / f)), False)} есе кемиді"
    fT = lambda up, k, p: (lambda b: (r'\sqrt{%s}' % b if abs(p) == H else b if abs(p) == 1 else (b if up == (p > 0) else r'\left(%s\right)' % b) + '^{%s}' % abs(p)))(str(k) if up == (p > 0) else r'\frac{1}{%d}' % k)
    ch = lambda p: rng.choice([4, 9, 16, 25] if p.denominator == 2 else [2, 3, 4, 5] if abs(p) == 1 else [2, 3, 4] if abs(p) == 2 else [2, 3])
    def uniq(f, L):
        D = []
        for x, w in L:
            if all(abs(x - z) > .02 * max(x, z) for z in [f] + [z for z, _ in D]): D.append((x, w))
        return D[:3] if len(D) >= 3 else None
    def one(x):
        p = P[x]
        def g():
            k = ch(p); up = rng.random() < .7; X, Y = V[x]['nm'], V[y]['nm']; k1 = k if up else 1 / k; f = k1 ** float(p); dr = 'артса' if up else 'кемісе'
            pr = 'тура' if p > 0 else 'кері'
            if rng.random() < .35 and '~' not in V[y]['fl']:            # кері сұрақ
                K = k if abs(p) == 1 else (int(math.sqrt(k)) if p.denominator == 2 else k ** int(abs(p))); f = (K if up else 1 / K) ** (1 / float(p))
                L = uniq(f, [(1 / f, 'Тәуелділік бағыты қате алынған')] + ([(K if f > 1 else 1 / K, 'Дәреже ескерілмеген')] if abs(p) != 1 else []) + [(f * f, 'Нәтиже артық квадратталған'), (2 * f if f > 1 else f / 2, '2 есе артық алынған'), (1.0, f'{cap(Y)} бұл шамаға тәуелді')])
                if not L: return None
                c = lambda z: fmt(z).replace('артады', 'артуы керек').replace('кемиді', 'кемуі керек').replace('өзгермейді', 'өзгермеуі керек')
                return cap(f"{ctx}{Y} {num(float(K), False)} есе {'артуы' if up else 'кемуі'} үшін {X} қалай өзгеруі керек (қалған шамалар тұрақты)?"), c(f), [(c(a), b) for a, b in L], f"{main} бойынша {X}: {fmt(f)}"
            L = uniq(f, [(1 / f, f'Тәуелділік бағыты қате, дұрысы – {pr}')] + ([(k1 if p > 0 else 1 / k1, 'Дәреже ескерілмеген')] if abs(p) != 1 else [(f * f, 'Артық квадратталған')]) + [(1.0, f'{cap(Y)} бұл шамаға тәуелді'), (2 * f if f > 1 else f / 2, '2 есе артық алынған')])
            if not L: return None
            return cap(f"{ctx}{X} {k} есе {dr}, {Y} қалай өзгереді (қалған шамалар тұрақты)?"), fmt(f), [(fmt(a), b) for a, b in L], f"{main} бойынша өзгеріс ${fT(up, k, p)}$: {fmt(f)}"
        return ('BA' if abs(p) == 1 else 'BC'), g
    for x in R: res.append((*one(x), 'r' + x))
    def expr(t):                                                   # формуладан белгісізді өрнектеу
        Q, cp = solve(F, t)
        def g():
            C = [({k: -q for k, q in Q.items()}, -cp, 'Бөлшек төңкерілген')]
            for k, q in Q.items():
                if k != 'pi': C.append((dict(Q, **{k: -q}), cp, f"${V[k]['tex']}$ бөлшектің қате жағына қойылған"))
                if q.denominator == 2 or abs(q) == 2: C.append((dict(Q, **{k: q * 2 if q.denominator == 2 else q / 2}), cp, f"${V[k]['tex']}$ дәрежесі қате"))
            if F['c'] != 1: C.append((Q, -cp, 'Сан коэффициенті қате жаққа қойылған'))
            a = f"${V[t]['tex']}={tex(F, Q, cp)}$"; D = []
            for q, c, w in rng.sample(C, len(C)):
                z = f"${V[t]['tex']}={tex(F, q, c)}$"
                if z != a and z not in [x for x, _ in D]: D.append((z, w))
            if len(D) < 3: return None
            return cap(f"{ctx}{main} формуласынан ${V[t]['tex']}$ шамасын өрнектеңіз"), a, D[:3], f"{main} теңдігінен {V[t]['nm']}: {a}"
        return 'AB', g
    E = [k for k in var if k in P and root_ok(k)]
    if len(P) - ('pi' in P) >= 2 and E: res.append((*expr(rng.choice(E)), 'e'))
    TY = {(1, 1): 'тура пропорционал', (-1, 1): 'кері пропорционал', (1, 2): 'соңғысының квадратына тура пропорционал', (-1, 2): 'соңғысының квадратына кері пропорционал', (1, .5): 'соңғысының квадрат түбіріне тура пропорционал', (-1, .5): 'соңғысының квадрат түбіріне кері пропорционал'}
    def kind(x):
        k0 = (1 if P[x] > 0 else -1, float(abs(P[x])))
        def g():
            o = [k for k in ((-k0[0], k0[1]), (k0[0], 2 if k0[1] != 2 else 1), (-k0[0], 2 if k0[1] != 2 else 1), (k0[0], .5 if k0[1] != .5 else 1)) if k != k0]
            why = lambda k: 'Тәуелділік бағыты кері алынған' if k == (-k0[0], k0[1]) else 'Дәреже қате алынған' if k[0] == k0[0] else 'Бағыты да, дәрежесі де қате'
            return cap(f"{ctx}{men(V[y]['nm'])} {V[x]['nm']} арасындағы тәуелділік қандай (қалған шамалар тұрақты)?"), TY[k0], [(TY[k], why(k)) for k in o[:1] + rng.sample(o[1:], 2)], f"{main} формуласынан көрінеді"
        return 'AB', g
    if R and all(abs(P[x]) in (1, 2, H) for x in R): res.append((*kind(rng.choice(R)), 't'))
    for i, x in enumerate(R):
        for z in R[i + 1:]:
            def g(x=x, z=z):
                for _ in range(60):
                    a, b, ua, ub = ch(P[x]), ch(P[z]), rng.random() < .6, rng.random() < .6; fa, fb = (a if ua else 1 / a) ** float(P[x]), (b if ub else 1 / b) ** float(P[z]); f = fa * fb
                    if a == b or not exact(float('%.10g' % max(f, 1 / f))) or len('%.6g' % max(f, 1 / f)) > 5: continue
                    A = V[x]['nm']; B = V[z]['nm']
                    L = uniq(f, [(fa / fb, f'Бағыты қате алынған: {B}'), (fb / fa, f'Бағыты қате алынған: {A}'), (1 / f, 'Қатынас төңкерілген')] + [(fa, f'Ескерілмеген: {B}'), (fb, f'Ескерілмеген: {A}')])
                    if not L or any(len('%.6g' % max(q, 1 / q)) > 5 for q, _ in L): continue
                    s = lambda n, k, u: f"{n} {k} есе {'арт' if u else 'кемі'}"
                    return cap(f"{ctx}{s(A, a, ua)}{'ып' if ua else 'п'}, {s(B, b, ub)}{'са' if ub else 'се'}, {V[y]['nm']} қалай өзгереді?"), fmt(f), [(fmt(q), w) for q, w in L], f"{main} бойынша өзгеріс ${fT(ua, a, P[x])}\\cdot{fT(ub, b, P[z])}$: {fmt(f)}"
            res.append(('CB', g, 'q' + x + z))
    return res
