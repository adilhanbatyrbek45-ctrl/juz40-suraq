"""Геометрия · 7-апта: Вектор · Аналитикалық геометрия элементтері (түзудің канондық, параметрлік теңдеуі, жазықтықтың теңдеуі) — Рустюмова X.2 үлгілері"""
from gbase import *
TOPICS = ['Жазықтықтағы векторлар', 'Кеңістіктегі векторлар', 'Түзудің канондық және параметрлік теңдеуі', 'Жазықтықтың теңдеуі']
TV, TS, TL, TP = TOPICS
F_V = r'\vec a\cdot\vec b=x_1x_2+y_1y_2=|\vec a||\vec b|\cos\varphi,\ |\vec a|=\sqrt{x^2+y^2}'
F_S = r'|\vec a|=\sqrt{x^2+y^2+z^2},\ \cos\varphi=\dfrac{\vec a\cdot\vec b}{|\vec a||\vec b|}'
F_L = r'\dfrac{x-x_0}{l}=\dfrac{y-y_0}{m}=\dfrac{z-z_0}{n};\ x=x_0+lt,\ y=y_0+mt,\ z=z_0+nt'
F_P = r'Ax+By+Cz+D=0,\ \vec n(A;B;C),\ d=\dfrac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}'
def d(x): return f'{x}^\\circ'
def fs(v):
    v = sp.nsimplify(v)
    if v.is_Integer: return str(v)
    if v.q in (2, 4, 5, 10): return dec(float(v))
    return L(v)
def vc(*c): return '(' + ';\\ '.join(fs(x) for x in c) + ')'
NICE3 = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (2, 10, 11, 15), (3, 4, 12, 13), (2, 2, 1, 3), (8, 4, 1, 9), (6, 2, 3, 7), (2, 5, 14, 15)]
def ang_of(a, b):
    c = sp.nsimplify(sum(x * y for x, y in zip(a, b)) / (sp.sqrt(sum(x * x for x in a)) * sp.sqrt(sum(x * x for x in b))))
    for g in (0, 30, 45, 60, 90, 120, 135, 150, 180):
        if sp.simplify(c - COS(g)) == 0: return g
    return None
def rnd3(r):
    a, b, c, n = r.choice(NICE3); v = [a, b, c]; r.shuffle(v)
    return [x * r.choice([1, -1]) for x in v], n
def sgn(v, s='x', first=False):
    v = sp.nsimplify(v)
    if v == 0: return ''
    return ('-' if v < 0 else ('' if first else '+')) + ('' if abs(v) == 1 and s else fs(abs(v))) + s
def plane(A, B, C, D):
    if A < 0 or (A == 0 and (B < 0 or (B == 0 and C < 0))): A, B, C, D = -A, -B, -C, -D
    s = sgn(A, 'x', True) + sgn(B, 'y', A == 0) + sgn(C, 'z', A == 0 and B == 0) + sgn(D, '', False)
    return s + '=0'
def canon(p, v):
    parts = []
    for var, x0, l in zip('xyz', p, v):
        num = var if x0 == 0 else f'{var}{"-" if x0 > 0 else "+"}{abs(x0)}'
        parts.append(f'\\dfrac{{{num}}}{{{l}}}')
    return '='.join(parts)

# ====================== ЖАЗЫҚТЫҚТАҒЫ ВЕКТОРЛАР ======================
@T('A', 2)
def v_coords(r):
    A = (r.randint(-9, 9), r.randint(-9, 9)); B = (r.randint(-9, 9), r.randint(-9, 9))
    if A == B: raise Skip
    q = f'$A{vc(*A)}$ және $B{vc(*B)}$ нүктелері берілген. $\\overrightarrow{{AB}}$ векторының координаталарын табыңыз.'
    res = (B[0] - A[0], B[1] - A[1])
    return txt('A', TV, q, f'${vc(*res)}$', [(f'${vc(-res[0], -res[1])}$', 'Басынан ұшы азайтылған (BA векторы)'), (f'${vc(A[0] + B[0], A[1] + B[1])}$', 'Координаталар қосылған'), (f'${vc(res[1], res[0])}$' if res[0] != res[1] else f'${vc(res[0] + 1, res[1])}$', 'x пен y ауыстырылған')],
               f'$\\overrightarrow{{AB}}=(x_B-x_A;\\ y_B-y_A)={vc(*res)}$.', F_V)
@T('A', 2)
def v_len(r):
    a, b, c = r.choice(PT[:8]); x, y = r.choice([a, -a]), r.choice([b, -b])
    if r.random() < .5: x, y = y, x
    q = f'$\\vec a{vc(x, y)}$ векторының ұзындығын табыңыз.'
    return mk('A', TV, q, c, [(abs(x) + abs(y), 'Модульдер қосылған'), (c * c, 'Түбір алынбаған'), (sp.sqrt(abs(x * x - y * y)) if x * x != y * y else c + 1, 'Квадраттар азайтылған'), (abs(x + y) or c + 2, 'Координаталар қосылған')], f'$|\\vec a|=\\sqrt{{{x}^2+{y}^2}}={c}$.', F_V)
@T('A', 2)
def v_lin(r):
    a = (r.randint(-6, 6), r.randint(-6, 6)); b = (r.randint(-6, 6), r.randint(-6, 6)); k, m = r.choice([2, 3, -2]), r.choice([1, -1, 2, -3])
    res = (k * a[0] + m * b[0], k * a[1] + m * b[1])
    def lc(kk, mm):
        return f'{kk}\\vec a' + (f'+\\vec b' if mm == 1 else f'-\\vec b' if mm == -1 else f'{"+" if mm > 0 else "-"}{abs(mm)}\\vec b')
    q = f'$\\vec a{vc(*a)}$, $\\vec b{vc(*b)}$. ${lc(k, m)}$ векторының координаталарын табыңыз.'
    W = [(f'${vc(k * a[0] - m * b[0], k * a[1] - m * b[1])}$', 'b-ның таңбасы қате'), (f'${vc(a[0] + m * b[0], a[1] + m * b[1])}$', 'a векторы санға көбейтілмеген'), (f'${vc(k * a[0] + b[0], k * a[1] + b[1])}$', 'b векторы санға көбейтілмеген')]
    W = [w for w in W if w[0] != f'${vc(*res)}$']
    if len(W) < 3: raise Skip
    return txt('A', TV, q, f'${vc(*res)}$', W, f'${lc(k, m)}=({k}\\cdot{a[0]}+({m})\\cdot{b[0]};\\ {k}\\cdot{a[1]}+({m})\\cdot{b[1]})={vc(*res)}$.', F_V)
@T('A', 2)
def v_dot(r):
    a = (r.randint(-8, 8), r.randint(-8, 8)); b = (r.randint(-8, 8), r.randint(-8, 8)); s = a[0] * b[0] + a[1] * b[1]
    q = f'$\\vec a{vc(*a)}$ және $\\vec b{vc(*b)}$ векторларының скаляр көбейтіндісін табыңыз.'
    return mk('A', TV, q, s, [(a[0] * b[1] + a[1] * b[0], 'Координаталар айқастыра көбейтілген'), (a[0] * b[0] - a[1] * b[1], 'Қосудың орнына азайтылған'), (a[0] + b[0] + a[1] + b[1], 'Қосылған'), (-s if s else 1, 'Таңба қате')],
              f'$\\vec a\\cdot\\vec b={a[0]}\\cdot({b[0]})+{a[1]}\\cdot({b[1]})={s}$.', F_V, pos_only=False)
PAIRS2 = [((1, 0), (1, 1), 45), ((1, 0), (1, -1), 45), ((1, 1), (-1, 1), 90), ((1, 0), (-1, 1), 135), ((3, 4), (4, 3), None), ((1, 2), (2, -1), 90), ((2, 0), (1, 1), 45),
          ((1, 1), (0, 1), 45), ((1, 0), (1, 0), 0), ((1, 0), (-1, 0), 180), ((1, 1), (-1, -1), 180), ((3, 1), (1, 2), 45), ((2, 1), (-1, 3), 45), ((1, 3), (-3, 1), 90), ((1, 2), (-3, -1), 135), ((4, 2), (-1, 2), 90), ((1, 7), (5, 5), None)]
@T('B', 2)
def v_angle(r):
    a, b, _ = r.choice(PAIRS2)
    ka, kb = r.randint(1, 3), r.randint(1, 3); a = (a[0] * ka, a[1] * ka); b = (b[0] * kb, b[1] * kb)
    if r.random() < .5: a, b = (a[1], a[0]), (b[1], b[0])
    g = ang_of(a, b)
    if g is None: raise Skip
    q = f'$\\vec a{vc(*a)}$ және $\\vec b{vc(*b)}$ векторларының арасындағы бұрышты табыңыз.'
    alt = {0: [90, 180, 45], 45: [135, 90, 60], 90: [0, 45, 180], 135: [45, 120, 90], 180: [0, 90, 135]}[g]
    return mk('B', TV, q, g, [(alt[0], 'Таңба/косинус қате анықталған'), (alt[1], 'Есептеу қатесі'), (alt[2], 'Есептеу қатесі')],
              f'$\\cos\\varphi=\\dfrac{{\\vec a\\cdot\\vec b}}{{|\\vec a||\\vec b|}}=\\dfrac{{{a[0] * b[0] + a[1] * b[1]}}}{{{L(sp.sqrt(a[0] ** 2 + a[1] ** 2) * sp.sqrt(b[0] ** 2 + b[1] ** 2))}}}={L(COS(g))}\\Rightarrow\\varphi={d(g)}$.', F_V, fmt=D, pos_only=False)
@T('B', 2)
def v_perp_col(r):
    a = (r.choice([v for v in range(-6, 7) if v]), r.choice([v for v in range(-6, 7) if v])); kind = r.choice(['perp', 'col'])
    b2 = r.choice([v for v in range(-8, 9) if v])
    if kind == 'perp':
        m = Q(-a[1] * b2, a[0])
        q = f'$\\vec a{vc(*a)}$ және $\\vec b(m;\\ {b2})$ векторлары $m$-нің қандай мәнінде перпендикуляр болады?'
        return mk('B', TV, q, m, [(-m if m else 1, 'Таңба қате'), (Q(a[0] * b2, a[1]), 'Коллинеарлық шарты алынған'), (Q(a[0] * b2, -a[1]) if Q(a[0] * b2, -a[1]) != m else m + 1, 'Қате теңдеу'), (Q(a[1] * b2, a[0]) * 2 if m else 2, 'Есептеу қатесі')],
                  f'$\\vec a\\cdot\\vec b=0$: ${a[0]}m+{a[1]}\\cdot({b2})=0\\Rightarrow m={fs(m)}$.', F_V, pos_only=False)
    m = Q(a[0] * b2, a[1])
    q = f'$\\vec a{vc(*a)}$ және $\\vec b(m;\\ {b2})$ векторлары $m$-нің қандай мәнінде коллинеар болады?'
    return mk('B', TV, q, m, [(Q(-a[1] * b2, a[0]), 'Перпендикулярлық шарты алынған'), (-m if m else 1, 'Таңба қате'), (Q(a[1] * b2, a[0]) if Q(a[1] * b2, a[0]) != m else m + 1, 'Пропорция төңкерілген'), (m + 2, 'Есептеу қатесі')],
              f'$\\dfrac{{m}}{{{a[0]}}}=\\dfrac{{{b2}}}{{{a[1]}}}\\Rightarrow m={fs(m)}$.', F_V, pos_only=False)
@T('B', 2)
def v_sum_len(r):
    a, b = r.randint(1, 10), r.randint(1, 10); g = r.choice([60, 120, 90]); kind = r.choice(['+', '-'])
    v2 = a * a + b * b + (2 if kind == '+' else -2) * a * b * COS(g)
    q = f'$|\\vec a|={a}$, $|\\vec b|={b}$, $\\widehat{{(\\vec a,\\vec b)}}={d(g)}$. $|\\vec a{kind}\\vec b|$ табыңыз.'
    other = a * a + b * b + (-2 if kind == '+' else 2) * a * b * COS(g)
    return mk('B', TV, q, sp.sqrt(v2), [(sp.sqrt(other) if other != v2 else a + b, 'Таңба қате'), (a + b if kind == '+' else abs(a - b) or a, 'Ұзындықтар тікелей қосылған/азайтылған'), (v2, 'Түбір алынбаған'), (sp.sqrt(a * a + b * b) if g != 90 else a + b, 'Бұрыш ескерілмеген')],
              f'$|\\vec a{kind}\\vec b|^2=a^2+b^2{kind}2ab\\cos{g}^\\circ={L(v2)}$, $|\\vec a{kind}\\vec b|={L(sp.sqrt(v2))}$.', r'|\vec a\pm\vec b|^2=a^2+b^2\pm2ab\cos\varphi')
@T('B')
def v_dot_len(r):
    a, b = r.randint(1, 12), r.randint(1, 12); g = r.choice([30, 45, 60, 90, 120, 135, 150])
    s = nz(a * b * COS(g))
    q = f'$|\\vec a|={a}$, $|\\vec b|={b}$, олардың арасындағы бұрыш ${d(g)}$. $\\vec a\\cdot\\vec b$ табыңыз.'
    return mk('B', TV, q, s, [(nz(a * b * SIN(g)) if g != 90 else a * b, 'Косинус орнына синус'), (a * b, 'cos ескерілмеген') if g != 90 else (a + b, 'Қосылған'), (-s if s else 1, 'Таңба қате'), (Q(a * b, 2), 'Тағы 2-ге бөлінген')],
              f'$\\vec a\\cdot\\vec b=|\\vec a||\\vec b|\\cos\\varphi={a}\\cdot{b}\\cdot\\cos{g}^\\circ={L(s)}$.', F_V, pos_only=False)
@T('C', 2)
def v_decomp(r):
    a = (r.randint(-5, 5), r.randint(-5, 5)); b = (r.randint(-5, 5), r.randint(-5, 5))
    if a[0] * b[1] - a[1] * b[0] == 0: raise Skip
    x, y = r.choice([v for v in range(-4, 5) if v]), r.choice([v for v in range(-4, 5) if v]); c = (x * a[0] + y * b[0], x * a[1] + y * b[1])
    q = f'$\\vec a{vc(*a)}$, $\\vec b{vc(*b)}$, $\\vec c{vc(*c)}$. $\\vec c$ векторын $\\vec a$ және $\\vec b$ бойынша жіктеңіз.'
    def ex(p, q2): return f'$\\vec c={p}\\vec a{"+" if q2 > 0 else "-"}{abs(q2) if abs(q2) != 1 else ""}\\vec b$'.replace('=1\\vec', '=\\vec').replace('=-1\\vec', '=-\\vec')
    W = [(ex(y, x), 'Коэффициенттер ауыстырылған') if x != y else (ex(x, -y), 'Таңба қате'), (ex(-x, y), 'Бірінші коэффициенттің таңбасы қате'), (ex(x, -y), 'Екінші коэффициенттің таңбасы қате') if x != y else (ex(x + 1, y), 'Есептеу қатесі')]
    return txt('C', TV, q, ex(x, y), W, f'$\\vec c=x\\vec a+y\\vec b$: $\\begin{{cases}}{a[0]}x+({b[0]})y={c[0]}\\\\{a[1]}x+({b[1]})y={c[1]}\\end{{cases}}\\Rightarrow x={x},\\ y={y}$.', r'\vec c=x\vec a+y\vec b')
@T('C')
def v_cos(r):
    a = (r.randint(-6, 6), r.randint(-6, 6)); b = (r.randint(-6, 6), r.randint(-6, 6))
    na, nb = sp.sqrt(a[0] ** 2 + a[1] ** 2), sp.sqrt(b[0] ** 2 + b[1] ** 2)
    if na == 0 or nb == 0 or not (na * nb).is_Integer: raise Skip
    s = a[0] * b[0] + a[1] * b[1]; c = Q(s, int(na * nb))
    q = f'$\\vec a{vc(*a)}$ және $\\vec b{vc(*b)}$ векторларының арасындағы бұрыштың косинусын табыңыз.'
    return mk('C', TV, q, c, [(-c if c else Q(1, 2), 'Таңба қате'), (Q(s, int(na * nb) * 2) if s else Q(1, 3), '2-ге артық бөлінген'), (Q(a[0] * b[1] - a[1] * b[0], int(na * nb)) if a[0] * b[1] - a[1] * b[0] != s else c + 1, 'Синус (айқас көбейтінді) алынған'), (s, 'Ұзындықтарға бөлінбеген')],
              f'$\\cos\\varphi=\\dfrac{{{s}}}{{{L(na)}\\cdot{L(nb)}}}={L(c)}$.', F_V, pos_only=False)
@T('C')
def v_proj(r):
    a = (r.randint(-6, 6), r.randint(-6, 6)); b0, b1, nb = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (6, 8, 10), (1, 0, 1), (0, 2, 2)])
    b = (b0 * r.choice([1, -1]), b1 * r.choice([1, -1]))
    s = a[0] * b[0] + a[1] * b[1]; pr = Q(s, nb)
    q = f'$\\vec a{vc(*a)}$ векторының $\\vec b{vc(*b)}$ векторы бағытындағы проекциясын табыңыз.'
    return mk('C', TV, q, pr, [(s, '|b|-ға бөлінбеген'), (Q(s, nb * nb), '|b|² бөлінген'), (-pr if pr else 1, 'Таңба қате'), (Q(s, int(sp.sqrt(a[0] ** 2 + a[1] ** 2))) if (a[0] ** 2 + a[1] ** 2) > 0 and sp.sqrt(a[0] ** 2 + a[1] ** 2).is_Integer and Q(s, int(sp.sqrt(a[0] ** 2 + a[1] ** 2))) != pr else pr + 1, '|a|-ға бөлінген')],
              f'$\\text{{пр}}_{{\\vec b}}\\vec a=\\dfrac{{\\vec a\\cdot\\vec b}}{{|\\vec b|}}=\\dfrac{{{s}}}{{{nb}}}={L(pr)}$.', r'\text{пр}_{\vec b}\vec a=\dfrac{\vec a\cdot\vec b}{|\vec b|}', pos_only=False)

# ====================== КЕҢІСТІКТЕГІ ВЕКТОРЛАР ======================
@T('A', 2)
def s_len(r):
    v, n = rnd3(r)
    q = f'$\\vec a{vc(*v)}$ векторының ұзындығын табыңыз.'
    return mk('A', TS, q, n, [(n * n, 'Түбір алынбаған'), (sum(abs(x) for x in v), 'Модульдер қосылған'), (sp.sqrt(v[0] ** 2 + v[1] ** 2), 'z ескерілмеген'), (abs(sum(v)) or n + 1, 'Координаталар қосылған')],
              f'$|\\vec a|=\\sqrt{{{v[0]}^2+{v[1]}^2+{v[2]}^2}}={n}$.', F_S)
@T('A', 2)
def s_ops(r):
    a = [r.randint(-6, 6) for _ in range(3)]; b = [r.randint(-6, 6) for _ in range(3)]; k = r.choice([2, 3, -2])
    kind = r.choice(['lin', 'dot', 'AB'])
    if kind == 'lin':
        res = [k * x - y for x, y in zip(a, b)]
        q = f'$\\vec a{vc(*a)}$, $\\vec b{vc(*b)}$. ${k}\\vec a-\\vec b$ векторының координаталарын табыңыз.'
        return txt('A', TS, q, f'${vc(*res)}$', [(f'${vc(*[k * x + y for x, y in zip(a, b)])}$', 'b-ның таңбасы қате'), (f'${vc(*[x - y for x, y in zip(a, b)])}$', 'a векторы санға көбейтілмеген'), (f'${vc(*[k * (x - y) for x, y in zip(a, b)])}$', 'b векторы да көбейтілген')],
                   f'$({k}\\cdot{a[0]}-({b[0]});\\ {k}\\cdot{a[1]}-({b[1]});\\ {k}\\cdot{a[2]}-({b[2]}))={vc(*res)}$.', F_S)
    if kind == 'dot':
        s = sum(x * y for x, y in zip(a, b))
        q = f'$\\vec a{vc(*a)}$ және $\\vec b{vc(*b)}$ векторларының скаляр көбейтіндісін табыңыз.'
        return mk('A', TS, q, s, [(-s if s else 1, 'Таңба қате'), (a[0] * b[0] + a[1] * b[1], 'z ескерілмеген') if a[2] * b[2] else (s + 2, 'Есептеу қатесі'), (sum(a) + sum(b), 'Қосылған'), (a[0] * b[1] + a[1] * b[2] + a[2] * b[0], 'Айқастыра көбейтілген')],
                  f'$\\vec a\\cdot\\vec b={a[0]}\\cdot({b[0]})+{a[1]}\\cdot({b[1]})+{a[2]}\\cdot({b[2]})={s}$.', F_S, pos_only=False)
    res = [y - x for x, y in zip(a, b)]
    if res == [0, 0, 0]: raise Skip
    q = f'$A{vc(*a)}$ және $B{vc(*b)}$ нүктелері берілген. $\\overrightarrow{{AB}}$ векторының координаталарын табыңыз.'
    return txt('A', TS, q, f'${vc(*res)}$', [(f'${vc(*[-x for x in res])}$', 'BA векторы'), (f'${vc(*[x + y for x, y in zip(a, b)])}$', 'Координаталар қосылған'), (f'${vc(*[Q(x + y, 2) for x, y in zip(a, b)])}$', 'Кесіндінің ортасы')],
               f'$\\overrightarrow{{AB}}=(x_B-x_A;\\ y_B-y_A;\\ z_B-z_A)={vc(*res)}$.', F_S)
@T('A')
def s_mid(r):
    a = [r.randint(-8, 8) for _ in range(3)]; b = [r.randint(-8, 8) for _ in range(3)]
    if a == b: raise Skip
    m = [Q(x + y, 2) for x, y in zip(a, b)]
    q = f'$A{vc(*a)}$ және $B{vc(*b)}$ нүктелері берілген. $AB$ кесіндісінің ортасының координаталарын табыңыз.'
    return txt('A', TS, q, f'${vc(*m)}$', [(f'${vc(*[x + y for x, y in zip(a, b)])}$', '2-ге бөлінбеген'), (f'${vc(*[Q(y - x, 2) for x, y in zip(a, b)])}$', 'Азайтылған'), (f'${vc(m[1], m[0], m[2])}$' if m[0] != m[1] else f'${vc(m[0], m[1], -m[2] if m[2] else 1)}$', 'Координаталар шатастырылған')],
               f'$M\\left(\\dfrac{{x_1+x_2}}2;\\dfrac{{y_1+y_2}}2;\\dfrac{{z_1+z_2}}2\\right)={vc(*m)}$.', F_S)
NICE3P = [((1, 0, 0), (1, 1, 0), 45), ((1, 1, 0), (0, 1, 1), 60), ((1, 0, 1), (0, 1, 1), 60), ((1, 1, 0), (-1, 0, 1), 120), ((1, 2, 2), (2, 1, -2), 90), ((1, 1, 1), (1, -2, 1), 90),
          ((1, 0, 0), (-1, 1, 0), 135), ((2, 1, 2), (1, 2, -2), 90), ((1, 1, 0), (1, 0, 1), 60), ((0, 1, 1), (0, -1, 0), 135), ((1, 2, 2), (-2, -1, 2), 90), ((1, -1, 0), (0, 1, -1), 120)]
@T('B', 2)
def s_angle(r):
    a, b, _ = r.choice(NICE3P); ka, kb = r.randint(1, 3), r.randint(1, 3)
    p = [0, 1, 2]; r.shuffle(p); a = [a[i] * ka for i in p]; b = [b[i] * kb for i in p]
    g = ang_of(a, b)
    if g not in (45, 60, 90, 120, 135): raise Skip
    q = f'$\\vec a{vc(*a)}$ және $\\vec b{vc(*b)}$ векторларының арасындағы бұрышты табыңыз.'
    alt = {45: [135, 60, 30], 60: [120, 30, 45], 90: [0, 45, 180], 120: [60, 150, 135], 135: [45, 120, 150]}[g]
    s = sum(x * y for x, y in zip(a, b))
    return mk('B', TS, q, g, [(alt[0], 'Косинус таңбасы қате'), (alt[1], 'sin мен cos шатастырылған'), (alt[2], 'Есептеу қатесі')],
              f'$\\cos\\varphi=\\dfrac{{{s}}}{{{L(sp.sqrt(sum(x * x for x in a)))}\\cdot{L(sp.sqrt(sum(x * x for x in b)))}}}={L(COS(g))}\\Rightarrow\\varphi={d(g)}$.', F_S, fmt=D, pos_only=False)
@T('B', 2)
def s_perp_m(r):
    a = [r.choice([v for v in range(-5, 6) if v]) for _ in range(3)]; b0, b2 = r.randint(-6, 6), r.randint(-6, 6)
    m = Q(-(a[0] * b0 + a[2] * b2), a[1])
    q = f'$\\vec a{vc(*a)}$ және $\\vec b({b0};\\ m;\\ {b2})$ векторлары $m$-нің қандай мәнінде перпендикуляр болады?'
    return mk('B', TS, q, m, [(-m if m else 1, 'Таңба қате'), (Q(-(a[0] * b0), a[1]) if Q(-(a[0] * b0), a[1]) != m else m + 2, 'z координатасы ескерілмеген'), (Q(a[0] * b0 + a[2] * b2, 1), 'a₂-ге бөлінбеген') if a[1] != 1 and a[1] != -1 else (m + 1, 'Есептеу қатесі'), (Q(a[1], 1) * m if a[1] not in (1, -1) else m - 2, 'Есептеу қатесі')],
              f'$\\vec a\\cdot\\vec b=0$: ${a[0]}\\cdot({b0})+{a[1]}m+{a[2]}\\cdot({b2})=0\\Rightarrow m={fs(m)}$.', F_S, pos_only=False)
@T('B')
def s_coord_len(r):
    v, n = rnd3(r); idx = r.randint(0, 2); nm = 'xyz'[idx]
    known = [f'{nm2}={v[i]}' for i, nm2 in enumerate('xyz') if i != idx]
    q = f'$\\vec a(x;\\ y;\\ z)$ векторының ұзындығы ${n}$, мұндағы ${known[0]}$, ${known[1]}$. ${nm}$-ті табыңыз.'
    val = abs(v[idx])
    return txt('B', TS, q, f'$\\pm{val}$', [(f'${val}$', 'Теріс мәні ескерілмеген'), (f'$\\pm{val * val}$', 'Түбір алынбаған'), (f'$\\pm{abs(n - abs(v[(idx + 1) % 3]) - abs(v[(idx + 2) % 3]))}$' if abs(n - abs(v[(idx + 1) % 3]) - abs(v[(idx + 2) % 3])) not in (val, 0) else f'$\\pm{val + 1}$', 'Квадраттау ескерілмеген')],
               f'${nm}^2={n}^2-{v[(idx + 1) % 3] ** 2}-{v[(idx + 2) % 3] ** 2}={val * val}\\Rightarrow {nm}=\\pm{val}$.', F_S)
@T('C')
def s_tri_angle(r):
    a, b, _ = r.choice(NICE3P); g = ang_of(a, b)
    if g not in (45, 60, 90, 120, 135): raise Skip
    B = [r.randint(-4, 4) for _ in range(3)]
    A = [x + y for x, y in zip(B, a)]; C = [x + y for x, y in zip(B, b)]
    q = f'$A{vc(*A)}$, $B{vc(*B)}$, $C{vc(*C)}$ нүктелері берілген. $ABC$ үшбұрышының $B$ төбесіндегі бұрышын табыңыз.'
    alt = {45: [135, 60, 30], 60: [120, 30, 45], 90: [0, 45, 180], 120: [60, 150, 135], 135: [45, 120, 150]}[g]
    return mk('C', TS, q, g, [(alt[0], 'Векторлардың бағыты қате алынған (BA орнына AB)'), (alt[1], 'Есептеу қатесі'), (alt[2] if alt[2] not in (0, 180) else 30, 'Есептеу қатесі')],
              f'$\\overrightarrow{{BA}}={vc(*a)}$, $\\overrightarrow{{BC}}={vc(*b)}$, $\\cos B={L(COS(g))}$, $\\angle B={d(g)}$.', F_S, fmt=D, pos_only=False)

# ====================== ТҮЗУДІҢ КАНОНДЫҚ / ПАРАМЕТРЛІК ТЕҢДЕУІ ======================
@T('A', 2)
def l_dir(r):
    p = [r.randint(-6, 6) for _ in range(3)]; v = [r.choice([v for v in range(-5, 6) if v]) for _ in range(3)]
    if r.random() < .5:
        q = f'$\\dfrac{{x{"-" if p[0] > 0 else "+"}{abs(p[0])}}}{{{v[0]}}}=\\dfrac{{y{"-" if p[1] > 0 else "+"}{abs(p[1])}}}{{{v[1]}}}=\\dfrac{{z{"-" if p[2] > 0 else "+"}{abs(p[2])}}}{{{v[2]}}}$ түзуінің бағыттаушы векторын көрсетіңіз.'
    else:
        q = f'$x={p[0]}{"+" if v[0] > 0 else "-"}{abs(v[0])}t,\\ y={p[1]}{"+" if v[1] > 0 else "-"}{abs(v[1])}t,\\ z={p[2]}{"+" if v[2] > 0 else "-"}{abs(v[2])}t$ түзуінің бағыттаушы векторын көрсетіңіз.'
    W = [(f'${vc(*p)}$', 'Түзудегі нүкте алынған'), (f'${vc(*[-x for x in p])}$', 'Нүкте таңбасы өзгертіліп алынған'), (f'${vc(v[1], v[0], v[2])}$' if v[0] != v[1] else f'${vc(-v[0], v[1], v[2])}$', 'Координаталар ауыстырылған')]
    W = [w for w in W if w[0] != f'${vc(*v)}$']
    if len(W) < 3: raise Skip
    return txt('A', TL, q, f'${vc(*v)}$', W, 'Бөлімдердегі (немесе t-ның алдындағы) сандар — бағыттаушы вектордың координаталары.', F_L)
@T('A', 2)
def l_point_t(r):
    p = [r.randint(-6, 6) for _ in range(3)]; v = [r.choice([v for v in range(-4, 5) if v]) for _ in range(3)]; t = r.choice([v for v in range(-3, 4) if v])
    res = [x + t * y for x, y in zip(p, v)]
    q = f'$x={p[0]}{"+" if v[0] > 0 else "-"}{abs(v[0])}t,\\ y={p[1]}{"+" if v[1] > 0 else "-"}{abs(v[1])}t,\\ z={p[2]}{"+" if v[2] > 0 else "-"}{abs(v[2])}t$ түзуінің $t={t}$ мәніне сәйкес нүктесін табыңыз.'
    return txt('A', TL, q, f'${vc(*res)}$', [(f'${vc(*[x - t * y for x, y in zip(p, v)])}$', 't таңбасы қате'), (f'${vc(*[t * y for y in v])}$', 'Бастапқы нүкте қосылмаған'), (f'${vc(*[x + y for x, y in zip(p, v)])}$' if t != 1 else f'${vc(*[x + 2 * y for x, y in zip(p, v)])}$', 't = 1 деп алынған')],
               f'$t={t}$ қоямыз: ${vc(*res)}$.', F_L)
@T('B', 2)
def l_two_pts(r):
    A = [r.randint(-5, 5) for _ in range(3)]; v = [r.choice([v for v in range(-4, 5) if v]) for _ in range(3)]; B = [x + y for x, y in zip(A, v)]
    q = f'$A{vc(*A)}$ және $B{vc(*B)}$ нүктелері арқылы өтетін түзудің канондық теңдеуін көрсетіңіз.'
    W = [(f'${canon(A, [x + y for x, y in zip(A, B)])}$', 'Бағыт ретінде координаталар қосындысы алынған'), (f'${canon([-x for x in A], v)}$', 'Нүкте координаталарының таңбасы қате'), (f'${canon(A, B)}$', 'Бағыт ретінде B нүктесі алынған')]
    W = [w for w in W if w[0] != f'${canon(A, v)}$']
    if len(W) < 3: raise Skip
    return txt('B', TL, q, f'${canon(A, v)}$', W, f'Бағыттаушы вектор $\\overrightarrow{{AB}}={vc(*v)}$, нүкте $A$: ${canon(A, v)}$.', F_L)
@T('B', 2)
def l_rel(r):
    v = [r.choice([v for v in range(-4, 5) if v]) for _ in range(3)]; kind = r.choice(['par', 'perp', 'none'])
    if kind == 'par':
        k = r.choice([2, -2, 3, -1]); w = [k * x for x in v]
    elif kind == 'perp':
        w = [v[1], -v[0], 0] if r.random() < .5 else [0, v[2], -v[1]]
    else:
        w = [v[0] + 1, v[1], v[2] - 1]
        if sum(x * y for x, y in zip(v, w)) == 0 or any(abs(Q(a, b)) == abs(Q(v[0], w[0])) for a, b in [(v[1], w[1])] if b): raise Skip
    p1 = [r.randint(-5, 5) for _ in range(3)]; p2 = [r.randint(-5, 5) for _ in range(3)]
    q = f'${canon(p1, v)}$ және бағыттаушы векторы $\\vec q{vc(*w)}$ түзулерінің өзара орналасуы туралы қай тұжырым дұрыс?'
    ans = {'par': 'Бағыттаушы векторлары коллинеар', 'perp': 'Түзулер перпендикуляр', 'none': 'Түзулер параллель де, перпендикуляр да емес'}
    allk = {'Бағыттаушы векторлары коллинеар': 'Координаталары пропорционал болуы керек', 'Түзулер перпендикуляр': 'Скаляр көбейтінді 0 болуы керек', 'Түзулер параллель де, перпендикуляр да емес': 'Шарттардың бірі орындалады', 'Түзулер беттеседі': 'Бағыт векторларынан ғана анықталмайды'}
    s = sum(x * y for x, y in zip(v, w))
    return txt('B', TL, q, ans[kind], [(k2, n2) for k2, n2 in allk.items() if k2 != ans[kind]][:3], f'$\\vec p{vc(*v)}$, $\\vec q{vc(*w)}$: $\\vec p\\cdot\\vec q={s}$' + ('; координаталары пропорционал.' if kind == 'par' else '.' if kind == 'perp' else ', пропорционал емес.'), F_L)
@T('C', 2)
def l_angle(r):
    a, b, _ = r.choice(NICE3P); g = ang_of(a, b)
    if g not in (45, 60, 90, 120, 135): raise Skip
   
    p1 = [r.randint(-4, 4) for _ in range(3)]
    q = f'Бағыттаушы векторлары $\\vec p{vc(*a)}$ және $\\vec q{vc(*b)}$ болатын екі түзудің арасындағы бұрышты табыңыз.'
    gg = g if g <= 90 else 180 - g
    alt = [180 - g if g < 90 else g, 90 - gg if gg != 45 and gg != 90 else 30, 60 if gg != 60 else 45]
    alt = [x for x in alt if x != gg]
    return mk('C', TL, q, gg, [(x, 'Векторлар арасындағы бұрыш (түзулер бұрышы 90°-тан аспайды)' if x == g else 'Есептеу қатесі') for x in alt] + [(0 if gg else 90, 'Қате')],
              f'$\\cos\\varphi=\\dfrac{{|\\vec p\\cdot\\vec q|}}{{|\\vec p||\\vec q|}}={L(sp.Abs(COS(g)))}\\Rightarrow\\varphi={d(gg)}$ (түзулер арасындағы бұрыш $0^\\circ$–$90^\\circ$).', r'\cos\varphi=\dfrac{|\vec p\cdot\vec q|}{|\vec p||\vec q|}', fmt=D, pos_only=False)
@T('C')
def l_on_line(r):
    p = [r.randint(-5, 5) for _ in range(3)]; v = [r.choice([v for v in range(-4, 5) if v]) for _ in range(3)]; t = r.choice([2, -1, 3, -2])
    good = [x + t * y for x, y in zip(p, v)]
    bads = [[good[0] + 1, good[1], good[2]], [good[0], good[1] - 1, good[2]], [x - t * y + 1 for x, y in zip(p, v)]]
    q = f'Қай нүкте ${canon(p, v)}$ түзуінде жатыр?'
    return txt('C', TL, q, f'${vc(*good)}$', [(f'${vc(*b)}$', 'Үш қатынас тең емес') for b in bads], f'${vc(*good)}$ үшін үш қатынас та ${t}$-ке тең.', F_L)

# ====================== ЖАЗЫҚТЫҚТЫҢ ТЕҢДЕУІ ======================
@T('A', 2)
def p_normal(r):
    n = [r.choice([v for v in range(-6, 7) if v]) for _ in range(3)]; D_ = r.randint(-15, 15)
    if n[0] < 0: n = [-x for x in n]
    q = f'${plane(*n, D_)}$ жазықтығының нормаль векторын көрсетіңіз.'
    W = [(f'${vc(n[0], n[1], D_)}$', 'Бос мүше координата ретінде алынған'), (f'${vc(n[1], n[0], n[2])}$' if n[0] != n[1] else f'${vc(n[0], -n[1], n[2])}$', 'Координаталар ауыстырылған'), (f'${vc(n[0], n[1], 0)}$', 'z координатасы ескерілмеген')]
    W = [w for w in W if w[0] != f'${vc(*n)}$']
    if len(W) < 3: raise Skip
    return txt('A', TP, q, f'${vc(*n)}$', W, 'Нормаль вектордың координаталары — $x$, $y$, $z$ алдындағы коэффициенттер.', F_P)
@T('A', 2)
def p_on(r):
    n = [r.choice([v for v in range(-5, 6) if v]) for _ in range(3)]; P = [r.randint(-4, 4) for _ in range(3)]; D_ = -sum(a * b for a, b in zip(n, P))
    bads = [[P[0] + 1, P[1], P[2]], [P[0], P[1], P[2] - 1], [-P[0], -P[1], -P[2]] if any(P) else [1, 1, 1]]
    bads = [b for b in bads if sum(a * c for a, c in zip(n, b)) + D_ != 0]
    if len(bads) < 3: raise Skip
    q = f'Қай нүкте ${plane(*n, D_)}$ жазықтығында жатыр?'
    return txt('A', TP, q, f'${vc(*P)}$', [(f'${vc(*b)}$', 'Теңдеуге қойғанда теңдік орындалмайды') for b in bads], f'${n[0]}\\cdot({P[0]})+{n[1]}\\cdot({P[1]})+{n[2]}\\cdot({P[2]})+({D_})=0$.', F_P)
@T('B', 2)
def p_build(r):
    n = [r.choice([v for v in range(-5, 6) if v]) for _ in range(3)]; P = [r.randint(-4, 4) for _ in range(3)]; D_ = -sum(a * b for a, b in zip(n, P))
    q = f'$M{vc(*P)}$ нүктесі арқылы өтетін және $\\vec n{vc(*n)}$ векторына перпендикуляр жазықтықтың теңдеуін көрсетіңіз.'
    W = [(f'${plane(*n, -D_)}$', 'Бос мүшенің таңбасы қате'), (f'${plane(*P, -sum(a * b for a, b in zip(n, P)))}$' if P != n and any(P) else f'${plane(n[0], n[1], n[2], D_ + 1)}$', 'Нүкте мен вектор шатастырылған'), (f'${plane(n[0], n[1], n[2], D_ + n[2])}$', 'Бос мүше қате есептелген')]
    W = [w for w in W if w[0] != f'${plane(*n, D_)}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('B', TP, q, f'${plane(*n, D_)}$', W, f'$A(x-x_0)+B(y-y_0)+C(z-z_0)=0$: ${plane(*n, D_)}$.', F_P)
@T('B', 2)
def p_dist(r):
    a, b, c, nn = r.choice(NICE3); n = [a * r.choice([1, -1]), b * r.choice([1, -1]), c * r.choice([1, -1])]; D_ = r.randint(-20, 20); P = [r.randint(-5, 5) for _ in range(3)]
    num = abs(sum(x * y for x, y in zip(n, P)) + D_)
    if num == 0: raise Skip
    q = f'$M{vc(*P)}$ нүктесінен ${plane(*n, D_)}$ жазықтығына дейінгі қашықтықты табыңыз.'
    dd = Q(num, nn)
    return mk('B', TP, q, dd, [(num, 'Бөлімге бөлінбеген'), (Q(num, nn * nn), 'Түбір алынбаған'), (Q(abs(sum(x * y for x, y in zip(n, P)) - D_), nn) if abs(sum(x * y for x, y in zip(n, P)) - D_) != num else dd + 1, 'D таңбасы қате'), (Q(abs(D_), nn) if abs(D_) != num else dd + 2, 'Тек бос мүше алынған')],
              f'$d=\\dfrac{{|{n[0]}\\cdot({P[0]})+{n[1]}\\cdot({P[1]})+{n[2]}\\cdot({P[2]})+({D_})|}}{{\\sqrt{{{n[0] ** 2}+{n[1] ** 2}+{n[2] ** 2}}}}}=\\dfrac{{{num}}}{{{nn}}}={L(dd)}$.', F_P)
@T('B')
def p_axes(r):
    n = [r.choice([1, 2, 3, 4, 6, 12]) for _ in range(3)]; D_ = -12 * r.choice([1, 2])
    idx = r.randint(0, 2); nm = 'xyz'[idx]
    val = Q(-D_, n[idx])
    pts = [[0, 0, 0] for _ in range(3)]
    for i in range(3): pts[i][i] = Q(-D_, n[i])
    q = f'${plane(*n, D_)}$ жазықтығы $O{nm}$ осін қандай нүктеде қияды?'
    W = [(f'${vc(*pts[(idx + 1) % 3])}$', 'Басқа оспен қиылысу нүктесі'), (f'${vc(*[-x for x in pts[idx]])}$', 'Таңба қате'), (f'${vc(*[n[idx] if i == idx else 0 for i in range(3)])}$', 'Коэффициент алынған')]
    W = [w for w in W if w[0] != f'${vc(*pts[idx])}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('B', TP, q, f'${vc(*pts[idx])}$', W, f'Қалған екі координатаны 0 деп аламыз: ${n[idx]}{nm}{D_}=0\\Rightarrow {nm}={fs(val)}$.', F_P)
@T('C', 2)
def p_angle(r):
    a, b, _ = r.choice(NICE3P); g = ang_of(a, b)
    if g not in (45, 60, 90, 120, 135): raise Skip
    D1, D2 = r.randint(-9, 9), r.randint(-9, 9)
    gg = g if g <= 90 else 180 - g
    q = f'${plane(*a, D1)}$ және ${plane(*b, D2)}$ жазықтықтарының арасындағы бұрышты табыңыз.'
    alt = [x for x in [180 - g if g < 90 else g, 90 - gg if gg not in (45, 90) else 30, 60 if gg != 60 else 45] if x != gg]
    return mk('C', TP, q, gg, [(x, 'Нормальдар арасындағы доғал бұрыш (жазықтықтар бұрышы 90°-тан аспайды)' if x == g else 'Есептеу қатесі') for x in alt] + [(0 if gg else 90, 'Қате')],
              f'$\\cos\\varphi=\\dfrac{{|\\vec n_1\\cdot\\vec n_2|}}{{|\\vec n_1||\\vec n_2|}}={L(sp.Abs(COS(g)))}\\Rightarrow\\varphi={d(gg)}$.', r'\cos\varphi=\dfrac{|\vec n_1\cdot\vec n_2|}{|\vec n_1||\vec n_2|}', fmt=D, pos_only=False)
@T('C')
def p_par_m(r):
    n = [r.choice([v for v in range(-5, 6) if v]) for _ in range(3)]; k = r.choice([2, 3, -2]); D1, D2 = r.randint(-9, 9), r.randint(-9, 9)
    kind = r.choice(['par', 'perp'])
    if kind == 'par':
        m = k * n[1]
        q = f'${plane(*n, D1)}$ және ${k * n[0]}x+my{"+" if k * n[2] > 0 else "-"}{abs(k * n[2])}z{"" if D2 == 0 else ("+" if D2 > 0 else "-") + str(abs(D2))}=0$ жазықтықтары $m$-нің қандай мәнінде параллель болады?'
        return mk('C', TP, q, m, [(-m, 'Таңба қате'), (n[1], 'Коэффициент k-ға көбейтілмеген'), (Q(n[1], k), 'k-ға бөлінген'), (m + k, 'Есептеу қатесі')], f'Нормальдар коллинеар: $\\dfrac{{{k * n[0]}}}{{{n[0]}}}=\\dfrac{{m}}{{{n[1]}}}\\Rightarrow m={m}$.', F_P, pos_only=False)
    m2 = Q(-(n[0] * k + n[2] * k), n[1])
    q = f'${plane(*n, D1)}$ және ${k}x+my{"+" if k > 0 else "-"}{abs(k)}z{"" if D2 == 0 else ("+" if D2 > 0 else "-") + str(abs(D2))}=0$ жазықтықтары $m$-нің қандай мәнінде перпендикуляр болады?'
    return mk('C', TP, q, m2, [(-m2 if m2 else 1, 'Таңба қате'), (Q(k * n[1], n[0]) if Q(k * n[1], n[0]) != m2 else m2 + 1, 'Параллельдік шарты алынған'), (m2 + 1, 'Есептеу қатесі'), (m2 - 2, 'Есептеу қатесі')],
              f'$\\vec n_1\\cdot\\vec n_2=0$: ${n[0]}\\cdot{k}+{n[1]}m+{n[2]}\\cdot{k}=0\\Rightarrow m={fs(m2)}$.', F_P, pos_only=False)

TEMPLATES = list(TEMPLATES_REG)
THEORY = [
 txt('A', TV, 'Бағыттас, ұзындықтары тең екі вектор қалай аталады?', 'Тең векторлар', [('Коллинеар векторлар', 'Ұзындықтары әртүрлі болуы мүмкін'), ('Қарама-қарсы векторлар', 'Бағыттары қарама-қарсы'), ('Ортогональ векторлар', 'Перпендикуляр векторлар')]),
 txt('A', TV, 'Екі вектордың скаляр көбейтіндісі нөлге тең болса, олар:', 'Перпендикуляр', [('Коллинеар', 'Координаталары пропорционал'), ('Тең', 'Қате'), ('Бағыттас', 'Скаляр көбейтінді оң')]),
 txt('A', TV, 'Векторлар арасындағы бұрыш доғал болса, олардың скаляр көбейтіндісі:', 'Теріс', [('Оң', 'Сүйір бұрышта'), ('Нөлге тең', 'Тік бұрышта'), ('Бірге тең', 'Қате')]),
 txt('A', TV, 'Нөлдік вектордың ұзындығы:', '$0$', [('$1$', 'Бірлік вектор'), ('Анықталмаған', 'Ұзындығы 0'), ('Кез келген сан', 'Қате')]),
 txt('A', TS, '$\\vec i$, $\\vec j$, $\\vec k$ координаталық векторларының ұзындығы:', '$1$', [('$0$', 'Нөлдік вектор'), ('$\\sqrt2$', 'Қате'), ('$\\sqrt3$', 'Кубтың диагоналі')]),
 txt('A', TL, '$\\dfrac{x-x_0}{l}=\\dfrac{y-y_0}{m}=\\dfrac{z-z_0}{n}$ теңдеуіндегі $(l;m;n)$:', 'Бағыттаушы вектор', [('Нормаль вектор', 'Жазықтыққа перпендикуляр вектор'), ('Түзудегі нүкте', 'Нүкте — $(x_0;y_0;z_0)$'), ('Түзудің ұзындығы', 'Түзу шексіз')]),
 txt('A', TP, '$Ax+By+Cz+D=0$ жазықтығының нормаль векторы:', '$(A;B;C)$', [('$(A;B;D)$', 'D — бос мүше'), ('$(x;y;z)$', 'Айнымалылар'), ('$(B;C;D)$', 'Қате')]),
 txt('A', TP, '$z=0$ теңдеуімен қандай жазықтық беріледі?', '$Oxy$ жазықтығы', [('$Oxz$ жазықтығы', '$y=0$'), ('$Oyz$ жазықтығы', '$x=0$'), ('$Oz$ осі', 'Түзу, жазықтық емес')]),
 txt('B', TP, 'Екі жазықтық параллель болу шарты:', 'Нормаль векторлары коллинеар', [('Нормаль векторлары перпендикуляр', 'Перпендикуляр жазықтықтар'), ('Бос мүшелері тең', 'Қате'), ('Нормаль векторлары тең ұзындықты', 'Қате')]),
 txt('B', TL, 'Түзу мен жазықтық параллель болса, түзудің бағыттаушы векторы мен жазықтықтың нормаль векторы:', 'Перпендикуляр', [('Коллинеар', 'Түзу жазықтыққа перпендикуляр болады'), ('Тең', 'Қате'), ('Бағыттас', 'Қате')]),
]
