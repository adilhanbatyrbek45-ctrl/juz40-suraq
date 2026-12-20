"""Геометрия · 6-апта: Іштей/сырттай сызылған фигуралар · Координаталар · Түзудің теңдеуі · Шеңбердің теңдеуі (Рустюмова VIII, X.1 үлгілері)"""
from gbase import *
TOPICS = ['Іштей және сырттай сызылған фигуралар', 'Координаталар жүйесі', 'Түзудің теңдеуі', 'Шеңбердің теңдеуі']
TI, TK, TL, TC = TOPICS
F_K = r'AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2},\ M\left(\dfrac{x_1+x_2}2;\dfrac{y_1+y_2}2\right)'
F_L = r'y=kx+b,\ k=\dfrac{y_2-y_1}{x_2-x_1}=\operatorname{tg}\alpha,\ d=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}'
F_C = r'(x-a)^2+(y-b)^2=R^2'
def d(x): return f'{x}^\\circ'
def pt(x, y): return f'({fs(x)};\\ {fs(y)})'
def fs(v):
    v = sp.nsimplify(v)
    if v.is_Integer: return str(v)
    if v.q in (2, 4, 5, 10): return dec(float(v))
    return L(v)
def lin(a, b, c, form='gen'):
    """ax+by+c=0 немесе y=kx+m жазуы (LaTeX)."""
    def term(k, v, first):
        k = sp.nsimplify(k)
        if k == 0: return ''
        sg = '-' if k < 0 else ('' if first else '+')
        ak = abs(k)
        co = '' if (ak == 1 and v) else L(ak)
        return f'{sg}{co}{v}'
    if form == 'gen' and (a < 0 or (a == 0 and b < 0)): a, b, c = -a, -b, -c
    if form == 'slope':
        k = sp.nsimplify(-sp.Integer(a) / b); m = sp.nsimplify(-sp.Integer(c) / b)
        s = 'y=' + (term(k, 'x', True) or '') + (term(m, '', k == 0) if m != 0 else '')
        return s if s != 'y=' else 'y=0'
    s = term(a, 'x', True) + term(b, 'y', a == 0) + term(c, '', a == 0 and b == 0)
    return s + '=0'
def circ(a, b, R2):
    xa = 'x^2' if a == 0 else f'(x{"-" if a > 0 else "+"}{fs(abs(a))})^2'
    yb = 'y^2' if b == 0 else f'(y{"-" if b > 0 else "+"}{fs(abs(b))})^2'
    return f'{xa}+{yb}={fs(R2)}'

# ====================== ІШТЕЙ / СЫРТТАЙ ======================
@T('A', 2)
def isq(r):
    R = r.randint(1, 20); kind = r.choice(['sq_side', 'sq_R', 'tri_r', 'tri_R'])
    if kind == 'sq_side':
        q = f'Радиусы ${R}$ шеңберге іштей сызылған шаршының қабырғасын табыңыз.'
        return mk('A', TI, q, nz(R * sqrt(2)), [(2 * R, 'Қабырға диаметр деп алынған'), (R, 'Қабырға радиус деп алынған'), (nz(R * sqrt(3)), 'Үшбұрыш формуласы'), (nz(R * sqrt(2) / 2), 'Екіге бөлінген')],
                  f'Шаршының диагоналі — диаметр: $a\\sqrt2=2R\\Rightarrow a=R\\sqrt2={L(nz(R * sqrt(2)))}$.', r'a=R\sqrt2')
    if kind == 'sq_R':
        q = f'Радиусы ${R}$ шеңберге сырттай сызылған шаршының периметрін табыңыз.'
        return mk('A', TI, q, 8 * R, [(4 * R, 'Қабырға радиус деп алынған'), (nz(4 * R * sqrt(2)), 'Іштей сызылған шаршы'), (16 * R, 'Екі еселенген'), (2 * R, 'Қабырға ғана')], f'Шаршының қабырғасы диаметрге тең: $a=2R={2 * R}$, $P={8 * R}$.', r'a=2r')
    a = r.randint(2, 20)
    if kind == 'tri_r':
        q = f'Қабырғасы ${L(nz(a * sqrt(3)))}$ теңқабырғалы үшбұрышқа іштей сызылған шеңбердің радиусын табыңыз.'
        return mk('A', TI, q, Q(a, 2), [(a, 'Сырттай сызылған шеңбердің радиусы'), (nz(a * sqrt(3) / 2), 'Биіктіктің жартысы'), (Q(3 * a, 2), 'Биіктік'), (Q(a, 3), 'Қате')], f'$r=\\dfrac{{a\\sqrt3}}{{6}}=\\dfrac{{{L(nz(a * sqrt(3)))}\\sqrt3}}{{6}}={L(Q(a, 2))}$.', r'r=\dfrac{a\sqrt3}6')
    q = f'Қабырғасы ${L(nz(a * sqrt(3)))}$ теңқабырғалы үшбұрышқа сырттай сызылған шеңбердің радиусын табыңыз.'
    return mk('A', TI, q, a, [(Q(a, 2), 'Іштей сызылған шеңбердің радиусы'), (Q(3 * a, 2), 'Биіктік'), (nz(a * sqrt(3)), 'Қабырға'), (2 * a, 'Диаметр')], f'$R=\\dfrac{{a\\sqrt3}}{{3}}={a}$.', r'R=\dfrac{a\sqrt3}3')
@T('B', 2)
def iso_R(r):
    x, h, c = r.choice(PT); k = r.randint(1, 3); x, h, c = x * k, h * k, c * k
    R = Q(c * c, 2 * h)
    q = f'Теңбүйірлі үшбұрыштың бүйір қабырғасы ${c}$, табаны ${2 * x}$. Оған сырттай сызылған шеңбердің радиусын табыңыз.'
    S = x * h
    return mk('B', TI, q, R, [(Q(c, 2), 'Тікбұрышты деп алынған'), (Q(S, x + c), 'Іштей сызылған шеңбердің радиусы'), (Q(c * c, h), '2-ге бөлінбеген'), (Q(2 * h, 3), 'Медианалар нүктесі')],
              f'$h=\\sqrt{{{c}^2-{x}^2}}={h}$, $R=\\dfrac{{abc}}{{4S}}=\\dfrac{{b^2}}{{2h}}=\\dfrac{{{c * c}}}{{{2 * h}}}={L(R)}$.', r'R=\dfrac{b^2}{2h}')
@T('B', 2)
def tang_quad(r):
    a, c = r.randint(2, 30), r.randint(2, 30)
    if r.random() < .5:
        q = f'Шеңберге сырттай сызылған төртбұрыштың екі қарсы қабырғасы ${a}$ және ${c}$. Төртбұрыштың периметрін табыңыз.'
        return mk('B', TI, q, 2 * (a + c), [(a + c, '2-ге көбейтілмеген'), (4 * max(a, c), 'Ромб деп алынған'), (2 * a + c, 'Қате'), (3 * (a + c), 'Қате')], f'$a+c=b+d$, $P=2(a+c)={2 * (a + c)}$.', r'a+c=b+d')
    rr = r.randint(1, 15); P = 2 * (a + c)
    q = f'Шеңберге сырттай сызылған төртбұрыштың периметрі ${P}$, ал шеңбердің радиусы ${rr}$. Төртбұрыштың ауданын табыңыз.'
    return mk('B', TI, q, Q(P * rr, 2), [(P * rr, 'p орнына P алынған'), (Q(P * rr, 4), '4-ке бөлінген'), (Q(P, 2) + rr, 'Қосылған'), (sp.pi * rr * rr, 'Дөңгелек ауданы')], f'$S=pr=\\dfrac{{{P}}}{{2}}\\cdot{rr}={L(Q(P * rr, 2))}$.', r'S=pr')
def same_hyp():
    out = []
    for R in range(5, 61):
        prs = [(x, y) for x in range(1, R) for y in range(1, R) if x * x + y * y == R * R]
        if len(prs) >= 2: out.append((R, prs))
    return out
SH = same_hyp()
@T('C', 2)
def trap_in_circle(r):
    R, prs = r.choice(SH)
    (p, y1), (q_, y2) = r.sample(prs, 2)
    same = r.random() < .5
    h = abs(y1 - y2) if same else y1 + y2
    if h < 4: raise Skip
    q = f'Табандары ${2 * p}$ және ${2 * q_}$, биіктігі ${h}$ болатын теңбүйірлі трапеция шеңберге іштей сызылған. Шеңбердің радиусын табыңыз.'
    return mk('C', TI, q, R, [(Q(p + q_, 1), 'Табандардың жарты қосындысы'), (Q(h, 2), 'Биіктіктің жартысы'), (sp.sqrt(Q(p * p + q_ * q_, 1)), 'Қате'), (Q(R * 2, 1), 'Диаметр')],
              f'Центрден табандарға дейінгі қашықтықтар $x$, $y$: $R^2={p}^2+x^2={q_}^2+y^2$, ' + (f'$x-y={h}$' if same else f'$x+y={h}$') + f'. Шешімі: $x={y1}$, $y={y2}$, $R={R}$.', r'R^2=\left(\dfrac a2\right)^2+x^2')
@T('C', 2)
def right_trap_r(r):
    rr = r.randint(2, 12); x = r.choice([dv for dv in range(1, rr * rr + 1) if (rr * rr) % dv == 0 and dv < rr])
    y = rr * rr // x; b, a, c, h = rr + x, rr + y, x + y, 2 * rr
    kind = r.choice(['a', 'S', 'c'])
    if kind == 'a':
        q = f'Тікбұрышты трапецияға радиусы ${rr}$ шеңбер іштей сызылған. Трапецияның кіші табаны ${b}$. Үлкен табанын табыңыз.'
        return mk('C', TI, q, a, [(c, 'Бүйір қабырға табылған'), (h, 'Биіктік'), (2 * b, 'Екі еселенген'), (a + rr, 'Есептеу қатесі')],
                  f'Жанама кесінділері: $b=r+x\\Rightarrow x={x}$; $xy=r^2\\Rightarrow y={y}$. $a=r+y={a}$.', r'xy=r^2,\ a+b=h+c')
    if kind == 'c':
        q = f'Тікбұрышты трапецияға радиусы ${rr}$ шеңбер іштей сызылған. Кіші табаны ${b}$. Трапецияның көлбеу бүйір қабырғасын табыңыз.'
        return mk('C', TI, q, c, [(a, 'Үлкен табан'), (h, 'Биіктік (тік бүйір қабырға)'), (a - b, 'Табандар айырмасы'), (c + rr, 'Есептеу қатесі')],
                  f'$x=b-r={x}$, $y=\\dfrac{{r^2}}{{x}}={y}$, $c=x+y={c}$.', r'xy=r^2')
    S = Q((a + b) * h, 2)
    q = f'Тікбұрышты трапецияға радиусы ${rr}$ шеңбер іштей сызылған. Кіші табаны ${b}$. Трапецияның ауданын табыңыз.'
    return mk('C', TI, q, S, [((a + b) * h, '2-ге бөлінбеген'), (Q((a + b) * rr, 2), 'Биіктік орнына радиус'), (a * h, 'Тіктөртбұрыш деп алынған'), (S + h, 'Есептеу қатесі')],
              f'$x={x}$, $y={y}$, $a={a}$, $h=2r={h}$. $S=\\dfrac{{{a}+{b}}}{{2}}\\cdot{h}={L(S)}$.', r'S=\dfrac{a+b}2h')
@T('B')
def hex_circle(r):
    R = r.randint(2, 20)
    q = f'Радиусы ${R}$ шеңберге іштей сызылған дұрыс алтыбұрыштың ауданын табыңыз.'
    S = nz(3 * sqrt(3) * R * R / 2)
    return mk('B', TI, q, S, [(nz(3 * sqrt(3) * R * R / 4), '4-ке бөлінген'), (sp.pi * R * R, 'Дөңгелек ауданы'), (6 * R * R, 'Қате'), (nz(sqrt(3) * R * R / 4), 'Бір үшбұрыш')], f'$a=R={R}$, $S=\\dfrac{{3\\sqrt3}}{{2}}a^2={L(S)}$.', r'S=\dfrac{3\sqrt3}{2}a^2')

# ====================== КООРДИНАТАЛАР ======================
@T('A', 2)
def dist2(r):
    x1, y1 = r.randint(-10, 10), r.randint(-10, 10); a, b, c = r.choice(PT[:8])
    sx, sy = r.choice([1, -1]), r.choice([1, -1]); dx, dy = (a, b) if r.random() < .5 else (b, a)
    x2, y2 = x1 + sx * dx, y1 + sy * dy
    q = f'$A{pt(x1, y1)}$ және $B{pt(x2, y2)}$ нүктелерінің арақашықтығын табыңыз.'
    return mk('A', TK, q, c, [(a + b, 'Модульдер қосылған'), (c * c, 'Түбір алынбаған'), (sp.sqrt((x1 + x2) ** 2 + (y1 + y2) ** 2), 'Координаталар азайтудың орнына қосылған'), (abs(dx - dy), 'Айырма')],
              f'$AB=\\sqrt{{({x2}-({x1}))^2+({y2}-({y1}))^2}}=\\sqrt{{{dx * dx}+{dy * dy}}}={c}$.', F_K)
@T('A', 2)
def midpoint(r):
    x1, y1, x2, y2 = [r.randint(-12, 12) for _ in range(4)]
    if (x1, y1) == (x2, y2): raise Skip
    mx, my = Q(x1 + x2, 2), Q(y1 + y2, 2)
    q = f'$A{pt(x1, y1)}$ және $B{pt(x2, y2)}$ нүктелері берілген. $AB$ кесіндісінің ортасының координаталарын табыңыз.'
    return txt('A', TK, q, f'${pt(mx, my)}$', [(f'${pt(x1 + x2, y1 + y2)}$', '2-ге бөлінбеген'), (f'${pt(Q(x2 - x1, 2), Q(y2 - y1, 2))}$', 'Азайтылған'), (f'${pt(my, mx)}$', 'x және y ауыстырылған') if mx != my else (f'${pt(mx + 1, my - 1)}$', 'Есептеу қатесі')],
               f'$M\\left(\\dfrac{{{x1}+{x2}}}{{2}};\\dfrac{{{y1}+{y2}}}{{2}}\\right)={pt(mx, my)}$.', F_K)
@T('A')
def end_from_mid(r):
    x1, y1, mx, my = [r.randint(-10, 10) for _ in range(4)]
    if (x1, y1) == (mx, my): raise Skip
    q = f'$AB$ кесіндісінің ортасы $M{pt(mx, my)}$, ал $A{pt(x1, y1)}$. $B$ нүктесінің координаталарын табыңыз.'
    return txt('A', TK, q, f'${pt(2 * mx - x1, 2 * my - y1)}$', [(f'${pt(Q(mx + x1, 2), Q(my + y1, 2))}$', 'Орта нүкте формуласы қате қолданылған'), (f'${pt(mx - x1, my - y1)}$', '2-ге көбейтілмеген'), (f'${pt(2 * x1 - mx, 2 * y1 - my)}$', 'A мен M ауыстырылған')],
               f'$x_B=2x_M-x_A={2 * mx - x1}$, $y_B=2y_M-y_A={2 * my - y1}$.', F_K)
@T('A')
def sym_point(r):
    x, y = r.randint(-12, 12), r.randint(-12, 12)
    if x == 0 or y == 0 or abs(x) == abs(y): raise Skip
    kind = r.choice(['Ox', 'Oy', 'O', 'yx'])
    res = {'Ox': (x, -y), 'Oy': (-x, y), 'O': (-x, -y), 'yx': (y, x)}
    nm = {'Ox': '$Ox$ осіне', 'Oy': '$Oy$ осіне', 'O': 'координаталар басына', 'yx': '$y=x$ түзуіне'}
    q = f'$A{pt(x, y)}$ нүктесіне {nm[kind]} қатысты симметриялы нүктенің координаталарын табыңыз.'
    W = [(f'${pt(*res[k])}$', f'{nm[k]} қатысты симметрия алынған') for k in res if k != kind]
    return txt('A', TK, q, f'${pt(*res[kind])}$', W, f'{nm[kind][0].upper() + nm[kind][1:]} қатысты: ${pt(*res[kind])}$.', r'Ox:(x;-y),\ Oy:(-x;y),\ O:(-x;-y)')
@T('B', 2)
def axis_equi(r):
    x1, y1, x2, y2 = [r.randint(-8, 8) for _ in range(4)]
    if y1 == y2: raise Skip
    yy = Q(x2 * x2 + y2 * y2 - x1 * x1 - y1 * y1, 2 * (y2 - y1))
    if yy.q > 4: raise Skip
    q = f'Ордината осінде $A{pt(x1, y1)}$ және $B{pt(x2, y2)}$ нүктелерінен бірдей қашықтықта жатқан нүктені табыңыз.'
    return txt('B', TK, q, f'${pt(0, yy)}$', [(f'${pt(yy, 0)}$', 'Абсцисса осіндегі нүкте ретінде жазылған'), (f'${pt(0, Q(y1 + y2, 2))}$', 'Ординаталардың орташасы алынған'), (f'${pt(0, -yy)}$' if yy != 0 else f'${pt(0, 1)}$', 'Таңба қате')],
               f'$M(0;y)$: $({x1})^2+(y-({y1}))^2=({x2})^2+(y-({y2}))^2\\Rightarrow y={fs(yy)}$.', F_K)
@T('B', 2)
def tri_area_coord(r):
    P = [(r.randint(-8, 8), r.randint(-8, 8)) for _ in range(3)]
    S2 = (P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1])
    if S2 == 0: raise Skip
    S = Q(abs(S2), 2)
    q = f'Төбелері $A{pt(*P[0])}$, $B{pt(*P[1])}$, $C{pt(*P[2])}$ болатын үшбұрыштың ауданын табыңыз.'
    return mk('B', TK, q, S, [(abs(S2), '2-ге бөлінбеген'), (Q(abs(S2), 4), '4-ке бөлінген'), (S + 2, 'Есептеу қатесі'), (S + 1, 'Есептеу қатесі')],
              f'$S=\\dfrac12|(x_B-x_A)(y_C-y_A)-(x_C-x_A)(y_B-y_A)|=\\dfrac12\\cdot{abs(S2)}={L(S)}$.', r'S=\dfrac12|(x_2-x_1)(y_3-y_1)-(x_3-x_1)(y_2-y_1)|')
@T('B')
def centroid_coord(r):
    P = [(r.randint(-9, 9), r.randint(-9, 9)) for _ in range(3)]
    gx, gy = Q(sum(p[0] for p in P), 3), Q(sum(p[1] for p in P), 3)
    q = f'Төбелері $A{pt(*P[0])}$, $B{pt(*P[1])}$, $C{pt(*P[2])}$ болатын үшбұрыштың медианаларының қиылысу нүктесін табыңыз.'
    return txt('B', TK, q, f'${pt(gx, gy)}$', [(f'${pt(sum(p[0] for p in P), sum(p[1] for p in P))}$', '3-ке бөлінбеген'), (f'${pt(Q(sum(p[0] for p in P), 2), Q(sum(p[1] for p in P), 2))}$', '2-ге бөлінген'), (f'${pt(gy, gx)}$' if gx != gy else f'${pt(gx + 1, gy)}$', 'x пен y ауыстырылған')],
               f'$G\\left(\\dfrac{{x_1+x_2+x_3}}{{3}};\\dfrac{{y_1+y_2+y_3}}{{3}}\\right)={pt(gx, gy)}$.', r'G\left(\dfrac{x_1+x_2+x_3}3;\dfrac{y_1+y_2+y_3}3\right)')
@T('C')
def par_fourth(r):
    A, B, C = [(r.randint(-8, 8), r.randint(-8, 8)) for _ in range(3)]
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    if len({A, B, C, D}) < 4: raise Skip
    q = f'$ABCD$ параллелограммының үш төбесі $A{pt(*A)}$, $B{pt(*B)}$, $C{pt(*C)}$. $D$ төбесінің координаталарын табыңыз.'
    return txt('C', TK, q, f'${pt(*D)}$', [(f'${pt(B[0] + C[0] - A[0], B[1] + C[1] - A[1])}$', 'Төбелер реті ескерілмеген (B мен C-ға қарсы)'), (f'${pt(A[0] + B[0] - C[0], A[1] + B[1] - C[1])}$', 'Төбелер реті ескерілмеген'), (f'${pt(Q(A[0] + C[0], 2), Q(A[1] + C[1], 2))}$', 'Диагональдардың қиылысу нүктесі')],
               f'Диагональдардың орталары беттеседі: $D=A+C-B={pt(*D)}$.', r'x_D=x_A+x_C-x_B')
@T('B')
def tri_type_coord(r):
    kind = r.choice(['iso', 'right'])
    if kind == 'iso':
        a, b, c = r.choice(PT[:6]); x0, y0 = r.randint(-5, 5), r.randint(-5, 5)
        A, B, C = (x0 - a, y0), (x0 + a, y0), (x0, y0 + b)
        ans = 'Теңбүйірлі'
    else:
        x0, y0 = r.randint(-5, 5), r.randint(-5, 5); p, q_ = r.randint(1, 6), r.randint(1, 6)
        A, B, C = (x0, y0), (x0 + p, y0 + q_), (x0 - 2 * q_, y0 + 2 * p)
        if p == 2 * q_ or q_ == 2 * p or p * p + q_ * q_ == 4 * (p * p + q_ * q_): pass
        ans = 'Тікбұрышты'
    pts = [A, B, C]; r.shuffle(pts)
    q = f'Төбелері $A{pt(*pts[0])}$, $B{pt(*pts[1])}$, $C{pt(*pts[2])}$ болатын үшбұрыштың түрін анықтаңыз.'
    allk = {'Теңбүйірлі': 'Екі қабырғасы тең болуы керек', 'Тікбұрышты': 'Пифагор теоремасы орындалуы керек', 'Теңқабырғалы': 'Үш қабырғасы тең емес', 'Доғалбұрышты': 'c² > a² + b² орындалмайды'}
    d2 = lambda P1, P2: (P1[0] - P2[0]) ** 2 + (P1[1] - P2[1]) ** 2
    s = sorted([d2(pts[0], pts[1]), d2(pts[1], pts[2]), d2(pts[0], pts[2])])
    if ans == 'Тікбұрышты' and (s[0] == s[1] or s[1] == s[2]): raise Skip
    if ans == 'Теңбүйірлі' and s[0] + s[1] == s[2]: raise Skip
    return txt('B', TK, q, ans, [(k, v) for k, v in allk.items() if k != ans], f'Қабырғалардың квадраттары: ${s[0]}$, ${s[1]}$, ${s[2]}$. ' + ('Екеуі тең → теңбүйірлі.' if ans == 'Теңбүйірлі' else f'${s[0]}+{s[1]}={s[2]}$ → тікбұрышты.'), F_K)

# ====================== ТҮЗУДІҢ ТЕҢДЕУІ ======================
@T('A', 2)
def slope2(r):
    x1, y1 = r.randint(-8, 8), r.randint(-8, 8); dx = r.choice([v for v in range(-6, 7) if v]); dy = r.randint(-9, 9)
    x2, y2 = x1 + dx, y1 + dy; k = Q(dy, dx)
    q = f'$A{pt(x1, y1)}$ және $B{pt(x2, y2)}$ нүктелері арқылы өтетін түзудің бұрыштық коэффициентін табыңыз.'
    return mk('A', TL, q, k, [(Q(dx, dy) if dy else None, 'Бөлшек төңкерілген'), (-k if k else None, 'Таңба қате'), (Q(y2 + y1, x2 + x1) if x2 + x1 else None, 'Координаталар қосылған'), (dy, 'Тек y өзгерісі')],
              f'$k=\\dfrac{{y_2-y_1}}{{x_2-x_1}}=\\dfrac{{{dy}}}{{{dx}}}={L(k)}$.', F_L, pos_only=False)
@T('A', 2)
def line_axes(r):
    a, b = r.choice([v for v in range(-9, 10) if v]), r.choice([v for v in range(-9, 10) if v]); c = r.choice([v for v in range(-30, 31) if v])
    xa, yb = Q(-c, a), Q(-c, b)
    kind = r.choice(['x', 'y'])
    if kind == 'x':
        q = f'${lin(a, b, c)}$ түзуі абсцисса осін қандай нүктеде қияды?'
        return txt('A', TL, q, f'${pt(xa, 0)}$', [(f'${pt(0, xa)}$', 'Ордината осіндегі нүкте ретінде жазылған'), (f'${pt(0, yb)}$', 'Ордината осімен қиылысу нүктесі'), (f'${pt(-xa, 0)}$' if xa != 0 else f'${pt(1, 0)}$', 'Таңба қате')],
                   f'$y=0$: ${a}x{"+" if c > 0 else "-"}{abs(c)}=0\\Rightarrow x={fs(xa)}$.', F_L)
    q = f'${lin(a, b, c)}$ түзуі ордината осін қандай нүктеде қияды?'
    return txt('A', TL, q, f'${pt(0, yb)}$', [(f'${pt(yb, 0)}$', 'Абсцисса осіндегі нүкте ретінде жазылған'), (f'${pt(xa, 0)}$', 'Абсцисса осімен қиылысу нүктесі'), (f'${pt(0, -yb)}$' if yb != 0 else f'${pt(0, 1)}$', 'Таңба қате')],
               f'$x=0$: ${b}y{"+" if c > 0 else "-"}{abs(c)}=0\\Rightarrow y={fs(yb)}$.', F_L)
@T('A')
def line_b(r):
    k = r.choice([v for v in range(-5, 6) if v]); x0, y0 = r.randint(-6, 6), r.randint(-9, 9); m = y0 - k * x0
    q = f'$y={L(k) if abs(k) != 1 else ("-" if k < 0 else "")}x+b$ түзуі $M{pt(x0, y0)}$ нүктесі арқылы өтеді. $b$-ны табыңыз.'
    return mk('A', TL, q, m, [(y0 + k * x0, 'Таңба қате'), (y0, 'Тек ордината алынған'), (Q(y0, k) - x0, 'Қате'), (k * y0 - x0, 'x пен y ауыстырылған')],
              f'${y0}={k}\\cdot({x0})+b\\Rightarrow b={m}$.', F_L, pos_only=False)
@T('B', 2)
def line_2pts(r):
    x1, y1 = r.randint(-6, 6), r.randint(-6, 6); dx, dy = r.choice([v for v in range(-4, 5) if v]), r.choice([v for v in range(-6, 7) if v])
    x2, y2 = x1 + dx, y1 + dy
    a, b, c = dy, -dx, dx * y1 - dy * x1
    g = math.gcd(math.gcd(a, b), c) or 1; a, b, c = a // g, b // g, c // g
    if a < 0: a, b, c = -a, -b, -c
    q = f'$A{pt(x1, y1)}$ және $B{pt(x2, y2)}$ нүктелері арқылы өтетін түзудің теңдеуін көрсетіңіз.'
    W = [(f'${lin(a, -b, c)}$', 'y коэффициентінің таңбасы қате'), (f'${lin(b, a, c)}$', 'x пен y коэффициенттері ауыстырылған'), (f'${lin(a, b, -c)}$', 'Бос мүшенің таңбасы қате'), (f'${lin(a, b, c + 1)}$', 'Бос мүше қате есептелген')]
    W = [w for w in W if w[0] != f'${lin(a, b, c)}$']
    return txt('B', TL, q, f'${lin(a, b, c)}$', W[:3], f'$\\dfrac{{x-x_1}}{{x_2-x_1}}=\\dfrac{{y-y_1}}{{y_2-y_1}}$: $\\dfrac{{x-({x1})}}{{{dx}}}=\\dfrac{{y-({y1})}}{{{dy}}}\\Rightarrow {lin(a, b, c)}$. Тексеру: екі нүкте де теңдеуді қанағаттандырады.', r'\dfrac{x-x_1}{x_2-x_1}=\dfrac{y-y_1}{y_2-y_1}')
@T('B', 2)
def line_par_perp(r):
    k = Q(r.choice([v for v in range(-5, 6) if v]), r.choice([1, 1, 2, 3])); x0, y0 = r.randint(-5, 5), r.randint(-6, 6)
    kind = r.choice(['par', 'perp'])
    kk = k if kind == 'par' else -1 / k
    m = y0 - kk * x0
    def yeq(kv, mv):
        s = 'y=' + ('-' if kv < 0 else '') + ('' if abs(kv) == 1 else L(abs(kv))) + 'x'
        return s + ('' if mv == 0 else ('+' if mv > 0 else '-') + L(abs(mv)))
    q = f'$M{pt(x0, y0)}$ нүктесі арқылы өтетін және ${yeq(k, 3)}$ түзуіне {"параллель" if kind == "par" else "перпендикуляр"} түзудің теңдеуін табыңыз.'
    other = -1 / k if kind == 'par' else k
    W = [(f'${yeq(other, y0 - other * x0)}$', 'Параллель мен перпендикуляр шарттары шатастырылған'), (f'${yeq(-kk, y0 + kk * x0)}$', 'Бұрыштық коэффициенттің таңбасы қате'), (f'${yeq(kk, y0 + kk * x0)}$' if kk * x0 != 0 else f'${yeq(kk, m + 1)}$', 'b есептеуде таңба қате')]
    return txt('B', TL, q, f'${yeq(kk, m)}$', W, f'{"Параллель түзулерде $k_1=k_2$" if kind == "par" else "Перпендикуляр түзулерде $k_1k_2=-1$"}: $k={L(kk)}$. $b={y0}-({L(kk)})\\cdot({x0})={L(m)}$.', r'k_1=k_2;\ k_1k_2=-1')
@T('B', 2)
def line_tri_area(r):
    a, b = r.randint(1, 9), r.randint(1, 9); c = -a * b * r.randint(1, 3)
    xa, yb = Q(-c, a), Q(-c, b); S = abs(xa * yb) / 2
    q = f'${lin(a, b, c)}$ түзуі мен координаталар осьтері шектейтін үшбұрыштың ауданын табыңыз.'
    return mk('B', TL, q, S, [(abs(xa * yb), '2-ге бөлінбеген'), (abs(xa) + abs(yb), 'Кесінділер қосылған'), (Q(abs(c), 2), 'Бос мүшенің жартысы'), (sp.sqrt(xa ** 2 + yb ** 2), 'Гипотенуза табылған')],
              f'Осьтермен қиылысу: $x={fs(xa)}$, $y={fs(yb)}$. $S=\\dfrac12\\cdot{fs(abs(xa))}\\cdot{fs(abs(yb))}={L(S)}$.', r'S=\dfrac12|x_0||y_0|')
@T('B', 2)
def pt_line_dist(r):
    a, b, _ = r.choice(PT[:6]); a, b = r.choice([a, -a]), r.choice([b, -b]); c = r.randint(-20, 20); x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    num = abs(a * x0 + b * y0 + c); den = sp.sqrt(a * a + b * b); dd = Q(num, int(den))
    if num == 0: raise Skip
    q = f'$M{pt(x0, y0)}$ нүктесінен ${lin(a, b, c)}$ түзуіне дейінгі қашықтықты табыңыз.'
    return mk('B', TL, q, dd, [(num, 'Бөлімге бөлінбеген'), (Q(num, a * a + b * b), 'Түбір алынбаған'), (Q(abs(a * x0 + b * y0), int(den)) if a * x0 + b * y0 != 0 and abs(a * x0 + b * y0) != num else Q(num + 1, int(den)), 'Бос мүше ескерілмеген'), (Q(abs(a * x0 + b * y0 - c), int(den)) if abs(a * x0 + b * y0 - c) != num else Q(num + 2, int(den)), 'Бос мүшенің таңбасы қате')],
              f'$d=\\dfrac{{|{a}\\cdot({x0})+{b}\\cdot({y0})+({c})|}}{{\\sqrt{{{a * a}+{b * b}}}}}=\\dfrac{{{num}}}{{{int(den)}}}={L(dd)}$.', F_L)
@T('A')
def line_angle(r):
    k, ang = r.choice([(1, 45), (-1, 135), (sqrt(3), 60), (-sqrt(3), 120), (1 / sqrt(3), 30), (-1 / sqrt(3), 150), (0, 0)])
    m = r.randint(-5, 5)
    kk = nz(k)
    ks = '' if kk == 1 else '-' if kk == -1 else L(kk)
    eq = f'y={ks}x' + ('' if m == 0 else f'{"+" if m > 0 else "-"}{abs(m)}') if kk != 0 else f'y={m if m else 2}'
    q = f'${eq}$ түзуі $Ox$ осінің оң бағытымен қандай бұрыш жасайды?'
    W = [(180 - ang if ang not in (0, 90) else 90, 'Сыбайлас бұрыш'), (90 - ang if 0 < ang < 90 else (ang - 90 if ang > 90 else 45), 'tg мен ctg шатастырылған'), (45 if ang != 45 else 30, 'k = 1 деп алынған' if ang != 45 else 'Есептеу қатесі')]
    return mk('A', TL, q, ang, W, f'$\\operatorname{{tg}}\\alpha=k={L(kk)}\\Rightarrow\\alpha={d(ang)}$.', F_L, fmt=D, pos_only=False)
@T('C', 2)
def lines_cross(r):
    x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    a1, b1, a2, b2 = [r.choice([v for v in range(-5, 6) if v]) for _ in range(4)]
    if a1 * b2 - a2 * b1 == 0 or (x0, y0) == (0, 0): raise Skip
    c1, c2 = -(a1 * x0 + b1 * y0), -(a2 * x0 + b2 * y0)
    q = f'${lin(a1, b1, c1)}$ және ${lin(a2, b2, c2)}$ түзулерінің қиылысу нүктесін табыңыз.'
    return txt('C', TL, q, f'${pt(x0, y0)}$', [(f'${pt(y0, x0)}$' if x0 != y0 else f'${pt(x0 + 1, y0)}$', 'x пен y ауыстырылған'), (f'${pt(-x0, -y0)}$' if (x0, y0) != (0, 0) else f'${pt(1, 1)}$', 'Таңбалар қате'), (f'${pt(x0, -y0)}$' if y0 != 0 else f'${pt(x0, 2)}$', 'y таңбасы қате')],
               f'Жүйені шешеміз: $x={x0}$, $y={y0}$ (екі теңдеуге қойып тексеруге болады).', r'\begin{cases}a_1x+b_1y+c_1=0\\a_2x+b_2y+c_2=0\end{cases}')
@T('C')
def perp_foot(r):
    a, b = r.choice([(1, 1), (1, -1), (1, 2), (2, 1), (3, 4), (4, 3), (1, -2)]); x1, y1 = r.randint(-5, 5), r.randint(-5, 5)
    t = r.choice([v for v in range(-3, 4) if v]); x0, y0 = x1 + a * t, y1 + b * t
    c = -(a * x1 + b * y1)
    q = f'$M{pt(x0, y0)}$ нүктесінен ${lin(a, b, c)}$ түзуіне түсірілген перпендикулярдың табанын табыңыз.'
    return txt('C', TL, q, f'${pt(x1, y1)}$', [(f'${pt(x0 - a * 2 * t, y0 - b * 2 * t)}$', 'Симметриялы нүкте табылған'), (f'${pt(Q(x0 + x1, 2), Q(y0 + y1, 2))}$', 'Ортасы алынған'), (f'${pt(y1, x1)}$' if x1 != y1 else f'${pt(x1 + 1, y1)}$', 'x пен y ауыстырылған')],
               f'Перпендикуляр бағыты $({a};{b})$: $x={x0}{"-" if a > 0 else "+"}{abs(a)}t$, $y={y0}{"-" if b > 0 else "+"}{abs(b)}t$; түзуге қойып $t={t}$, табаны ${pt(x1, y1)}$.', r'\vec n(a;b)\perp ax+by+c=0')

# ====================== ШЕҢБЕРДІҢ ТЕҢДЕУІ ======================
@T('A', 2)
def circ_read(r):
    a, b, R = r.randint(-9, 9), r.randint(-9, 9), r.randint(1, 12)
    kind = r.choice(['center', 'R'])
    q = f'${circ(a, b, R * R)}$ шеңбері берілген. ' + ('Оның центрін табыңыз.' if kind == 'center' else 'Оның радиусын табыңыз.')
    if kind == 'center':
        return txt('A', TC, q, f'${pt(a, b)}$', [(f'${pt(-a, -b)}$' if (a, b) != (0, 0) else f'${pt(1, 1)}$', 'Таңбалар ауыстырылмаған (жақшадағы сан алынған)'), (f'${pt(b, a)}$' if a != b else f'${pt(a + 1, b)}$', 'x пен y ауыстырылған'), (f'${pt(a, -b)}$' if b else f'${pt(a, 2)}$', 'y таңбасы қате')],
                   f'$(x-a)^2+(y-b)^2=R^2$ түрінде: центр ${pt(a, b)}$.', F_C)
    return mk('A', TC, q, R, [(R * R, 'Түбір алынбаған'), (2 * R, 'Диаметр'), (Q(R * R, 2), '2-ге бөлінген'), (R + 1, 'Қате')], f'$R^2={R * R}\\Rightarrow R={R}$.', F_C)
@T('B', 2)
def circ_general(r):
    a, b, R = r.randint(-7, 7), r.randint(-7, 7), r.randint(1, 10)
    D, E, F = -2 * a, -2 * b, a * a + b * b - R * R
    def t(k, v, first=False):
        if k == 0: return ''
        return ('-' if k < 0 else ('' if first else '+')) + (str(abs(k)) if abs(k) != 1 or not v else '') + v
    eq = 'x^2+y^2' + t(D, 'x') + t(E, 'y') + t(F, '') + '=0'
    kind = r.choice(['R', 'center'])
    q = f'${eq}$ шеңберінің ' + ('радиусын табыңыз.' if kind == 'R' else 'центрін табыңыз.')
    if kind == 'R':
        return mk('B', TC, q, R, [(sp.sqrt(abs(F)) if F and sp.sqrt(abs(F)) != R else R + 2, 'Бос мүшеден түбір алынған'), (R * R, 'Түбір алынбаған'), (sp.sqrt(a * a + b * b + F) if a * a + b * b + F > 0 and sp.sqrt(a * a + b * b + F) != R else R + 1, 'Бос мүшенің таңбасы қате'), (2 * R, 'Диаметр')],
                  f'Толық квадрат: $(x{"-" if a > 0 else "+"}{abs(a)})^2+(y{"-" if b > 0 else "+"}{abs(b)})^2={a * a}+{b * b}-({F})={R * R}$, $R={R}$.', F_C)
    return txt('B', TC, q, f'${pt(a, b)}$', [(f'${pt(-a, -b)}$' if (a, b) != (0, 0) else f'${pt(1, 1)}$', 'Таңбалар қате'), (f'${pt(D, E)}$', '2-ге бөлінбеген'), (f'${pt(b, a)}$' if a != b else f'${pt(a + 1, b)}$', 'x пен y ауыстырылған')],
               f'$x^2-2ax+a^2$ түріне келтіреміз: $a=-\\dfrac D2={a}$, $b=-\\dfrac E2={b}$. Центр ${pt(a, b)}$.', F_C)
@T('B', 2)
def circ_build(r):
    a, b = r.randint(-6, 6), r.randint(-6, 6); kind = r.choice(['point', 'diam', 'tangOx'])
    if kind == 'point':
        p, q_, c = r.choice(PT[:5]); x0, y0 = a + r.choice([p, -p]), b + r.choice([q_, -q_]); R2 = c * c
        q = f'Центрі $O{pt(a, b)}$ нүктесінде болатын және $M{pt(x0, y0)}$ нүктесі арқылы өтетін шеңбердің теңдеуін көрсетіңіз.'
        W = [(f'${circ(a, b, c)}$', 'R² орнына R жазылған'), (f'${circ(-a, -b, R2)}$', 'Центр координаталарының таңбасы қате'), (f'${circ(x0, y0, R2)}$', 'Центр орнына M нүктесі алынған')]
    elif kind == 'diam':
        p, q_, c = r.choice(PT[:5]); x1, y1 = a - p, b - q_; x2, y2 = a + p, b + q_; R2 = c * c
        q = f'$A{pt(x1, y1)}$ және $B{pt(x2, y2)}$ нүктелері шеңбердің диаметрінің ұштары. Шеңбердің теңдеуін көрсетіңіз.'
        W = [(f'${circ(a, b, 4 * R2)}$', 'Радиус орнына диаметр алынған'), (f'${circ(-a, -b, R2)}$', 'Центр таңбасы қате'), (f'${circ(a, b, c)}$', 'R² орнына R')]
    else:
        if b == 0: raise Skip
        R2 = b * b
        q = f'Центрі $O{pt(a, b)}$ нүктесінде болатын және абсцисса осімен жанасатын шеңбердің теңдеуін көрсетіңіз.'
        W = [(f'${circ(a, b, a * a)}$' if a and a * a != R2 else f'${circ(a, b, R2 + 1)}$', 'Радиус ретінде абсцисса алынған (Oy осімен жанасу)'), (f'${circ(-a, -b, R2)}$', 'Центр таңбасы қате'), (f'${circ(a, b, abs(b))}$' if abs(b) != R2 else f'${circ(a, b, 2 * R2)}$', 'R² орнына R')]
    W = [w for w in W if w[0] != f'${circ(a, b, R2)}$']
    if len(W) < 3: raise Skip
    return txt('B', TC, q, f'${circ(a, b, R2)}$', W, f'Центр ${pt(a, b)}$, $R^2={R2}$.', F_C)
@T('C', 2)
def circ_axis_cross(r):
    a, b = r.choice([v for v in range(-6, 7) if v]), r.choice([v for v in range(-6, 7) if v]); R = abs(b)
    s = R * R - a * a
    if s <= 0 or not sp.sqrt(s).is_Integer: raise Skip
    t = int(sp.sqrt(s))
    q = f'Центрі ${pt(a, b)}$ нүктесінде болатын шеңбер абсцисса осімен жанасады. Ол ордината осін қандай нүктелерде қияды?'
    y1, y2 = b - t, b + t
    fmp = lambda u, v: f'${pt(0, min(u, v))}$ және ${pt(0, max(u, v))}$' if u != v else f'${pt(0, u)}$'
    return txt('C', TC, q, fmp(y1, y2), [(fmp(-y1, -y2), 'Таңба қате'), (f'${pt(min(y1, y2), 0)}$ және ${pt(max(y1, y2), 0)}$', 'Абсцисса осіндегі нүктелер ретінде жазылған'), (fmp(b - R, b + R), 'Түбір дұрыс есептелмеген')],
               f'$R=|{b}|={R}$. $x=0$: ${a * a}+(y-({b}))^2={R * R}\\Rightarrow (y-({b}))^2={s}$, $y={b}\\pm{t}$.', F_C)
@T('C')
def circ_tangent(r):
    x0, y0 = r.choice([v for v in range(-5, 6) if v]), r.choice([v for v in range(-5, 6) if v]); R2 = x0 * x0 + y0 * y0
    q = f'$x^2+y^2={R2}$ шеңберіне $M{pt(x0, y0)}$ нүктесінде жүргізілген жанаманың теңдеуін көрсетіңіз.'
    return txt('C', TC, q, f'${lin(x0, y0, -R2)}$', [(f'${lin(y0, -x0, 0)}$', 'Радиус бағытындағы түзу (OM)'), (f'${lin(x0, y0, R2)}$', 'Бос мүшенің таңбасы қате'), (f'${lin(y0, x0, -R2)}$' if x0 != y0 else f'${lin(x0, -y0, -R2)}$', 'Коэффициенттер ауыстырылған')],
               f'Жанама $OM$ радиусына перпендикуляр: $x_0x+y_0y=R^2$, яғни ${lin(x0, y0, -R2)}$.', r'x_0x+y_0y=R^2')
@T('B')
def circ_point_pos(r):
    a, b, R = r.randint(-5, 5), r.randint(-5, 5), r.randint(2, 8)
    x0, y0 = a + r.randint(-R - 3, R + 3), b + r.randint(-R - 3, R + 3)
    dd = (x0 - a) ** 2 + (y0 - b) ** 2
    ans = 'Шеңбердің ішінде' if dd < R * R else 'Шеңбердің бойында' if dd == R * R else 'Шеңберден тыс'
    q = f'$M{pt(x0, y0)}$ нүктесі ${circ(a, b, R * R)}$ шеңберіне қатысты қалай орналасқан?'
    allk = {'Шеңбердің ішінде': 'd < R болса', 'Шеңбердің бойында': 'd = R болса', 'Шеңберден тыс': 'd > R болса', 'Центрінде': 'Центрмен беттеспейді'}
    if (x0, y0) == (a, b): raise Skip
    return txt('B', TC, q, ans, [(k, v) for k, v in allk.items() if k != ans][:3], f'$d^2=({x0}-({a}))^2+({y0}-({b}))^2={dd}$, $R^2={R * R}$ → {ans.lower()}.', F_C)

@T('A')
def pt_on_line(r):
    a, b = r.choice([v for v in range(-5, 6) if v]), r.choice([v for v in range(-5, 6) if v]); x0, y0 = r.randint(-6, 6), r.randint(-6, 6); c = -(a * x0 + b * y0)
    others = [(x0 + 1, y0), (x0, y0 + 1), (-x0, -y0) if (x0, y0) != (0, 0) else (1, 1), (y0, x0) if x0 != y0 else (x0 + 2, y0)]
    others = [p for p in others if a * p[0] + b * p[1] + c != 0]
    if len(others) < 3: raise Skip
    q = f'Қай нүкте ${lin(a, b, c)}$ түзуінде жатыр?'
    return txt('A', TL, q, f'${pt(x0, y0)}$', [(f'${pt(*p)}$', 'Теңдеуге қойғанда теңдік орындалмайды') for p in others[:3]], f'${a}\\cdot({x0})+{b}\\cdot({y0})+({c})=0$ — теңдік орындалады.', r'ax_0+by_0+c=0')
@T('A')
def dist_axis(r):
    x0, y0 = r.choice([v for v in range(-12, 13) if v]), r.choice([v for v in range(-12, 13) if v])
    if abs(x0) == abs(y0): raise Skip
    kind = r.choice(['Ox', 'Oy'])
    q = f'$M{pt(x0, y0)}$ нүктесінен ${"Ox" if kind == "Ox" else "Oy"}$ осіне дейінгі қашықтықты табыңыз.'
    ans = abs(y0) if kind == 'Ox' else abs(x0)
    return mk('A', TK, q, ans, [(abs(x0) if kind == 'Ox' else abs(y0), 'Басқа оське дейінгі қашықтық'), (sp.sqrt(x0 * x0 + y0 * y0), 'Координаталар басына дейінгі қашықтық'), (abs(x0) + abs(y0), 'Модульдер қосылған'), (ans * 2, 'Екі еселенген')],
              f'Нүктеден ${"Ox" if kind == "Ox" else "Oy"}$ осіне дейінгі қашықтық ${"|y|" if kind == "Ox" else "|x|"}={ans}$.', F_K)
@T('A')
def circ_R_pt(r):
    a, b = r.randint(-6, 6), r.randint(-6, 6); p, q_, c = r.choice(PT[:6]); x0, y0 = a + r.choice([p, -p]), b + r.choice([q_, -q_])
    q = f'Центрі $O{pt(a, b)}$ шеңбері $M{pt(x0, y0)}$ нүктесі арқылы өтеді. Шеңбердің радиусын табыңыз.'
    return mk('A', TC, q, c, [(c * c, 'Түбір алынбаған'), (p + q_, 'Модульдер қосылған'), (2 * c, 'Диаметр'), (sp.sqrt(x0 * x0 + y0 * y0) if sp.sqrt(x0 * x0 + y0 * y0) != c else c + 1, 'Координаталар басына дейінгі қашықтық')],
              f'$R=OM=\\sqrt{{{p}^2+{q_}^2}}={c}$.', F_C)

TEMPLATES = list(TEMPLATES_REG)
THEORY = [
 txt('A', TI, 'Кез келген үшбұрышқа сырттай шеңбер сызуға бола ма?', 'Иә, әрқашан', [('Тек тікбұрышты үшбұрышқа', 'Кез келген үшбұрышқа болады'), ('Тек теңқабырғалы үшбұрышқа', 'Кез келген үшбұрышқа болады'), ('Тек сүйірбұрышты үшбұрышқа', 'Доғалбұрыштыға да болады')]),
 txt('A', TI, 'Қай төртбұрышқа сырттай шеңбер сызуға әрқашан болады?', 'Тіктөртбұрышқа', [('Ромбыға', 'Бұрыштары 180°-қа толықпайды'), ('Параллелограммға', 'Жалпы жағдайда болмайды'), ('Кез келген трапецияға', 'Тек теңбүйірлі трапецияға')]),
 txt('A', TI, 'Қай төртбұрышқа іштей шеңбер сызуға әрқашан болады?', 'Ромбыға', [('Тіктөртбұрышқа', 'Қарсы қабырғалар қосындылары тең емес'), ('Кез келген трапецияға', 'Шарт: a + b = c + d'), ('Параллелограммға', 'Жалпы жағдайда болмайды')]),
 txt('A', TK, 'Абсцисса осінде жатқан нүктенің қай координатасы нөлге тең?', 'Ордината', [('Абсцисса', 'Ордината осінде'), ('Екеуі де', 'Тек координата басы'), ('Ешқайсысы', 'y = 0')]),
 txt('A', TK, 'II ширектегі нүктенің координаталарының таңбалары:', '$x<0,\\ y>0$', [('$x>0,\\ y>0$', 'I ширек'), ('$x<0,\\ y<0$', 'III ширек'), ('$x>0,\\ y<0$', 'IV ширек')]),
 txt('A', TL, '$y=kx+b$ түзуі мен $y=k_1x+b_1$ түзуі параллель болу шарты:', '$k=k_1,\\ b\\ne b_1$', [('$k\\cdot k_1=-1$', 'Перпендикулярлық шарты'), ('$b=b_1$', 'Ордината осінде қиылысады'), ('$k=-k_1$', 'Симметриялы түзулер')]),
 txt('A', TL, '$y=kx+b$ түзуіндегі $k$ саны нені білдіреді?', 'Бұрыштық коэффициент', [('Ордината осімен қиылысу нүктесі', 'Бұл — b'), ('Абсцисса осімен қиылысу нүктесі', 'Бұл — −b/k'), ('Түзудің ұзындығы', 'Түзу шексіз')]),
 txt('A', TL, '$k>0$ болса, $y=kx+b$ түзуі $Ox$ осімен қандай бұрыш жасайды?', 'Сүйір бұрыш', [('Доғал бұрыш', 'k < 0 болса'), ('Тік бұрыш', 'Мұндай түзу y = kx + b түрінде жазылмайды'), ('Нөлдік бұрыш', 'k = 0 болса')]),
 txt('A', TC, 'Центрі координаталар басында, радиусы $R$ шеңбердің теңдеуі:', '$x^2+y^2=R^2$', [('$x^2+y^2=R$', 'R квадратталмаған'), ('$x+y=R$', 'Түзудің теңдеуі'), ('$x^2-y^2=R^2$', 'Гипербола')]),
 txt('B', TC, '$x^2+y^2+Dx+Ey+F=0$ теңдеуі шеңберді анықтау шарты:', '$D^2+E^2-4F>0$', [('$F>0$', 'Қате'), ('$D=E$', 'Қате'), ('$D^2+E^2-4F<0$', 'Нүктелер жиыны бос')]),
]
