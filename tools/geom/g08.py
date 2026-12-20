"""Геометрия · 8-апта: Кеңістіктегі түзу мен жазықтықтың өзара орналасуы · Матрица · Стереометрия элементтері (Рустюмова IX.1 үлгілері)"""
from gbase import *
TOPICS = ['Кеңістіктегі түзу мен жазықтық', 'Матрица', 'Перпендикуляр және көлбеу', 'Екіжақты бұрыш, проекция']
TL, TM, TK, TD = TOPICS
F_L = r'\vec p\cdot\vec n=0\Rightarrow l\parallel\alpha;\ \vec p\parallel\vec n\Rightarrow l\perp\alpha;\ \sin\varphi=\dfrac{|\vec p\cdot\vec n|}{|\vec p||\vec n|}'
F_M = r'\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc,\ (AB)_{ij}=\sum_k a_{ik}b_{kj}'
F_K = r'l^2=h^2+p^2,\ \sin\varphi=\dfrac hl'
F_D = r'S_{\text{пр}}=S\cos\varphi'
def d(x): return f'{x}^\\circ'
def fs(v):
    v = sp.nsimplify(v)
    if v.is_Integer: return str(v)
    if v.q in (2, 4, 5, 10): return dec(float(v))
    return L(v)
def vc(*c): return '(' + ';\\ '.join(fs(x) for x in c) + ')'
def mx(Mt): return '\\begin{pmatrix}' + '\\\\'.join('&'.join(fs(x) for x in row) for row in Mt) + '\\end{pmatrix}'
def dt(Mt): return '\\begin{vmatrix}' + '\\\\'.join('&'.join(fs(x) for x in row) for row in Mt) + '\\end{vmatrix}'
def sgn(v, s, first=False):
    if v == 0: return ''
    return ('-' if v < 0 else ('' if first else '+')) + ('' if abs(v) == 1 and s else str(abs(v))) + s
def plane(A, B, C, D):
    if A < 0 or (A == 0 and (B < 0 or (B == 0 and C < 0))): A, B, C, D = -A, -B, -C, -D
    return sgn(A, 'x', True) + sgn(B, 'y', A == 0) + sgn(C, 'z', A == 0 and B == 0) + sgn(D, '') + '=0'
def param(p, v):
    return ',\\ '.join(f'{c}={p[i]}{"+" if v[i] > 0 else "-"}{abs(v[i]) if abs(v[i]) != 1 else ""}t' if v[i] else f'{c}={p[i]}' for i, c in enumerate('xyz'))
def rnz(r, a=-5, b=5): return r.choice([v for v in range(a, b + 1) if v])

# ====================== КЕҢІСТІКТЕГІ ТҮЗУ МЕН ЖАЗЫҚТЫҚ ======================
@T('A', 2)
def lp_rel(r):
    n = [rnz(r) for _ in range(3)]; kind = r.choice(['par', 'perp', 'cross'])
    if kind == 'perp':
        kk = r.choice([1, -1, 2]); v = [x * kk for x in n]
    elif kind == 'par':
        v = [n[1], -n[0], 0] if r.random() < .5 else [0, n[2], -n[1]]
    else:
        v = [n[0], n[1] + 1, -n[2]]
        if sum(a * b for a, b in zip(v, n)) == 0 or all(Q(a, b) == Q(v[0], n[0]) for a, b in zip(v, n)): raise Skip
    P = [r.randint(-4, 4) for _ in range(3)]; D_ = r.randint(-9, 9)
    if kind == 'par' and sum(a * b for a, b in zip(n, P)) + D_ == 0: D_ += 1
    q = f'$x={P[0]}{sgn(v[0], "t")},\\ y={P[1]}{sgn(v[1], "t")},\\ z={P[2]}{sgn(v[2], "t")}$ түзуі мен ${plane(*n, D_)}$ жазықтығы қалай орналасқан?'.replace(f'={P[0]}', f'={P[0]}').replace('=0+', '=').replace('=0-', '=-')
    ans = {'par': 'Түзу жазықтыққа параллель', 'perp': 'Түзу жазықтыққа перпендикуляр', 'cross': 'Түзу жазықтықты қияды, бірақ перпендикуляр емес'}
    allk = {ans['par']: '$\\vec p\\cdot\\vec n=0$ болуы керек', ans['perp']: '$\\vec p\\parallel\\vec n$ болуы керек', ans['cross']: 'Шарттардың бірі орындалады', 'Түзу жазықтықта жатыр': 'Түзудің нүктесі жазықтықта жатпайды'}
    s = sum(a * b for a, b in zip(v, n))
    return txt('A', TL, q, ans[kind], [(k, nt) for k, nt in allk.items() if k != ans[kind]][:3], f'$\\vec p{vc(*v)}$, $\\vec n{vc(*n)}$: $\\vec p\\cdot\\vec n={s}$' + ('; векторлар коллинеар.' if kind == 'perp' else '.'), F_L)
@T('A')
def pp_rel(r):
    n = [rnz(r) for _ in range(3)]; kind = r.choice(['par', 'perp', 'cross'])
    if kind == 'par':
        kk = r.choice([2, -1, 3]); m = [x * kk for x in n]
    elif kind == 'perp': m = [n[1], -n[0], 0] if r.random() < .5 else [0, n[2], -n[1]]
    else:
        m = [n[0] + 1, n[1], n[2]]
        if sum(a * b for a, b in zip(m, n)) == 0: raise Skip
    D1, D2 = r.randint(-9, 9), r.randint(-9, 9)
    if kind == 'par' and Q(D2, 1) == D1 * Q(m[0], n[0]): D2 += 1
    q = f'${plane(*n, D1)}$ және ${plane(*m, D2)}$ жазықтықтары қалай орналасқан?'
    ans = {'par': 'Параллель', 'perp': 'Перпендикуляр', 'cross': 'Қиылысады, бірақ перпендикуляр емес'}
    allk = {'Параллель': 'Нормальдар коллинеар болуы керек', 'Перпендикуляр': 'Нормальдардың скаляр көбейтіндісі 0 болуы керек', 'Қиылысады, бірақ перпендикуляр емес': 'Шарттардың бірі орындалады', 'Беттеседі': 'Бос мүшелер пропорционал емес'}
    return txt('A', TL, q, ans[kind], [(k, nt) for k, nt in allk.items() if k != ans[kind]][:3], f'$\\vec n_1{vc(*n)}$, $\\vec n_2{vc(*m)}$: $\\vec n_1\\cdot\\vec n_2={sum(a * b for a, b in zip(n, m))}$.', F_L)
@T('B', 2)
def lp_cross_pt(r):
    n = [rnz(r) for _ in range(3)]; P = [r.randint(-4, 4) for _ in range(3)]; v = [rnz(r, -3, 3) for _ in range(3)]
    s = sum(a * b for a, b in zip(n, v))
    if s == 0: raise Skip
    t = r.choice([v_ for v_ in range(-3, 4) if v_]); X = [p + t * w for p, w in zip(P, v)]; D_ = -sum(a * b for a, b in zip(n, X))
    q = f'$x={P[0]}{sgn(v[0], "t")},\\ y={P[1]}{sgn(v[1], "t")},\\ z={P[2]}{sgn(v[2], "t")}$ түзуі мен ${plane(*n, D_)}$ жазықтығының қиылысу нүктесін табыңыз.'
    return txt('B', TL, q, f'${vc(*X)}$', [(f'${vc(*[p - t * w for p, w in zip(P, v)])}$', 't таңбасы қате'), (f'${vc(*P)}$', 'Түзудің бастапқы нүктесі'), (f'${vc(*[p + (t + 1) * w for p, w in zip(P, v)])}$', 't қате табылған')],
               f'Түзудің теңдеулерін жазықтыққа қоямыз: $t={t}$. Нүкте ${vc(*X)}$.', F_L)
LPA = [((1, 0, 0), (1, 1, 0), 45), ((0, 0, 1), (1, 1, 1), None), ((1, 1, 0), (0, 1, 1), 30), ((1, 0, 1), (0, 0, 1), 45), ((1, 2, 2), (0, 0, 1), None), ((1, 1, 0), (1, 1, 0), 90), ((1, 0, 1), (1, 1, 0), 30), ((2, 1, 2), (2, 1, 2), 90), ((1, 1, 0), (0, 0, 1), 0)]
@T('B', 2)
def lp_angle(r):
    v, n, _ = r.choice(LPA)
    p = [0, 1, 2]; r.shuffle(p); v = [v[i] * r.choice([1, -1]) for i in p]; n = [n[i] for i in p]
    sn = sp.nsimplify(abs(sum(a * b for a, b in zip(v, n))) / (sp.sqrt(sum(x * x for x in v)) * sp.sqrt(sum(x * x for x in n))))
    g = None
    for gg in (0, 30, 45, 60, 90):
        if sp.simplify(sn - SIN(gg)) == 0: g = gg
    if g is None: raise Skip
    D_ = r.randint(-6, 6)
    q = f'Бағыттаушы векторы $\\vec p{vc(*v)}$ түзу мен ${plane(*n, D_)}$ жазықтығы арасындағы бұрышты табыңыз.'
    alt = [x for x in [90 - g, 60 if g != 60 else 45, 30 if g != 30 else 60, 45 if g != 45 else 30] if x != g]
    return mk('B', TL, q, g, [(alt[0], 'sin орнына cos алынған (нормальмен бұрыш)'), (alt[1], 'Есептеу қатесі'), (alt[2], 'Есептеу қатесі')],
              f'$\\sin\\varphi=\\dfrac{{|\\vec p\\cdot\\vec n|}}{{|\\vec p||\\vec n|}}={L(sn)}\\Rightarrow\\varphi={d(g)}$.', F_L, fmt=D, pos_only=False)
@T('C', 2)
def lp_param_m(r):
    n = [rnz(r) for _ in range(3)]; v0, v2 = rnz(r, -4, 4), rnz(r, -4, 4)
    kind = r.choice(['par', 'perp'])
    if kind == 'par':
        m = Q(-(n[0] * v0 + n[2] * v2), n[1])
        q = f'Бағыттаушы векторы $\\vec p({v0};\\ m;\\ {v2})$ түзу ${plane(*n, r.randint(-5, 5))}$ жазықтығына $m$-нің қандай мәнінде параллель болады?'
        return mk('C', TL, q, m, [(-m if m else 1, 'Таңба қате'), (Q(n[1] * v0, n[0]) if Q(n[1] * v0, n[0]) != m else m + 1, 'Перпендикулярлық шарты (коллинеарлық)'), (m + 1, 'Есептеу қатесі'), (m - 2, 'Есептеу қатесі')],
                  f'$\\vec p\\cdot\\vec n=0$: ${n[0]}\\cdot({v0})+{n[1]}m+{n[2]}\\cdot({v2})=0\\Rightarrow m={fs(m)}$.', F_L, pos_only=False)
    k = Q(v0, n[0]); m = k * n[1]
    if k * n[2] != v2:
        v2 = k * n[2]
    q = f'Бағыттаушы векторы $\\vec p({fs(v0)};\\ m;\\ {fs(v2)})$ түзу ${plane(*n, r.randint(-5, 5))}$ жазықтығына $m$-нің қандай мәнінде перпендикуляр болады?'
    return mk('C', TL, q, m, [(-m if m else 1, 'Таңба қате'), (Q(-(n[0] * v0 + n[2] * v2), n[1]) if Q(-(n[0] * v0 + n[2] * v2), n[1]) != m else m + 1, 'Параллельдік шарты алынған'), (n[1], 'Коэффициент көбейтілмеген') if n[1] != m else (m + 2, 'Қате'), (m + 1, 'Есептеу қатесі')],
              f'$\\vec p\\parallel\\vec n$: $\\dfrac{{{fs(v0)}}}{{{n[0]}}}=\\dfrac{{m}}{{{n[1]}}}\\Rightarrow m={fs(m)}$.', F_L, pos_only=False)

# ====================== МАТРИЦА ======================
def rm(r, n=2, a=-6, b=6): return [[r.randint(a, b) for _ in range(n)] for _ in range(n)]
@T('A', 2)
def m_det2(r):
    Mt = rm(r); dd = Mt[0][0] * Mt[1][1] - Mt[0][1] * Mt[1][0]
    q = f'Анықтауышты есептеңіз: ${dt(Mt)}$'
    return mk('A', TM, q, dd, [(Mt[0][0] * Mt[1][1] + Mt[0][1] * Mt[1][0], 'Қосылған (азайту керек)'), (Mt[0][1] * Mt[1][0] - Mt[0][0] * Mt[1][1], 'Таңба қате'), (Mt[0][0] * Mt[1][0] - Mt[0][1] * Mt[1][1], 'Жолдар емес, бағандар көбейтілген'), (Mt[0][0] + Mt[1][1], 'Басты диагональ қосылған')],
              f'${Mt[0][0]}\\cdot({Mt[1][1]})-({Mt[0][1]})\\cdot({Mt[1][0]})={dd}$.', F_M, pos_only=False)
@T('A', 2)
def m_sum(r):
    A_, B_ = rm(r), rm(r); k = r.choice([1, 2, -1, 3])
    res = [[A_[i][j] + k * B_[i][j] for j in range(2)] for i in range(2)]
    op = '+' if k == 1 else '-' if k == -1 else f'+{k}'
    q = f'$A={mx(A_)}$, $B={mx(B_)}$. $A{op}B$ матрицасын табыңыз.'
    W = [(f'${mx([[A_[i][j] - k * B_[i][j] for j in range(2)] for i in range(2)])}$', 'Таңба қате'), (f'${mx([[A_[i][j] + B_[i][j] for j in range(2)] for i in range(2)])}$' if k != 1 else f'${mx([[A_[i][j] * B_[i][j] for j in range(2)] for i in range(2)])}$', 'Коэффициент ескерілмеген' if k != 1 else 'Элементтер көбейтілген'),
         (f'${mx([[res[j][i] for j in range(2)] for i in range(2)])}$' if res[0][1] != res[1][0] else f'${mx([[res[0][0] + 1, res[0][1]], res[1]])}$', 'Транспонирленген')]
    W = [w for w in W if w[0] != f'${mx(res)}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('A', TM, q, f'${mx(res)}$', W, 'Матрицаларды қосқанда сәйкес элементтері қосылады (санға көбейткенде әр элемент көбейтіледі).', F_M)
@T('A', 2)
def m_elem(r):
    A_, B_ = rm(r, 2, -4, 5), rm(r, 2, -4, 5); i, j = r.randint(0, 1), r.randint(0, 1)
    v = sum(A_[i][k] * B_[k][j] for k in range(2))
    q = f'$A={mx(A_)}$, $B={mx(B_)}$. $C=AB$ матрицасының $c_{{{i + 1}{j + 1}}}$ элементін табыңыз.'
    return mk('A', TM, q, v, [(sum(B_[i][k] * A_[k][j] for k in range(2)) if sum(B_[i][k] * A_[k][j] for k in range(2)) != v else v + 1, 'BA көбейтіндісі алынған'), (A_[i][j] * B_[i][j], 'Сәйкес элементтер көбейтілген'), (sum(A_[i][k] * B_[j][k] for k in range(2)) if sum(A_[i][k] * B_[j][k] for k in range(2)) != v else v - 1, 'B-ның жолы алынған'), (-v if v else 2, 'Таңба қате')],
              f'$c_{{{i + 1}{j + 1}}}=a_{{{i + 1}1}}b_{{1{j + 1}}}+a_{{{i + 1}2}}b_{{2{j + 1}}}={A_[i][0]}\\cdot({B_[0][j]})+{A_[i][1]}\\cdot({B_[1][j]})={v}$.', F_M, pos_only=False)
@T('A')
def m_dim(r):
    m, n, k = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
    q = f'$A$ матрицасының өлшемі ${m}\\times{n}$, $B$-ның өлшемі ${n}\\times{k}$. $AB$ көбейтіндісінің өлшемі қандай?'
    W = [(f'${n}\\times{n}$', 'Ортақ өлшем алынған'), (f'${k}\\times{m}$', 'Рет ауыстырылған'), (f'${m}\\times{n}$', 'A-ның өлшемі'), (f'${n}\\times{k}$', 'B-ның өлшемі')]
    W = [w for w in W if w[0] != f'${m}\\times{k}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('A', TM, q, f'${m}\\times{k}$', list(dict.fromkeys(W))[:3], f'$(m\\times n)\\cdot(n\\times k)=m\\times k$: ${m}\\times{k}$.', F_M)
@T('B', 2)
def m_prod(r):
    A_, B_ = rm(r, 2, -3, 4), rm(r, 2, -3, 4)
    P = [[sum(A_[i][k] * B_[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    PB = [[sum(B_[i][k] * A_[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    q = f'$A={mx(A_)}$, $B={mx(B_)}$ матрицаларының көбейтіндісін $AB$ табыңыз.'
    W = [(f'${mx(PB)}$', 'BA көбейтіндісі (көбейту коммутативті емес)'), (f'${mx([[A_[i][j] * B_[i][j] for j in range(2)] for i in range(2)])}$', 'Сәйкес элементтер көбейтілген'), (f'${mx([[P[j][i] for j in range(2)] for i in range(2)])}$', 'Транспонирленген')]
    W = [w for w in W if w[0] != f'${mx(P)}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('B', TM, q, f'${mx(P)}$', W, '$c_{ij}$ = $A$-ның $i$-жолы мен $B$-ның $j$-бағанының скаляр көбейтіндісі.', F_M)
@T('B', 2)
def m_det3(r):
    Mt = rm(r, 3, -3, 4); dd = int(sp.Matrix(Mt).det())
    q = f'Анықтауышты есептеңіз: ${dt(Mt)}$'
    diag = Mt[0][0] * Mt[1][1] * Mt[2][2] + Mt[0][1] * Mt[1][2] * Mt[2][0] + Mt[0][2] * Mt[1][0] * Mt[2][1]
    return mk('B', TM, q, dd, [(-dd if dd else 1, 'Таңба қате'), (diag, 'Тек оң көбейтінділер алынған'), (Mt[0][0] * Mt[1][1] * Mt[2][2], 'Тек басты диагональ'), (dd + 2 * Mt[0][1] * Mt[1][0] * Mt[2][2] if Mt[0][1] * Mt[1][0] * Mt[2][2] else dd + 1, 'Бір көбейтіндінің таңбасы қате')],
              f'Үшбұрыштар (Саррюс) ережесі бойынша: ${dd}$.', r'\Delta=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{11}a_{23}a_{32}-a_{12}a_{21}a_{33}', pos_only=False)
@T('B')
def m_transp(r):
    Mt = [[r.randint(-5, 5) for _ in range(3)] for _ in range(2)]
    T_ = [[Mt[i][j] for i in range(2)] for j in range(3)]
    q = f'$A={mx(Mt)}$ матрицасына транспонирленген $A^T$ матрицасын табыңыз.'
    W = [(f'${mx([row[::-1] for row in Mt])}$', 'Бағандар ретімен ауыстырылған'), (f'${mx([[-x for x in row] for row in Mt])}$', 'Таңбалар өзгертілген'), (f'${mx(Mt[::-1])}$', 'Жолдар орны ауыстырылған')]
    W = [w for w in W if w[0] != f'${mx(T_)}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('B', TM, q, f'${mx(T_)}$', W, 'Транспонирлеуде жолдар бағандарға айналады: $a^T_{ij}=a_{ji}$.', r'a^T_{ij}=a_{ji}')
@T('B', 2)
def m_inv(r):
    while True:
        Mt = rm(r, 2, -5, 5); dd = Mt[0][0] * Mt[1][1] - Mt[0][1] * Mt[1][0]
        if dd in (1, -1, 2, -2): break
    a, b, c, e = Mt[0][0], Mt[0][1], Mt[1][0], Mt[1][1]
    inv = [[Q(e, dd), Q(-b, dd)], [Q(-c, dd), Q(a, dd)]]
    q = f'$A={mx(Mt)}$ матрицасына кері $A^{{-1}}$ матрицасын табыңыз.'
    W = [(f'${mx([[Q(e, dd), Q(b, dd)], [Q(c, dd), Q(a, dd)]])}$', 'Қосалқы диагональдың таңбасы өзгертілмеген'), (f'${mx([[Q(a, dd), Q(-b, dd)], [Q(-c, dd), Q(e, dd)]])}$', 'Басты диагональ элементтері ауыстырылмаған'), (f'${mx([[e, -b], [-c, a]])}$' if abs(dd) != 1 else f'${mx([[-e, b], [c, -a]])}$', 'Анықтауышқа бөлінбеген' if abs(dd) != 1 else 'Анықтауыштың таңбасы қате')]
    W = [w for w in W if w[0] != f'${mx(inv)}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('B', TM, q, f'${mx(inv)}$', W, f'$\\det A={dd}$, $A^{{-1}}=\\dfrac1{{\\det A}}\\begin{{pmatrix}}d&-b\\\\-c&a\\end{{pmatrix}}={mx(inv)}$.', r'A^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}')
@T('B')
def m_det_zero(r):
    a, b, c = rnz(r), rnz(r), rnz(r)
    m = Q(b * c, a)
    q = f'$m$-нің қандай мәнінде $\\begin{{vmatrix}}{a}&{b}\\\\{c}&m\\end{{vmatrix}}=0$ болады?'
    return mk('B', TM, q, m, [(-m if m else 1, 'Таңба қате'), (Q(a * c, b), 'Элементтер қате жұпталған') if Q(a * c, b) != m else (m + 1, 'Қате'), (Q(a, b * c) if Q(a, b * c) != m else m + 2, 'Бөлшек төңкерілген'), (b * c, 'a-ға бөлінбеген') if a not in (1,) and b * c != m else (m - 1, 'Есептеу қатесі')],
              f'${a}m-({b})\\cdot({c})=0\\Rightarrow m={fs(m)}$.', F_M, pos_only=False)
@T('C', 2)
def m_cramer(r):
    x, y = r.randint(-5, 5), r.randint(-5, 5); A_ = rm(r, 2, -5, 5); dd = A_[0][0] * A_[1][1] - A_[0][1] * A_[1][0]
    if dd == 0: raise Skip
    b1, b2 = A_[0][0] * x + A_[0][1] * y, A_[1][0] * x + A_[1][1] * y
    dx = b1 * A_[1][1] - A_[0][1] * b2
    def ln(a, b, c): return sgn(a, 'x', True) + sgn(b, 'y', a == 0) + f'={c}'
    q = f'$\\begin{{cases}}{ln(A_[0][0], A_[0][1], b1)}\\\\{ln(A_[1][0], A_[1][1], b2)}\\end{{cases}}$ жүйесі үшін $\\Delta_x$ анықтауышын табыңыз.'
    return mk('C', TM, q, dx, [(dd, 'Бас анықтауыш Δ табылған'), (A_[0][0] * b2 - b1 * A_[1][0], 'Δy табылған'), (-dx if dx else 1, 'Таңба қате'), (x, 'x-тің өзі')],
              f'$\\Delta_x=\\begin{{vmatrix}}{b1}&{A_[0][1]}\\\\{b2}&{A_[1][1]}\\end{{vmatrix}}={dx}$ (Δ={dd}, $x=\\dfrac{{\\Delta_x}}{{\\Delta}}={x}$).', r'x=\dfrac{\Delta_x}{\Delta},\ y=\dfrac{\Delta_y}{\Delta}', pos_only=False)
@T('C')
def m_square(r):
    A_ = rm(r, 2, -3, 3)
    P = [[sum(A_[i][k] * A_[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    q = f'$A={mx(A_)}$ болса, $A^2$ матрицасын табыңыз.'
    W = [(f'${mx([[x * x for x in row] for row in A_])}$', 'Әр элемент квадраттаған'), (f'${mx([[2 * x for x in row] for row in A_])}$', '2-ге көбейтілген'), (f'${mx([[P[j][i] for j in range(2)] for i in range(2)])}$' if P[0][1] != P[1][0] else f'${mx([[P[0][0] + 1, P[0][1]], P[1]])}$', 'Есептеу қатесі')]
    W = [w for w in W if w[0] != f'${mx(P)}$']
    if len(set(w[0] for w in W)) < 3: raise Skip
    return txt('C', TM, q, f'${mx(P)}$', W, '$A^2=A\\cdot A$ — матрицаларды көбейту ережесімен (жол × баған).', F_M)

# ====================== ПЕРПЕНДИКУЛЯР ЖӘНЕ КӨЛБЕУ ======================
@T('A', 2)
def ko_basic(r):
    p, h, l = r.choice(PT[:10]); k = r.choice([1, 2])
    if r.random() < .5: p, h = h, p
    p, h, l = p * k, h * k, l * k; kind = r.choice(['h', 'p', 'l'])
    if kind == 'h':
        q = f'Нүктеден жазықтыққа жүргізілген көлбеу ${l}$, оның проекциясы ${p}$. Нүктеден жазықтыққа дейінгі қашықтықты табыңыз.'
        return mk('A', TK, q, h, [(l - p, 'Түбірсіз азайтылған'), (sp.sqrt(l * l + p * p), 'Қосылған'), (h * h, 'Түбір алынбаған'), (Q(l + p, 2), 'Орташа')], f'$h=\\sqrt{{{l}^2-{p}^2}}={h}$.', F_K)
    if kind == 'p':
        q = f'Нүктеден жазықтыққа дейінгі қашықтық ${h}$, ал көлбеудің ұзындығы ${l}$. Көлбеудің проекциясын табыңыз.'
        return mk('A', TK, q, p, [(l - h, 'Түбірсіз азайтылған'), (sp.sqrt(l * l + h * h), 'Қосылған'), (p * p, 'Түбір алынбаған'), (h, 'Перпендикуляр')], f'$p=\\sqrt{{{l}^2-{h}^2}}={p}$.', F_K)
    q = f'Нүктеден жазықтыққа дейінгі қашықтық ${h}$, ал көлбеудің проекциясы ${p}$. Көлбеуді табыңыз.'
    return mk('A', TK, q, l, [(h + p, 'Қосылған'), (sp.sqrt(abs(h * h - p * p)), 'Азайтылған'), (l * l, 'Түбір алынбаған'), (max(h, p), 'Үлкені алынған')], f'$l=\\sqrt{{{h}^2+{p}^2}}={l}$.', F_K)
@T('A', 2)
def ko_angle(r):
    g = r.choice([30, 45, 60]); kind = r.choice(['l', 'h'])
    if kind == 'l':
        h = r.randint(2, 20)
        q = f'Нүктеден жазықтыққа дейінгі қашықтық ${h}$. Осы нүктеден жүргізілген көлбеу жазықтықпен ${d(g)}$ бұрыш жасайды. Көлбеуді табыңыз.'
        l = nz(h / SIN(g))
        return mk('A', TK, q, l, [(nz(h / COS(g)) if g != 45 else 2 * h, 'Синус орнына косинус'), (nz(h * SIN(g)), 'Бөлудің орнына көбейтілген'), (nz(h * sp.tan(rad(g))), 'Тангенс қолданылған') if g != 45 else (h, 'Тангенс қолданылған'), (2 * l, 'Екі еселенген')],
                  f'$\\sin{g}^\\circ=\\dfrac hl\\Rightarrow l=\\dfrac{{{h}}}{{\\sin{g}^\\circ}}={L(l)}$.', F_K)
    l = r.randint(2, 20)
    q = f'Ұзындығы ${l}$ көлбеу жазықтықпен ${d(g)}$ бұрыш жасайды. Көлбеудің проекциясын табыңыз.'
    p = nz(l * COS(g))
    return mk('A', TK, q, p, [(nz(l * SIN(g)) if g != 45 else Q(l, 2), 'Перпендикуляр табылған (синус)'), (nz(l / COS(g)), 'Бөлінген'), (Q(l, 2) if g != 60 else nz(l * sqrt(3)), 'Есептеу қатесі'), (l, 'Көлбеудің өзі')],
              f'$p=l\\cos\\varphi={l}\\cos{g}^\\circ={L(p)}$.', F_K)
def shared_h():
    out = []
    for t1 in PT:
        for t2 in PT:
            for h in set(t1[:2]) & set(t2[:2]):
                p1 = t1[0] + t1[1] - h; p2 = t2[0] + t2[1] - h
                if p1 < p2: out.append((h, p1, t1[2], p2, t2[2]))
    return out
SHH = shared_h()
@T('B', 2)
def ko_two(r):
    h, p1, l1, p2, l2 = r.choice(SHH); kind = r.choice(['diff', 'ratio'])
    if kind == 'diff':
        q = f'Нүктеден жазықтыққа ұзындықтары ${l1}$ және ${l2}$ болатын екі көлбеу жүргізілген. Олардың проекцияларының айырмасы ${p2 - p1}$. Нүктеден жазықтыққа дейінгі қашықтықты табыңыз.'
    else:
        g = math.gcd(p1, p2)
        q = f'Нүктеден жазықтыққа ұзындықтары ${l1}$ және ${l2}$ болатын екі көлбеу жүргізілген. Олардың проекциялары ${p1 // g}:{p2 // g}$ қатынасындай. Нүктеден жазықтыққа дейінгі қашықтықты табыңыз.'
    return mk('B', TK, q, h, [(l2 - l1, 'Көлбеулер айырмасы'), (p1, 'Кіші проекция'), (Q(l1 + l2, 2), 'Орташа мән'), (sp.sqrt(l2 * l2 - l1 * l1), 'Көлбеулердің квадраттарының айырмасы')],
              f'$h^2={l1}^2-p_1^2={l2}^2-p_2^2$, шешімі: $p_1={p1}$, $p_2={p2}$, $h={h}$.', F_K)
@T('B', 2)
def ko_equi_vert(r):
    a, b, c = r.choice(PT[:10]); h = r.choice([v for v in range(2, 30) if sp.sqrt(v * v + Q(c, 2) ** 2).is_Rational] or [6])
    R = Q(c, 2); dd = sp.sqrt(h * h + R * R)
    if not dd.is_Rational: raise Skip
    q = f'Катеттері ${a}$ және ${b}$ тікбұрышты үшбұрыштың жазықтығынан ${h}$ қашықтықта, оның барлық төбелерінен бірдей қашықтықта жатқан нүкте берілген. Осы қашықтықты табыңыз.'
    return mk('B', TK, q, dd, [(sp.sqrt(h * h + c * c), 'R орнына гипотенуза алынған'), (sp.sqrt(h * h + Q(a + b - c, 2) ** 2), 'Іштей сызылған шеңбердің радиусы алынған'), (h + R, 'Қосылған'), (dd ** 2, 'Түбір алынбаған')],
              f'Нүктенің проекциясы — сырттай сызылған шеңбердің центрі (гипотенузаның ортасы), $R=\\dfrac{{{c}}}{{2}}$. $d=\\sqrt{{{h}^2+{L(R)}^2}}={L(dd)}$.', F_K)
@T('B', 2)
def ko_equi_side(r):
    a, b, c = r.choice(PT[:10]); k = r.choice([1, 2]); a, b, c = a * k, b * k, c * k; rr = Q(a + b - c, 2)
    h = r.choice([v for v in range(1, 30) if sp.sqrt(v * v + rr * rr).is_Rational] or [rr])
    dd = sp.sqrt(h * h + rr * rr)
    q = f'Нүкте катеттері ${a}$ және ${b}$ тікбұрышты үшбұрыштың барлық қабырғаларынан бірдей қашықтықта жатыр және оның жазықтығынан ${h}$ қашықтықта. Нүктеден қабырғаларға дейінгі қашықтықты табыңыз.'
    return mk('B', TK, q, dd, [(sp.sqrt(h * h + Q(c, 2) ** 2), 'Сырттай сызылған шеңбердің радиусы алынған'), (h + rr, 'Қосылған'), (rr, 'Тек радиус'), (dd ** 2, 'Түбір алынбаған')],
              f'Проекциясы — іштей сызылған шеңбердің центрі, $r=\\dfrac{{{a}+{b}-{c}}}{{2}}={L(rr)}$. $d=\\sqrt{{{h}^2+{L(rr)}^2}}={L(dd)}$.', F_K)
@T('B')
def ko_segment(r):
    p, dh, l = r.choice(PT[:10]); k = r.choice([1, 2]); p, dh, l = p * k, dh * k, l * k
    d1 = r.randint(1, 20); d2 = d1 + dh
    q = f'Жазықтықты қимайтын кесіндінің ұштарынан жазықтыққа дейінгі қашықтықтар ${d1}$ және ${d2}$, ал кесіндінің проекциясы ${p}$. Кесіндінің ұзындығын табыңыз.'
    return mk('B', TK, q, l, [(sp.sqrt(p * p + (d1 + d2) ** 2), 'Қашықтықтар қосылған'), (p, 'Проекцияның өзі'), (p + dh, 'Түбірсіз қосылған'), (l * l, 'Түбір алынбаған')],
              f'Ұштардың биіктік айырмасы ${d2}-{d1}={dh}$. $AB=\\sqrt{{{p}^2+{dh}^2}}={l}$.', F_K)
@T('B')
def ko_mid(r):
    d1, d2 = r.sample(range(1, 30), 2); same = r.random() < .5
    q = f'Кесіндінің ұштары жазықтықтан ${d1}$ және ${d2}$ қашықтықта, ' + ('жазықтықтың бір жағында' if same else 'жазықтықтың екі жағында') + ' жатыр. Кесіндінің ортасынан жазықтыққа дейінгі қашықтықты табыңыз.'
    ans = Q(d1 + d2, 2) if same else Q(abs(d1 - d2), 2)
    return mk('B', TK, q, ans, [(Q(abs(d1 - d2), 2) if same else Q(d1 + d2, 2), 'Ұштардың орналасуы ескерілмеген'), (d1 + d2, '2-ге бөлінбеген'), (abs(d1 - d2), 'Айырма 2-ге бөлінбеген'), (max(d1, d2), 'Үлкені алынған')],
              ('Трапецияның орта сызығы: ' if same else 'Ұштар екі жақта: ') + f'${L(ans)}$.', r'\dfrac{d_1+d_2}{2}\ \text{немесе}\ \dfrac{|d_1-d_2|}{2}')
@T('C', 2)
def three_perp(r):
    a = r.randint(2, 15); h = r.randint(2, 15); kind = r.choice(['side', 'diag', 'C'])
    if kind == 'side':
        q = f'$ABCD$ шаршысының қабырғасы ${a}$. $A$ төбесінен шаршы жазықтығына $MA={h}$ перпендикуляры жүргізілген. $M$ нүктесінен $BC$ түзуіне дейінгі қашықтықты табыңыз.'
        ans = sp.sqrt(h * h + a * a)
        return mk('C', TK, q, ans, [(h, 'Перпендикулярдың өзі'), (sp.sqrt(h * h + 2 * a * a), 'MC табылған'), (h + a, 'Қосылған'), (sp.sqrt(h * h + Q(a * a, 4)), 'Қабырғаның жартысы алынған')],
                  f'Үш перпендикуляр туралы теорема: $AB\\perp BC\\Rightarrow MB\\perp BC$. $MB=\\sqrt{{{h}^2+{a}^2}}={L(ans)}$.', r'\text{үш перпендикуляр туралы теорема}')
    if kind == 'diag':
        q = f'$ABCD$ шаршысының қабырғасы ${a}$. $A$ төбесінен шаршы жазықтығына $MA={h}$ перпендикуляры жүргізілген. $M$ нүктесінен $BD$ диагоналіне дейінгі қашықтықты табыңыз.'
        ans = sp.sqrt(h * h + Q(a * a, 2))
        return mk('C', TK, q, ans, [(sp.sqrt(h * h + a * a), 'Қабырғаға дейінгі қашықтық'), (sp.sqrt(h * h + 2 * a * a), 'Толық диагональ алынған'), (h, 'Перпендикулярдың өзі'), (ans ** 2, 'Түбір алынбаған')],
                  f'$AO\\perp BD$, $AO=\\dfrac{{a\\sqrt2}}{{2}}$. Үш перпендикуляр бойынша $MO\\perp BD$: $MO=\\sqrt{{{h}^2+\\dfrac{{{a * a}}}{{2}}}}={L(ans)}$.', r'\text{үш перпендикуляр туралы теорема}')
    q = f'$ABCD$ шаршысының қабырғасы ${a}$. $A$ төбесінен шаршы жазықтығына $MA={h}$ перпендикуляры жүргізілген. $MC$ кесіндісін табыңыз.'
    ans = sp.sqrt(h * h + 2 * a * a)
    return mk('C', TK, q, ans, [(sp.sqrt(h * h + a * a), 'Диагональ орнына қабырға'), (h + a * sqrt(2), 'Қосылған'), (sp.sqrt(h * h + Q(a * a, 2)), 'Жарты диагональ'), (ans ** 2, 'Түбір алынбаған')],
              f'$AC=a\\sqrt2$, $MC=\\sqrt{{{h}^2+2\\cdot{a * a}}}={L(ans)}$.', F_K)
@T('C')
def obl_angle(r):
    a = r.randint(2, 12); g = r.choice([30, 45, 60])
    h = nz(a * sqrt(2) * sp.tan(rad(g)))
    q = f'$ABCD$ шаршысының қабырғасы ${a}$. $MA$ — шаршы жазықтығына перпендикуляр, $MC$ түзуі шаршы жазықтығымен ${d(g)}$ бұрыш жасайды. $MA$-ны табыңыз.'
    return mk('C', TK, q, h, [(nz(a * sp.tan(rad(g))), 'AC орнына қабырға алынған'), (nz(a * sqrt(2) / sp.tan(rad(g))) if g != 45 else nz(a * sqrt(2) / 2), 'tg орнына ctg'), (nz(a * sqrt(2) * SIN(g)), 'tg орнына sin'), (2 * h, 'Екі еселенген')],
              f'$MC$-ның проекциясы $AC=a\\sqrt2$. $MA=AC\\cdot\\operatorname{{tg}}{g}^\\circ={L(h)}$.', r'\operatorname{tg}\varphi=\dfrac{MA}{AC}')

# ====================== ЕКІЖАҚТЫ БҰРЫШ, ПРОЕКЦИЯ ======================
@T('A', 2)
def proj_area(r):
    S = r.randint(4, 60) * 2; g = r.choice([30, 45, 60])
    if r.random() < .5:
        q = f'Ауданы ${S}$ көпбұрыш жазықтықпен ${d(g)}$ бұрыш жасайтын жазықтықта жатыр. Оның проекциясының ауданын табыңыз.'
        ans = nz(S * COS(g))
        return mk('A', TD, q, ans, [(nz(S * SIN(g)) if g != 45 else Q(S, 2), 'Синус алынған'), (nz(S / COS(g)), 'Бөлінген'), (S, 'Өзгермейді деп алынған'), (Q(S, 2) if g != 60 else S * 2, 'Қате')],
                  f'$S_{{\\text{{пр}}}}=S\\cos\\varphi={S}\\cos{g}^\\circ={L(ans)}$.', F_D)
    Sp = r.randint(4, 60); ans = nz(Sp / COS(g))
    q = f'Көпбұрыштың жазықтыққа ортогональ проекциясының ауданы ${Sp}$, көпбұрыш жазықтығы мен проекция жазықтығы арасындағы бұрыш ${d(g)}$. Көпбұрыштың ауданын табыңыз.'
    return mk('A', TD, q, ans, [(nz(Sp * COS(g)), 'Көбейтілген'), (nz(Sp / SIN(g)) if g != 45 else 2 * Sp, 'Синус алынған'), (Sp, 'Тең деп алынған'), (2 * ans, 'Екі еселенген')],
              f'$S=\\dfrac{{S_{{\\text{{пр}}}}}}{{\\cos\\varphi}}={L(ans)}$.', F_D)
@T('B', 2)
def dih_tri(r):
    a, h0, c = r.choice(PT[:8]); k = r.randint(1, 3); kind = r.choice(['dist', 'tan'])
    if kind == 'dist':
        b, ha = 2 * a * k, h0 * k; s = c * k; AK = r.choice([v for v in range(2, 25) if sp.sqrt(v * v + ha * ha).is_Rational] or [ha])
        dd = sp.sqrt(AK * AK + ha * ha)
        q = f'Теңбүйірлі $ABC$ үшбұрышында $AB=AC={s}$, $BC={b}$. $A$ төбесінен үшбұрыш жазықтығына $AK={AK}$ перпендикуляры жүргізілген. $K$ нүктесінен $BC$ түзуіне дейінгі қашықтықты табыңыз.'
        return mk('B', TD, q, dd, [(sp.sqrt(AK * AK + s * s), 'Биіктік орнына бүйір қабырға'), (AK + ha, 'Қосылған'), (ha, 'Тек биіктік'), (sp.sqrt(AK * AK + Q(b, 2) ** 2), 'Табанның жартысы алынған')],
                  f'$AM\\perp BC$, $AM=\\sqrt{{{s}^2-{a * k}^2}}={ha}$. Үш перпендикуляр бойынша $KM\\perp BC$: $KM=\\sqrt{{{AK}^2+{ha}^2}}={L(dd)}$.', r'KM=\sqrt{AK^2+AM^2}')
    g = r.choice([30, 45, 60]); s_ = r.randint(2, 14); hh = nz(s_ * sqrt(3) / 2); AK = nz(hh * sp.tan(rad(g)))
    q = f'Қабырғасы ${s_}$ теңқабырғалы $ABC$ үшбұрышының $A$ төбесінен оның жазықтығына $AK={L(AK)}$ перпендикуляры жүргізілген. $KBC$ және $ABC$ жазықтықтары арасындағы екіжақты бұрышты табыңыз.'
    return mk('B', TD, q, g, [(90 - g, 'tg орнына ctg'), (60 if g != 60 else 45, 'Есептеу қатесі'), (30 if g != 30 else 60, 'Есептеу қатесі')],
              f'Сызықтық бұрыш $\\angle KMA$ ($M$ — $BC$ ортасы): $\\operatorname{{tg}}\\varphi=\\dfrac{{AK}}{{AM}}=\\dfrac{{{L(AK)}}}{{{L(hh)}}}={L(sp.tan(rad(g)))}$, $\\varphi={d(g)}$.', r'\operatorname{tg}\varphi=\dfrac{AK}{AM}', fmt=D)
@T('B')
def dih_square(r):
    a = r.choice(range(2, 20, 2)); g = r.choice([30, 45, 60])
    q = f'$ABCD$ шаршысының $AD$ қабырғасы арқылы $\\alpha$ жазықтығы жүргізілген, шаршы мен $\\alpha$ арасындағы екіжақты бұрыш ${d(g)}$. Шаршының қабырғасы ${a}$. $B$ нүктесінен $\\alpha$ жазықтығына дейінгі қашықтықты табыңыз.'
    ans = nz(a * SIN(g))
    return mk('B', TD, q, ans, [(nz(a * COS(g)) if g != 45 else a, 'Синус орнына косинус'), (nz(a * sqrt(2) * SIN(g)), 'Диагональ алынған'), (nz(a * sp.tan(rad(g)) if g != 45 else 2 * a), 'Тангенс алынған'), (Q(a, 2) if g != 30 else 2 * a, 'Қате')],
              f'$AB\\perp AD$, сондықтан $\\angle(AB,\\alpha)$ сызықтық бұрышқа тең. $d=AB\\sin{g}^\\circ={L(ans)}$.', r'd=AB\sin\varphi')
@T('C', 2)
def proj_tri(r):
    tri = r.choice(HERON); S = heron(*tri); g = r.choice([30, 45, 60])
    q = f'Қабырғалары ${tri[0]}$, ${tri[1]}$, ${tri[2]}$ үшбұрыш жазықтықпен ${d(g)}$ бұрыш жасайтын жазықтықта жатыр. Оның проекциясының ауданын табыңыз.'
    ans = nz(S * COS(g))
    return mk('C', TD, q, ans, [(S, 'Проекциялау ескерілмеген'), (nz(S * SIN(g)) if g != 45 else S / 2, 'Синус алынған'), (nz(S / COS(g)), 'Бөлінген'), (2 * ans, 'Екі еселенген')],
              f'Герон: $S={L(S)}$. $S_{{\\text{{пр}}}}={L(S)}\\cdot\\cos{g}^\\circ={L(ans)}$.', F_D)
@T('C')
def perp_planes(r):
    a, b = r.randint(2, 15), r.randint(2, 15); c = r.randint(2, 15)
    q = f'Перпендикуляр екі жазықтықтың қиылысу түзуінде $A$ және $B$ нүктелері алынған, $AB={c}$. Бір жазықтықта $AC\\perp AB$, $AC={a}$; екіншісінде $BD\\perp AB$, $BD={b}$. $CD$-ны табыңыз.'
    ans = sp.sqrt(a * a + b * b + c * c)
    return mk('C', TD, q, ans, [(sp.sqrt(a * a + b * b), 'AB ескерілмеген'), (sp.sqrt(a * a + c * c), 'BD ескерілмеген'), (a + b + c, 'Қосылған'), (ans ** 2, 'Түбір алынбаған')],
              f'$CB=\\sqrt{{{a}^2+{c}^2}}$, $CB\\perp BD$, сондықтан $CD=\\sqrt{{{a}^2+{c}^2+{b}^2}}={L(ans)}$.', r'CD^2=AC^2+AB^2+BD^2')

TEMPLATES = list(TEMPLATES_REG)
THEORY = [
 txt('A', TL, 'Кеңістікте қиылыспайтын және параллель емес екі түзу қалай аталады?', 'Айқас түзулер', [('Параллель түзулер', 'Бір жазықтықта жатады'), ('Перпендикуляр түзулер', 'Қиылысуы мүмкін'), ('Беттесетін түзулер', 'Ортақ нүктелері бар')]),
 txt('A', TL, 'Түзу жазықтыққа перпендикуляр болу белгісі:', 'Жазықтықтағы қиылысатын екі түзуге перпендикуляр', [('Жазықтықтағы бір түзуге перпендикуляр', 'Жеткіліксіз'), ('Жазықтықтағы екі параллель түзуге перпендикуляр', 'Жеткіліксіз'), ('Жазықтықпен ортақ нүктесі жоқ', 'Бұл — параллельдік')]),
 txt('A', TK, 'Бір нүктеден жазықтыққа жүргізілген перпендикуляр мен көлбеудің қайсысы қысқа?', 'Перпендикуляр', [('Көлбеу', 'Гипотенуза катеттен ұзын'), ('Тең', 'Тең бола алмайды'), ('Анықтау мүмкін емес', 'Перпендикуляр әрқашан қысқа')]),
 txt('A', TK, 'Тең көлбеулердің проекциялары:', 'Тең', [('Әртүрлі', 'Тең болады'), ('Перпендикуляр', 'Қате'), ('Параллель', 'Қате')]),
 txt('A', TK, 'Көлбеу мен жазықтық арасындағы бұрыш деп:', 'Көлбеу мен оның проекциясы арасындағы бұрышты айтады', [('Көлбеу мен перпендикуляр арасындағы бұрышты айтады', 'Бұл — толықтауыш бұрыш'), ('Көлбеу мен жазықтықтағы кез келген түзу арасындағы бұрышты айтады', 'Тек проекциямен'), ('Екі көлбеу арасындағы бұрышты айтады', 'Қате')]),
 txt('B', TK, 'Үш перпендикуляр туралы теорема:', 'Проекцияға перпендикуляр түзу көлбеудің өзіне де перпендикуляр', [('Көлбеуге перпендикуляр түзу жазықтыққа перпендикуляр', 'Қате'), ('Перпендикуляр көлбеуге тең', 'Қате'), ('Проекция көлбеуге тең', 'Қате')]),
 txt('A', TD, 'Екіжақты бұрыштың сызықтық бұрышы:', 'Жақтарында қырына жүргізілген перпендикулярлар арасындағы бұрыш', [('Жақтарының арасындағы кез келген бұрыш', 'Тек перпендикулярлар арқылы'), ('Қыры мен жағы арасындағы бұрыш', 'Қате'), ('Жақтардың нормальдары арасындағы бұрыш', 'Ол 180° − φ болуы мүмкін')]),
 txt('A', TD, 'Жазық фигураның ортогональ проекциясының ауданы:', '$S_{\\text{пр}}=S\\cos\\varphi$', [('$S_{\\text{пр}}=S\\sin\\varphi$', 'Косинус болуы керек'), ('$S_{\\text{пр}}=\\dfrac{S}{\\cos\\varphi}$', 'Төңкерілген'), ('$S_{\\text{пр}}=S$', 'Тек φ = 0 болса')]),
 txt('A', TM, '$2\\times2$ матрицаның анықтауышы $\\begin{vmatrix}a&b\\\\c&d\\end{vmatrix}$ неге тең?', '$ad-bc$', [('$ad+bc$', 'Азайту керек'), ('$ab-cd$', 'Жолдар көбейтілген'), ('$ac-bd$', 'Бағандар көбейтілген')]),
 txt('A', TM, 'Матрицаларды көбейту туралы қай тұжырым дұрыс?', 'Жалпы жағдайда $AB\\ne BA$', [('Әрқашан $AB=BA$', 'Коммутативті емес'), ('Кез келген матрицаларды көбейтуге болады', 'Өлшемдері сәйкес болуы керек'), ('Көбейтіндіде сәйкес элементтер көбейтіледі', 'Жол × баған')]),
 txt('B', TM, 'Квадрат матрицаның кері матрицасы бар болу шарты:', 'Анықтауышы нөлге тең емес', [('Анықтауышы нөлге тең', 'Онда кері матрица жоқ'), ('Барлық элементтері оң', 'Қате'), ('Матрица симметриялы', 'Қате')]),
]
