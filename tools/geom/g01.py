"""Геометрия · 1-апта: Бұрыш · Үшбұрыш түрлері · Үшбұрыш теңсіздігі · Синустар мен косинустар теоремасы"""
from gbase import *
TOPICS = ['Бұрыш', 'Үшбұрыш түрлері', 'Үшбұрыш теңсіздігі', 'Синустар мен косинустар теоремасы']
TB, TU, TI, TS = TOPICS
F_ANG = r"\text{сыбайлас: }\alpha+\beta=180^\circ;\ \text{вертикаль бұрыштар тең};\ 1^\circ=60',\ 1'=60''"
F_PAR = r'a\parallel b:\ \text{сәйкес, айқыш бұрыштар тең};\ \text{тұстас бұрыштар: }\alpha+\beta=180^\circ'
F_TRI = r'\alpha+\beta+\gamma=180^\circ;\ \text{сыртқы бұрыш}=\text{онымен сыбайлас емес екі ішкі бұрыштың қосындысы}'
F_INE = r'|a-b|<c<a+b'
F_COS = r'c^2=a^2+b^2-2ab\cos\gamma'
F_SIN = r'\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}=2R'
def d(x): return f'{x}^\\circ'

# ====================== БҰРЫШ ======================
@T('A', 2)
def adj(r):
    x = r.choice([v for v in range(15, 171) if v != 90])
    q = pick(r, f'Сыбайлас бұрыштардың бірі ${d(x)}$. Екіншісін табыңыз.',
             f'$\\angle AOB={d(x)}$. Оның сыбайлас бұрышын табыңыз.')
    return mk('A', TB, q, 180 - x, [(abs(90 - x), 'Толықтауыш бұрыш (қосындысы 90°) алынған'), (360 - x, 'Толық бұрыштан (360°) азайтылған'),
              (x, 'Вертикаль бұрыш деп қарастырылған'), (180 - x + 10, 'Есептеу қатесі')],
              f'Сыбайлас бұрыштардың қосындысы $180^\\circ$: $180^\\circ-{d(x)}={d(180 - x)}$.', F_ANG, fmt=D)
@T('A')
def adj_diff(r):
    dd = r.choice(range(10, 141, 2)); big = (180 + dd) // 2; sm = 180 - big
    if sm <= 0: raise Skip
    ask_big = r.random() < .6
    q = f'Сыбайлас бұрыштардың айырмасы ${d(dd)}$. Олардың {"үлкенін" if ask_big else "кішісін"} табыңыз.'
    ans = big if ask_big else sm
    return mk('A', TB, q, ans, [(sm if ask_big else big, ('Кіші' if ask_big else 'Үлкен') + ' бұрыш табылған'),
              ((90 + dd) / 2 if ask_big else (90 - dd) / 2, 'Қосынды 90° деп алынған'), (180 - dd, 'Айырма 180°-тан азайтылып, екіге бөлінбеген'),
              (180 + dd, 'Екіге бөлінбеген')],
              f'$x+(x+{dd}^\\circ)=180^\\circ\\Rightarrow x={d(sm)}$, үлкені ${d(big)}$.', F_ANG, fmt=D)
@T('B')
def adj_ratio(r):
    m, n = r.sample(range(1, 12), 2)
    if math.gcd(m, n) != 1 or 180 % (m + n): raise Skip
    k = 180 // (m + n); big, sm = k * max(m, n), k * min(m, n)
    kind = pick(r, 'Сыбайлас бұрыштардың', 'Екі параллель түзуді қиюшымен қиғанда пайда болған ішкі тұстас бұрыштардың')
    q = f'{kind} қатынасы ${m}:{n}$. Олардың үлкенін табыңыз.'
    return mk('B', TB, q, big, [(sm, 'Кіші бұрыш табылған'), (360 * max(m, n) // (m + n) if 360 * max(m, n) % (m + n) == 0 else None, 'Қосынды 360° деп алынған'),
              (Q(90 * max(m, n), m + n), 'Қосынды 90° деп алынған'), (k, 'Бір бөлік қана табылған'), (big - k, 'Бөліктер саны қате алынған')],
              f'Қосындысы $180^\\circ$: ${m}x+{n}x=180^\\circ\\Rightarrow x={d(k)}$. Үлкені: ${max(m, n)}\\cdot{k}^\\circ={d(big)}$.',
              F_ANG if 'Сыбайлас' in kind else F_PAR, fmt=D)
@T('A')
def adj_k(r):
    k = r.choice([2, 3, 4, 5, 8, 9]); sm = Q(180, k + 1)
    if sm.q != 1: raise Skip
    q = f'Сыбайлас бұрыштардың бірі екіншісінен ${k}$ есе үлкен. Кіші бұрышты табыңыз.'
    return mk('A', TB, q, sm, [(k * sm, 'Үлкен бұрыш табылған'), (Q(180, k), f'${k}+1$ емес, ${k}$ бөлікке бөлінген'), (Q(90, k + 1), 'Қосынды 90° деп алынған'),
              (Q(360, k + 1), 'Қосынды 360° деп алынған')],
              f'$x+{k}x=180^\\circ\\Rightarrow x={d(sm)}$.', F_ANG, fmt=D)
@T('B')
def vert_sum(r):
    s = r.choice([v for v in range(40, 341, 2) if v != 180])
    q = f'Екі түзу қиылысқанда пайда болған бұрыштардың екеуінің қосындысы ${d(s)}$. Қалған бұрыштардың біреуін табыңыз.'
    ans = 180 - s // 2
    return mk('B', TB, q, ans, [(s // 2, 'Берілген (вертикаль) бұрыштың өзі табылған'), (360 - s, 'Қалған екі бұрыштың қосындысы табылған'),
              (180 - s if s < 180 else s - 180, 'Қосынды бір бұрыш деп қарастырылған'), (90 - s // 4 if s < 360 else None, 'Қосынды 180° деп алынған')],
              f'Қосындысы $180^\\circ$-қа тең емес екі бұрыш — вертикаль бұрыштар, әрқайсысы ${d(s // 2)}$. Қалған бұрыш оған сыбайлас: $180^\\circ-{d(s // 2)}={d(ans)}$.',
              F_ANG, fmt=D)
@T('A')
def vert_three(r):
    x = r.choice([v for v in range(20, 161) if v != 90]); s = 360 - x
    q = f'Екі түзу қиылысқанда пайда болған төрт бұрыштың үшеуінің қосындысы ${d(s)}$. Төртінші бұрышты табыңыз.'
    return mk('A', TB, q, x, [(180 - x, 'Сыбайлас бұрыш табылған'), (Q(s, 3), 'Үш бұрыш тең деп алынған'), (s - 180, 'Қосындыдан 180° азайтылған'),
              (360 - s + 180, 'Қосындыға 180° қосылған')],
              f'Төрт бұрыштың қосындысы $360^\\circ$: $360^\\circ-{d(s)}={d(x)}$.', F_ANG, fmt=D)
@T('A')
def bis_adj(r):
    y = r.choice(range(12, 80)); x = 2 * y
    q = f'$OC$ сәулесі — $\\angle AOB$-ның биссектрисасы, $\\angle AOC={d(y)}$. $\\angle AOB$-ға сыбайлас бұрышты табыңыз.'
    return mk('A', TB, q, 180 - x, [(x, '∠AOB-ның өзі табылған'), (180 - y, 'Биссектриса бұрышты қақ бөлетіні ескерілмеген'),
              (90 - y, 'Сыбайлас бұрыштың жартысы алынған'), (360 - x, 'Толық бұрыштан азайтылған')],
              f'$\\angle AOB=2\\cdot{d(y)}={d(x)}$, сыбайлас бұрыш: $180^\\circ-{d(x)}={d(180 - x)}$.', F_ANG, fmt=D)
@T('B')
def bis_ext(r):
    x = r.choice(range(20, 170, 2))
    q = f'Бұрыш ${d(x)}$-қа тең. Оның биссектрисасы мен бір қабырғасының созындысы арасындағы бұрышты табыңыз.'
    return mk('B', TB, q, 180 - x // 2, [(x // 2, 'Биссектриса мен қабырға арасындағы бұрыш алынған'), (180 - x, 'Сыбайлас бұрыш алынған'),
              (90 - x // 2 if x < 180 else None, '180° емес, 90°-тан азайтылған'), (180 + x // 2, 'Жарты бұрыш азайтудың орнына қосылған')],
              f'Биссектриса бұрышты ${d(x // 2)}$-тан бөледі. Созындымен арадағы бұрыш сыбайлас: $180^\\circ-{d(x // 2)}={d(180 - x // 2)}$.', F_ANG, fmt=D)

# --- параллель түзулер (сызбамен) ---
NAMES = {1: (0, 1), 2: (0, 0), 3: (0, 2), 4: (0, 3), 5: (1, 1), 6: (1, 0), 7: (1, 2), 8: (1, 3)}   # нөмір → (қиылысу, сектор)
def par_rel(i, j):
    (pi_, si), (pj, sj) = NAMES[i], NAMES[j]
    same = (si % 2) == (sj % 2)
    if pi_ == pj:
        return ('вертикаль', True) if (si + 2) % 4 == sj else ('сыбайлас', False)
    if si == sj: return ('сәйкес', True)
    inner = lambda p, s: (p == 0 and s in (2, 3)) or (p == 1 and s in (0, 1))
    if inner(pi_, si) and inner(pj, sj): return ('ішкі айқыш', True) if same else ('ішкі тұстас', False)
    if not inner(pi_, si) and not inner(pj, sj): return ('сыртқы айқыш', True) if same else ('сыртқы тұстас', False)
    return (None, same)
def par_fig(phi):
    H = 2.4; t = math.radians(phi)
    sh = H / math.tan(t) / 2                     # екі қиылысу нүктесі ортада болсын
    top = (sh, 0.0); bot = (-sh, -H)
    f = Fig(-3.4, -H - 1.25, 3.4, 1.25, W=760, pad=34)
    for y, nm in ((0, 'a'), (-H, 'b')):
        f.line((-3.3, y), (3.0, y)); f.text((3.25, y), nm, italic=True, size=34)
    ux, uy = math.cos(t), math.sin(t)
    p1 = (top[0] + ux * 1.25 / max(uy, .3), top[1] + 1.15); p2 = (bot[0] - ux * 1.25 / max(uy, .3), bot[1] - 1.15)
    f.line(p1, p2)
    f.text(p1, 'c', italic=True, size=34, dx=22, dy=8)
    for k, (pp, sec) in NAMES.items():
        P = top if pp == 0 else bot
        a0 = [0, phi, 180, 180 + phi][sec]; a1 = [phi, 180, 180 + phi, 360][sec]
        span = a1 - a0; m = math.radians((a0 + a1) / 2)
        rr = 0.5 if span >= 70 else 0.5 + (70 - span) / 70 * 0.45
        f.text((P[0] + rr * math.cos(m), P[1] + rr * math.sin(m)), str(k), size=30, col=ACC, bold=True)
    return f.uri()
@T('A', 3)
def par_find(r):
    phi = r.choice([40, 50, 55, 60, 65, 70, 75, 110, 115, 120, 125, 130, 140])
    while True:
        i, j = r.sample(range(1, 9), 2)
        rel, eq = par_rel(i, j)
        if rel and rel != 'сыбайлас' and NAMES[i][0] != NAMES[j][0] or rel == 'вертикаль': break
    sec_val = lambda k: phi if NAMES[k][1] % 2 == 0 else 180 - phi
    x = sec_val(i); ans = sec_val(j)
    q = f'Суретте $a\\parallel b$, $c$ — қиюшы, $\\angle {i}={d(x)}$. $\\angle {j}$-ні табыңыз.'
    e = f'$\\angle {i}$ мен $\\angle {j}$ — {rel} бұрыштар, ' + ('сондықтан олар тең: $\\angle ' + str(j) + '=' + d(ans) + '$.' if eq else f'олардың қосындысы $180^\\circ$: $\\angle {j}=180^\\circ-{d(x)}={d(ans)}$.')
    return mk('A', TB, q, ans, [(180 - ans, 'Тең бұрыш пен қосындысы 180° бұрыш шатастырылған'), (abs(90 - ans) or None, 'Қосындысы 90° деп алынған'),
              (360 - ans, '360°-тан азайтылған'), (Q(ans, 2), 'Бұрыш екіге бөлінген')], e, F_PAR, fmt=D, img=par_fig(phi))
@T('B', 2)
def par_sum(r):
    phi = r.choice([35, 40, 50, 55, 65, 70, 75, 105, 110, 115, 125, 130, 140, 145])
    pairs = [(i, j) for i in range(1, 9) for j in range(i + 1, 9) if par_rel(i, j)[1] and par_rel(i, j)[0]]
    i, j = r.choice(pairs); rel = par_rel(i, j)[0]
    v = phi if NAMES[i][1] % 2 == 0 else 180 - phi
    k = r.choice([m for m in range(1, 9) if (NAMES[m][1] % 2) != (NAMES[i][1] % 2)])
    q = f'Суретте $a\\parallel b$, $c$ — қиюшы, $\\angle {i}+\\angle {j}={d(2 * v)}$. $\\angle {k}$-ні табыңыз.'
    return mk('B', TB, q, 180 - v, [(v, f'∠{k} бұрышы ∠{i}-ге тең деп алынған'), (2 * v, 'Қосынды бір бұрыш деп алынған'), (abs(180 - 2 * v) or None, 'Қосынды 180°-тан азайтылған'),
              (360 - 2 * v, '360°-тан қосынды азайтылған')],
              f'$\\angle {i}$ мен $\\angle {j}$ — {rel} бұрыштар, олар тең: ${d(v)}$. $\\angle {k}$ оларға сыбайлас (немесе тұстас): $180^\\circ-{d(v)}={d(180 - v)}$.',
              F_PAR, fmt=D, img=par_fig(phi))
@T('B')
def co_diff(r):
    dd = r.choice(range(10, 121, 2)); big = (180 + dd) // 2
    q = f'Екі параллель түзуді қиюшымен қиғанда пайда болған ішкі тұстас бұрыштардың бірі екіншісінен ${d(dd)}$-қа артық. Кіші бұрышты табыңыз.'
    return mk('B', TB, q, 180 - big, [(big, 'Үлкен бұрыш табылған'), (Q(180 - dd, 1), 'Айырма 180°-тан азайтылып, екіге бөлінбеген'),
              ((90 - dd) / 2 if dd < 90 else None, 'Тұстас бұрыштардың қосындысы 90° деп алынған'), (Q(dd, 2), 'Айырманың жартысы алынған')],
              f'Ішкі тұстас бұрыштардың қосындысы $180^\\circ$: $x+x+{dd}^\\circ=180^\\circ\\Rightarrow x={d(180 - big)}$.', F_PAR, fmt=D)
@T('A', 2)
def dms_adj(r):
    dg = r.randint(21, 158); m = r.randint(1, 59)
    q = f'Бұрыш ${dg}^\\circ{m:02d}\'$-қа тең. Оның сыбайлас бұрышын табыңыз.'
    fm = lambda v: v
    ans = dms(179 - dg, 60 - m)
    return mk('A', TB, q, ans, [(dms(180 - dg, 60 - m), '1° минутқа айналдырылмай, 60′-тан минут азайтылған'),
              (dms(180 - dg, m), 'Минут бөлігі азайтылмай, сол күйі қалдырылған'), (dms(179 - dg, 100 - m) if 100 - m < 100 else None, '1° = 100′ деп алынған'),
              (dms(179 - dg, 59 - m) if m < 59 else None, 'Минуттарды азайтуда қате')],
              f'$180^\\circ=179^\\circ60\'$. $179^\\circ60\'-{dg}^\\circ{m:02d}\'={179 - dg}^\\circ{60 - m:02d}\'$.', F_ANG, fmt=fm)
@T('B')
def dms_sum(r):
    a, b = r.randint(15, 80), r.randint(15, 80); ma, mb = r.randint(25, 59), r.randint(25, 59)
    if ma + mb < 61: raise Skip
    s, sm = a + b + 1, ma + mb - 60
    kind = pick(r, 'sum', 'adj')
    if kind == 'sum':
        q = f'$\\angle AOC={a}^\\circ{ma:02d}\'$, $\\angle COB={b}^\\circ{mb:02d}\'$ ($OC$ сәулесі $\\angle AOB$-ның ішінде). $\\angle AOB$-ны табыңыз.'
        ans = dms(s, sm); W = [(dms(a + b, sm), '60′ = 1° градусқа қосылмаған'), (f"${a + b}^\\circ{ma + mb}'$", '60′-тан асқан минуттар градусқа айналдырылмаған'),
                              (dms(a + b + 1, ma + mb - 100) if ma + mb >= 100 else dms(a + b, ma + mb - 40), '1° = 100′ деп алынған')]
        e = f'${a}^\\circ{ma:02d}\'+{b}^\\circ{mb:02d}\'={a + b}^\\circ{ma + mb}\'={s}^\\circ{sm:02d}\'$ ($60\'=1^\\circ$).'
    else:
        if s >= 180: raise Skip
        q = f'Екі бұрыш ${a}^\\circ{ma:02d}\'$ және ${b}^\\circ{mb:02d}\'$. Олардың қосындысына сыбайлас бұрышты табыңыз.'
        ans = dms(179 - s, 60 - sm) if sm else dms(180 - s, 0)
        W = [(dms(s, sm), 'Қосындының өзі табылған'), (dms(180 - (a + b), (60 - (ma + mb - 60)) % 60), '60′ градусқа айналдырылмаған'),
             (dms(180 - s, sm) if sm else dms(180 - s, 30), 'Минуттар азайтылмаған')]
        e = f'Қосындысы ${s}^\\circ{sm:02d}\'$. $179^\\circ60\'-{s}^\\circ{sm:02d}\'$ = {ans}.'
    return mk('B', TB, q, ans, W, e, F_ANG, fmt=lambda v: v)
@T('B')
def points_count(r):
    n = r.randint(4, 12); kind = r.choice(['seg', 'ray', 'lines'])
    if kind == 'seg':
        q = f'Түзудің бойында ${n}$ нүкте белгіленген. Ұштары осы нүктелерде жататын неше кесінді бар?'
        return mk('B', TB, q, n * (n - 1) // 2, [(n * (n - 1), 'Әр кесінді екі рет саналған'), (n - 1, 'Тек көрші нүктелер арасындағы кесінділер саналған'),
                  (n * (n + 1) // 2, 'n(n+1)/2 формуласы алынған'), (n, 'Нүктелер саны алынған')],
                  f'Әр жұп нүкте бір кесінді береді: $\\dfrac{{n(n-1)}}{{2}}=\\dfrac{{{n}\\cdot{n - 1}}}{{2}}={n * (n - 1) // 2}$.', r'C_n^2=\dfrac{n(n-1)}{2}', fmt=M)
    if kind == 'ray':
        q = f'Түзудің бойында ${n}$ нүкте белгіленген. Басы осы нүктелерде болатын, сол түзудің бойында жатқан неше сәуле бар?'
        return mk('B', TB, q, 2 * n, [(n, 'Әр нүктеден бір ғана сәуле саналған'), (2 * n - 2, 'Шеткі нүктелердің сәулелері ескерілмеген'),
                  (n * (n - 1) // 2, 'Кесінділер саны есептелген'), (n * (n - 1), 'Нүкте жұптары саналған')],
                  f'Әр нүктеден түзу бойымен қарама-қарсы екі сәуле шығады: $2\\cdot{n}={2 * n}$.', r'2n', fmt=M)
    q = f'Жазықтықта ${n}$ түзу жүргізілген, олардың ешқайсысы параллель емес және ешбір үшеуі бір нүктеден өтпейді. Неше қиылысу нүктесі бар?'
    return mk('B', TB, q, n * (n - 1) // 2, [(n * (n - 1), 'Әр нүкте екі рет саналған'), (n - 1, 'Бір түзудегі қиылысулар ғана саналған'),
              (2 * n, 'Әр түзуге екі нүктеден алынған'), (n * (n + 1) // 2, 'n(n+1)/2 алынған')],
              f'Әр жұп түзу бір нүктеде қиылысады: $\\dfrac{{{n}\\cdot{n - 1}}}{{2}}={n * (n - 1) // 2}$.', r'\dfrac{n(n-1)}{2}', fmt=M)
@T('C')
def vert_pairs(r):
    n = r.randint(3, 9)
    q = f'Бір нүкте арқылы ${n}$ түзу жүргізілген. Жайыңқы емес бұрыштардан неше вертикаль бұрыштар жұбы пайда болады?'
    return mk('C', TB, q, n * (n - 1), [(n * (n - 1) // 2, 'Тек түзулер жұптары саналған'), (n, 'Түзулер саны алынған'), (2 * n, 'Әр түзуге 2 жұп алынған'),
              (n * n, 'n² алынған')],
              f'${n}$ түзу ${2 * n}$ сәуле береді. Жайыңқы емес бұрыштар саны: $C_{{{2 * n}}}^2-{n}={2 * n * (n - 1)}$. Олар жұп-жұбымен вертикаль болады: ${2 * n * (n - 1)}:2={n * (n - 1)}$.',
              r'n(n-1)', fmt=M)
@T('A')
def seg_line(r):
    a, b = r.sample(range(3, 40), 2)
    if r.random() < .5:
        q = f'$A$, $B$, $C$ нүктелері бір түзудің бойында жатыр, $B$ нүктесі $A$ мен $C$-ның арасында. $AB={a}$ см, $BC={b}$ см. $AC$-ны табыңыз (см).'
        return mk('A', TB, q, a + b, [(abs(a - b), 'Айырма алынған'), (Q(a + b, 2), 'Қосынды екіге бөлінген'), (2 * (a + b), 'Екі еселенген'), (a * b, 'Көбейтілген')],
                  f'$AC=AB+BC={a}+{b}={a + b}$ см.', r'AC=AB+BC', fmt=M)
    a, b = max(a, b), min(a, b)
    q = f'$C$ нүктесі $AB$ кесіндісінің бойында жатыр. $AB={a}$ см, $AC={b}$ см. $CB$-ны табыңыз (см).'
    return mk('A', TB, q, a - b, [(a + b, 'Қосылған'), (Q(a, 2), 'AB кесіндісінің жартысы алынған'), (b, 'AC алынған'), (Q(a - b, 2), 'Айырма екіге бөлінген')],
              f'$CB=AB-AC={a}-{b}={a - b}$ см.', r'AB=AC+CB', fmt=M)
@T('B')
def seg_mid(r):
    L_ = r.choice(range(8, 61, 2)); x = r.randint(2, L_ - 2)
    if r.random() < .5:
        q = f'$B$ нүктесі $AC$ кесіндісінде жатыр. $M$ — $AB$-ның, $N$ — $BC$-ның ортасы. $AC={L_}$ см, $AB={x}$ см. $MN$-ді табыңыз (см).'
        return mk('B', TB, q, Q(L_, 2), [(L_ - x, 'BC табылған'), (Q(x, 2), 'AM табылған'), (L_, 'AC-ның өзі алынған'), (Q(L_ - x, 2), 'NC табылған'), (Q(L_, 4), 'Төрт бөлікке бөлінген')],
                  f'$MN=MB+BN=\\dfrac{{AB}}{{2}}+\\dfrac{{BC}}{{2}}=\\dfrac{{AC}}{{2}}={L_ // 2}$ см ($AB$ мәні жауапқа әсер етпейді).', r'MN=\dfrac{AC}{2}', fmt=M)
    m = r.randint(3, 30)
    q = f'$B$ нүктесі $AC$ кесіндісінде жатыр. $AB$ және $BC$ кесінділерінің орталарының арақашықтығы ${m}$ см. $AC$-ны табыңыз (см).'
    return mk('B', TB, q, 2 * m, [(m, 'Орталардың арақашықтығы алынған'), (Q(m, 2), 'Екіге бөлінген'), (4 * m, 'Төрт еселенген'), (3 * m, 'Үш еселенген')],
              f'$MN=\\dfrac{{AC}}{{2}}\\Rightarrow AC=2\\cdot{m}={2 * m}$ см.', r'MN=\dfrac{AC}{2}', fmt=M)
@T('A')
def ray_in(r):
    x = r.randint(60, 175); y = r.randint(15, x - 10)
    if r.random() < .55:
        q = f'$OC$ сәулесі $\\angle AOB$-ның ішінен өтеді. $\\angle AOB={d(x)}$, $\\angle AOC={d(y)}$. $\\angle COB$-ны табыңыз.'
        return mk('A', TB, q, x - y, [(x + y, 'Бұрыштар қосылған'), (180 - y, 'Сыбайлас бұрыш алынған'), (Q(x, 2), 'Биссектриса деп қарастырылған'), (180 - x + y, 'Сыбайлас бұрыштан азайтылған')],
                  f'$\\angle COB=\\angle AOB-\\angle AOC={x}^\\circ-{y}^\\circ={d(x - y)}$.', r'\angle AOB=\angle AOC+\angle COB', fmt=D)
    q = f'$OC$ сәулесі $\\angle AOB$-ның ішінен өтеді, $\\angle AOB={d(x)}$, $\\angle AOC={d(y)}$. $\\angle AOC$ мен $\\angle COB$ бұрыштарының биссектрисалары арасындағы бұрышты табыңыз.'
    return mk('B' if False else 'A', TB, q, Q(x, 2), [(Q(y, 2), 'Тек ∠AOC-ның жартысы алынған'), (Q(x - y, 2), 'Тек ∠COB-ның жартысы алынған'), (x - y, '∠COB табылған'), (Q(180 - x, 2), 'Сыбайлас бұрыштың жартысы')],
              f'Ізделген бұрыш $\\dfrac{{\\angle AOC}}{{2}}+\\dfrac{{\\angle COB}}{{2}}=\\dfrac{{\\angle AOB}}{{2}}=' + L(Q(x, 2)) + '^\\circ$.', r'\dfrac{\angle AOB}{2}', fmt=D)
@T('A')
def ang_type(r):
    x = r.choice(list(range(5, 90, 3)) + [90, 180] + list(range(93, 178, 4)))
    names = {'s': 'Сүйір бұрыш', 't': 'Тік бұрыш', 'd': 'Доғал бұрыш', 'j': 'Жазыңқы бұрыш'}
    c = 's' if x < 90 else 't' if x == 90 else 'd' if x < 180 else 'j'
    note = {'s': 'Сүйір бұрыш 90°-тан кіші', 't': 'Тік бұрыш дәл 90°', 'd': 'Доғал бұрыш 90° мен 180° аралығында', 'j': 'Жазыңқы бұрыш дәл 180°'}
    q = f'${d(x)}$-қа тең бұрыш қалай аталады?'
    return txt('A', TB, q, names[c], [(names[k], note[k]) for k in 'stdj' if k != c],
               f'${d(x)}$: ' + {'s': '$0^\\circ<\\alpha<90^\\circ$ — сүйір', 't': '$\\alpha=90^\\circ$ — тік', 'd': '$90^\\circ<\\alpha<180^\\circ$ — доғал', 'j': '$\\alpha=180^\\circ$ — жазыңқы'}[c] + '.')

# ====================== ҮШБҰРЫШ ТҮРЛЕРІ ======================
@T('A', 2)
def tri_third(r):
    a = r.randint(15, 120); b = r.randint(15, 165 - a)
    N = letters(r)
    q = f'${N[0]}{N[1]}{N[2]}$ үшбұрышында $\\angle {N[0]}={d(a)}$, $\\angle {N[1]}={d(b)}$. $\\angle {N[2]}$-ні табыңыз.'
    img = None
    if r.random() < .35:
        A, B, C = tri_pts(*_sides_from_angles(a, b))
        img = fig_triangle(A, B, C, names=N[0] + N[1] + N[2], angles={N[0]: f'{a}°', N[1]: f'{b}°', N[2]: '?'})
    return mk('A', TU, q, 180 - a - b, [(180 - a, 'Бір бұрыш қана азайтылған'), (360 - a - b, 'Қосынды 360° деп алынған'), (a + b, 'Сыртқы бұрыш табылған'),
              (90 - a - b if a + b < 90 else None, 'Қосынды 90° деп алынған')],
              f'$\\angle {N[2]}=180^\\circ-{a}^\\circ-{b}^\\circ={d(180 - a - b)}$.', F_TRI, fmt=D, img=img)
def _sides_from_angles(a, b):
    c = 180 - a - b
    return (float(SIN(a)), float(SIN(b)), float(SIN(c)))   # BC~sinA, AC~sinB, AB~sinC
@T('A')
def tri_ratio(r):
    m = sorted(r.sample(range(1, 10), 3))
    if 180 % sum(m) or math.gcd(math.gcd(*m), 1) != 1: raise Skip
    k = 180 // sum(m); ask = r.choice(['үлкенін', 'кішісін'])
    ans = k * (m[2] if ask == 'үлкенін' else m[0])
    q = f'Үшбұрыштың бұрыштары ${m[0]}:{m[1]}:{m[2]}$ қатынасындай. Бұрыштарының ең {ask} табыңыз.'
    return mk('A', TU, q, ans, [(k * (m[0] if ask == 'үлкенін' else m[2]), ('Ең кіші' if ask == 'үлкенін' else 'Ең үлкен') + ' бұрыш табылған'), (k * m[1], 'Ортаңғы бұрыш табылған'),
              (k, 'Бір бөлік қана табылған'), (Q(360 * (m[2] if ask == 'үлкенін' else m[0]), sum(m)), 'Қосынды 360° деп алынған')],
              f'${sum(m)}x=180^\\circ\\Rightarrow x={d(k)}$. Бұрыштары: ${d(k * m[0])},\\ {d(k * m[1])},\\ {d(k * m[2])}$.', F_TRI, fmt=D)
@T('A')
def tri_class(r):
    a = r.randint(20, 100); b = r.randint(10, 170 - a - 10); c = 180 - a - b
    if len({a, b, c}) < 3: raise Skip
    mx = max(a, b, c); kind = 'Сүйірбұрышты' if mx < 90 else 'Тікбұрышты' if mx == 90 else 'Доғалбұрышты'
    q = f'Үшбұрыштың екі бұрышы ${d(a)}$ және ${d(b)}$. Үшбұрыштың түрін анықтаңыз.'
    allk = {'Сүйірбұрышты': 'Үш бұрышы да сүйір болуы керек', 'Тікбұрышты': 'Бір бұрышы дәл 90° болуы керек', 'Доғалбұрышты': 'Бір бұрышы 90°-тан үлкен болуы керек',
            'Теңбүйірлі': 'Үшбұрыштың тең бұрыштары жоқ'}
    return txt('A', TU, q, kind, [(k, v) for k, v in allk.items() if k != kind],
               f'Үшінші бұрыш: $180^\\circ-{a}^\\circ-{b}^\\circ={d(c)}$. Ең үлкен бұрышы ${d(mx)}$ → {kind.lower()} үшбұрыш.', F_TRI)
@T('A', 2)
def tri_ext(r):
    a = r.randint(20, 100); b = r.randint(20, 160 - a)
    if r.random() < .5:
        q = f'$ABC$ үшбұрышының $C$ төбесіндегі сыртқы бұрышы ${d(a + b)}$, $\\angle A={d(a)}$. $\\angle B$-ны табыңыз.'
        return mk('A', TU, q, b, [(180 - a - b, 'C төбесіндегі ішкі бұрыш табылған'), (a + b + a, 'Бұрыштар қосылған'), (180 - b if 180 - b != a + b else None, 'Сыбайлас бұрыш алынған'),
                  (abs(180 - (a + b) - a), 'Ішкі бұрыштан ∠A азайтылған')],
                  f'Сыртқы бұрыш онымен сыбайлас емес екі ішкі бұрыштың қосындысына тең: $\\angle B={a + b}^\\circ-{a}^\\circ={d(b)}$.', F_TRI, fmt=D)
    q = f'$ABC$ үшбұрышында $\\angle A={d(a)}$, $\\angle B={d(b)}$. $C$ төбесіндегі сыртқы бұрышты табыңыз.'
    return mk('A', TU, q, a + b, [(180 - a - b, 'Ішкі C бұрышы табылған'), (360 - a - b, '360°-тан азайтылған'), (abs(a - b), 'Айырма алынған'), (180 - a, 'A-ға сыбайлас бұрыш алынған')],
              f'Сыртқы бұрыш $=\\angle A+\\angle B={a}^\\circ+{b}^\\circ={d(a + b)}$.', F_TRI, fmt=D)
@T('A', 2)
def iso_angles(r):
    if r.random() < .5:
        v = r.choice(range(10, 171, 2))
        q = f'Теңбүйірлі үшбұрыштың төбесіндегі бұрышы ${d(v)}$. Табанындағы бұрышын табыңыз.'
        return mk('A', TU, q, (180 - v) // 2, [(180 - v, 'Екіге бөлінбеген'), (Q(v, 2), 'Төбедегі бұрыш екіге бөлінген'), (180 - 2 * v if v < 90 else None, 'Табандағы бұрыш пен төбедегі бұрыш шатастырылған'),
                  (90 - v // 2 + 10, 'Есептеу қатесі')],
                  f'Табанындағы бұрыштар тең: $\\dfrac{{180^\\circ-{v}^\\circ}}{{2}}={d((180 - v) // 2)}$.', F_TRI, fmt=D)
    b = r.randint(10, 89)
    q = f'Теңбүйірлі үшбұрыштың табанындағы бұрышы ${d(b)}$. Төбесіндегі бұрышын табыңыз.'
    return mk('A', TU, q, 180 - 2 * b, [(180 - b, 'Табандағы бір бұрыш қана азайтылған'), (Q(180 - b, 2), 'Табандағы бұрыш төбедегі бұрыш деп алынған'), (2 * b, 'Табандағы бұрыштар қосылған'),
              (90 - b if 90 - b != 180 - 2 * b else None, 'Тікбұрышты үшбұрыш деп алынған')],
              f'$180^\\circ-2\\cdot{b}^\\circ={d(180 - 2 * b)}$.', F_TRI, fmt=D)
@T('B')
def iso_obtuse(r):
    x = r.choice(range(92, 177, 2))
    q = f'Теңбүйірлі үшбұрыштың бір бұрышы ${d(x)}$. Оның қалған бұрыштарының біреуін табыңыз.'
    return mk('B', TU, q, (180 - x) // 2, [(x, 'Доғал бұрыш табанда да бар деп алынған (бұл мүмкін емес)'), (180 - x, 'Екіге бөлінбеген'), (Q(x, 2), 'Берілген бұрыш екіге бөлінген'),
              (90 - (180 - x) // 2 if 90 - (180 - x) // 2 > 0 else None, '90°-тан азайтылған')],
              f'Доғал бұрыш тек төбеде болады (табанындағы екі бұрыш доғал бола алмайды). Табанындағы бұрыш: $\\dfrac{{180^\\circ-{x}^\\circ}}{{2}}={d((180 - x) // 2)}$.', F_TRI, fmt=D)
@T('C')
def iso_ambig(r):
    x = r.choice([v for v in range(20, 89, 2) if v != 60])
    a1, a2 = x, 180 - 2 * x
    q = f'Теңбүйірлі үшбұрыштың бір бұрышы ${d(x)}$. Оның төбесіндегі бұрышы қандай болуы мүмкін?'
    c = f'${d(a1)}$ немесе ${d(a2)}$'
    return txt('C', TU, q, c, [(f'тек ${d(a2)}$', 'Берілген бұрыштың төбеде болу жағдайы ескерілмеген'), (f'тек ${d(a1)}$', 'Берілген бұрыштың табанда болу жағдайы ескерілмеген'),
               (f'${d(a1)}$ немесе ${L(Q(180 - x, 2))}^\\circ$', 'Табандағы бұрыш дұрыс есептелмеген')],
               f'1) ${d(x)}$ — төбедегі бұрыш; 2) ${d(x)}$ — табандағы бұрыш, онда төбедегі бұрыш $180^\\circ-2\\cdot{x}^\\circ={d(a2)}$. Екі жағдай да мүмкін.', F_TRI)
@T('A')
def equi(r):
    if r.random() < .5:
        a = r.randint(3, 40)
        q = f'Теңқабырғалы үшбұрыштың периметрі ${3 * a}$ см. Қабырғасын табыңыз (см).'
        return mk('A', TU, q, a, [(Q(3 * a, 2), 'Екіге бөлінген'), (Q(3 * a, 4), 'Төртке бөлінген'), (9 * a, 'Үшке көбейтілген'), (3 * a - 3, 'Есептеу қатесі')],
                  f'$P=3a\\Rightarrow a={3 * a}:3={a}$ см.', r'P=3a', fmt=M)
    a = r.randint(3, 40)
    q = f'Теңқабырғалы үшбұрыштың қабырғасы ${a}$ см. Периметрін табыңыз (см).'
    return mk('A', TU, q, 3 * a, [(2 * a, 'Екі қабырға ғана қосылған'), (4 * a, 'Төрт қабырға алынған'), (a * a, 'Квадратқа шығарылған'), (Q(3 * a, 2), 'Жартылай периметр')],
              f'$P=3a=3\\cdot{a}={3 * a}$ см.', r'P=3a', fmt=M)
@T('A')
def right_acute(r):
    x = r.randint(5, 85)
    if x == 45: raise Skip
    q = f'Тікбұрышты үшбұрыштың бір сүйір бұрышы ${d(x)}$. Екінші сүйір бұрышын табыңыз.'
    return mk('A', TU, q, 90 - x, [(180 - x, 'Тік бұрыш ескерілмеген'), (x, 'Сүйір бұрыштар тең деп алынған'), (180 - 90 - x + 90, '90° азайтылмаған'), (Q(180 - x, 2), 'Теңбүйірлі деп есептелген')],
              f'Сүйір бұрыштардың қосындысы $90^\\circ$: $90^\\circ-{x}^\\circ={d(90 - x)}$.', r'\alpha+\beta=90^\circ', fmt=D)
@T('B')
def right_diff(r):
    dd = r.choice(range(4, 81, 2)); big = (90 + dd) // 2
    q = f'Тікбұрышты үшбұрыштың сүйір бұрыштарының айырмасы ${d(dd)}$. Үлкен сүйір бұрышын табыңыз.'
    return mk('B', TU, q, big, [(90 - big, 'Кіші сүйір бұрыш табылған'), ((180 + dd) // 2, 'Қосынды 180° деп алынған'), (90 - dd, 'Айырма 90°-тан азайтылған'), (90 + dd, 'Екіге бөлінбеген')],
              f'$x+(x+{dd}^\\circ)=90^\\circ\\Rightarrow x={d(90 - big)}$, үлкені ${d(big)}$.', r'\alpha+\beta=90^\circ', fmt=D)
@T('B')
def tri_rel(r):
    k = r.choice([2, 3, 4]); dd = r.choice(range(-30, 41, 5))
    A = Q(180 - dd, k + 2)
    if A.q != 1 or A <= 0 or A + dd <= 0: raise Skip
    B, C = k * A, A + dd
    s = f'+{dd}' if dd > 0 else (f'-{-dd}' if dd < 0 else '')
    if dd == 0: raise Skip
    q = f'$ABC$ үшбұрышында $\\angle B$ бұрышы $\\angle A$-дан ${k}$ есе үлкен, ал $\\angle C=\\angle A{s}^\\circ$. $\\angle B$-ны табыңыз.'
    return mk('B', TU, q, B, [(A, '∠A табылған'), (C, '∠C табылған'), (Q(180, k + 2) * k, 'Қосылғыш ескерілмеген'), (B + 2 * dd, 'Таңба қате ескерілген')],
              f'$x+{k}x+x{s}^\\circ=180^\\circ\\Rightarrow x={d(A)}$, $\\angle B={k}\\cdot{A}^\\circ={d(B)}$.', F_TRI, fmt=D)
@T('C', 2)
def bis_angle(r):
    C = r.choice(range(20, 161, 2))
    if r.random() < .6:
        q = f'$ABC$ үшбұрышында $\\angle C={d(C)}$. $A$ және $B$ бұрыштарының биссектрисалары $O$ нүктесінде қиылысады. $\\angle AOB$-ны табыңыз.'
        return mk('C', TU, q, 90 + C // 2, [(90 - C // 2, 'Биссектрисалар арасындағы сыбайлас бұрыш алынған'), (180 - C, '∠A+∠B табылған'), (Q(180 - C, 2), '∠A/2+∠B/2 ғана табылған'),
                  (180 - C // 2, '90° орнына 180° алынған')],
                  f'$\\angle OAB+\\angle OBA=\\dfrac{{180^\\circ-{C}^\\circ}}{{2}}={d((180 - C) // 2)}$, $\\angle AOB=180^\\circ-{d((180 - C) // 2)}={d(90 + C // 2)}$.',
                  r'\angle AOB=90^\circ+\dfrac{\angle C}{2}', fmt=D)
    phi = 90 + C // 2
    q = f'$ABC$ үшбұрышында $A$ және $B$ бұрыштарының биссектрисалары ${d(phi)}$ бұрыш жасап қиылысады. $\\angle C$-ны табыңыз.'
    return mk('C', TU, q, C, [(180 - phi, 'Сыбайлас бұрыш алынған'), (phi - 90, '2-ге көбейтілмеген'), (2 * (180 - phi), 'Формула қате қолданылған'), (180 - C, '∠A+∠B табылған')],
              f'$\\angle AOB=90^\\circ+\\dfrac{{\\angle C}}{{2}}\\Rightarrow \\angle C=2({phi}^\\circ-90^\\circ)={d(C)}$.', r'\angle AOB=90^\circ+\dfrac{\angle C}{2}', fmt=D)
@T('C')
def tri_ap(r):
    dd = r.randint(3, 55)
    ask = r.choice(['кіші', 'үлкен'])
    ans = 60 - dd if ask == 'кіші' else 60 + dd
    q = f'Үшбұрыштың бұрыштары арифметикалық прогрессия құрайды, айырмасы ${d(dd)}$. Ең {ask} бұрышын табыңыз.'
    return mk('C', TU, q, ans, [(60, 'Ортаңғы бұрыш табылған'), (120 - ans, ('Ең үлкен' if ask == 'кіші' else 'Ең кіші') + ' бұрыш табылған'), (60 - 2 * dd if ask == 'кіші' else 60 + 2 * dd, 'Айырма екі рет қосылған/азайтылған'),
              (Q(180 - dd, 3), 'Ортаңғы бұрыш 60° екені ескерілмеген')],
              f'$(x-{dd}^\\circ)+x+(x+{dd}^\\circ)=180^\\circ\\Rightarrow x=60^\\circ$. Бұрыштары: ${d(60 - dd)},\\ 60^\\circ,\\ {d(60 + dd)}$.', F_TRI, fmt=D)
@T('B')
def sides_order(r):
    a = r.randint(25, 100); b = r.randint(15, 150 - a); c = 180 - a - b
    if len({a, b, c}) < 3: raise Skip
    side = {'A': 'BC', 'B': 'AC', 'C': 'AB'}
    order = sorted('ABC', key=lambda k: {'A': a, 'B': b, 'C': c}[k])
    corr = '$' + '<'.join(side[k] for k in order) + '$'
    import itertools
    perms = ['$' + '<'.join(side[k] for k in p) + '$' for p in itertools.permutations('ABC')]
    rev = '$' + '<'.join(side[k] for k in reversed(order)) + '$'
    W = [(rev, 'Кері рет: үлкен бұрышқа қарсы үлкен қабырға жатады')] + [(p, 'Бұрыштар мен оларға қарсы жатқан қабырғалар шатастырылған') for p in perms if p not in (corr, rev)]
    q = f'$ABC$ үшбұрышында $\\angle A={d(a)}$, $\\angle B={d(b)}$. Қабырғаларын өсу ретімен көрсетіңіз.'
    return txt('B', TU, q, corr, W[:1] + r.sample(W[1:], 2),
               f'$\\angle C={d(c)}$. Үшбұрышта үлкен бұрышқа қарсы үлкен қабырға жатады: $\\angle A$-ға қарсы $BC$, $\\angle B$-ға қарсы $AC$, $\\angle C$-ға қарсы $AB$.', r'a>b\Leftrightarrow\alpha>\beta')
@T('C')
def ext_ratio(r):
    m = sorted(r.sample(range(2, 12), 3))
    s = sum(m)
    if 360 % s: raise Skip
    k = 360 // s; ext = [k * x for x in m]
    if any(e >= 180 for e in ext): raise Skip
    ints = [180 - e for e in ext]
    q = f'Үшбұрыштың сыртқы бұрыштары (әр төбеде біреуден) ${m[0]}:{m[1]}:{m[2]}$ қатынасындай. Үшбұрыштың ең үлкен ішкі бұрышын табыңыз.'
    return mk('C', TU, q, max(ints), [(max(ext), 'Ең үлкен сыртқы бұрыш алынған'), (min(ints), 'Ең кіші ішкі бұрыш алынған'), (Q(180 * max(m), s), 'Ішкі бұрыштар сол қатынаста деп алынған'),
              (min(ext), 'Ең кіші сыртқы бұрыш алынған')],
              f'Сыртқы бұрыштардың қосындысы $360^\\circ$: ${s}x=360^\\circ$, $x={d(k)}$. Сыртқы бұрыштары ${d(ext[0])}, {d(ext[1])}, {d(ext[2])}$. Ең кіші сыртқы бұрышқа ең үлкен ішкі бұрыш сәйкес: $180^\\circ-{d(min(ext))}={d(max(ints))}$.',
              r'\alpha_{\text{сырт}}+\beta_{\text{сырт}}+\gamma_{\text{сырт}}=360^\circ', fmt=D)

# ====================== ҮШБҰРЫШ ТЕҢСІЗДІГІ ======================
def ok3(a, b, c): return a + b > c and a + c > b and b + c > a
@T('A', 2)
def ineq_triple(r):
    def tri():
        while True:
            t = sorted(r.sample(range(2, 25), 3))
            if ok3(*t): return t
    def bad():
        a, b = sorted(r.sample(range(2, 15), 2)); c = a + b + r.choice([0, 0, 1, 2, 3])
        return [a, b, c]
    good = tri(); bs = []
    while len(bs) < 3:
        t = bad()
        if t not in bs: bs.append(t)
    fm = lambda t: f'${t[0]};\\ {t[1]};\\ {t[2]}$'
    W = [(fm(t), f'${t[0]}+{t[1]}' + ('=' if t[0] + t[1] == t[2] else '<') + f'{t[2]}$ — теңсіздік орындалмайды') for t in bs]
    q = 'Қай кесінділерден үшбұрыш құруға болады?'
    return txt('A', TI, q, fm(good), W, f'Ең үлкен қабырға қалған екеуінің қосындысынан кіші болуы керек: ${good[0]}+{good[1]}={good[0] + good[1]}>{good[2]}$.', F_INE)
@T('B', 2)
def ineq_count(r):
    a, b = r.sample(range(2, 30), 2)
    lo, hi = abs(a - b), a + b; ans = hi - lo - 1
    q = f'Үшбұрыштың екі қабырғасы ${a}$ және ${b}$. Үшінші қабырғасы бүтін сан болса, оның неше мәні болуы мүмкін?'
    return mk('B', TI, q, ans, [(hi - lo + 1, 'Шеткі мәндер де қосылған'), (hi - lo, 'Бір шеті қосылған'), (hi - 1, 'Тек жоғарғы шекара ескерілген'), (ans - 2, 'Шекаралар екі рет алынып тасталған')],
              f'${lo}<c<{hi}$. Бүтін мәндері: ${lo + 1},\\ \\dots,\\ {hi - 1}$ — барлығы ${ans}$.', F_INE, fmt=M)
@T('A', 2)
def ineq_bound(r):
    a, b = r.sample(range(2, 40), 2); lo, hi = abs(a - b), a + b
    if r.random() < .5:
        q = f'Үшбұрыштың екі қабырғасы ${a}$ және ${b}$. Үшінші қабырғасының ең үлкен бүтін мәнін табыңыз.'
        return mk('A', TI, q, hi - 1, [(hi, 'Қатаң теңсіздік ескерілмеген (a + b болмайды)'), (lo + 1, 'Ең кіші мәні табылған'), (hi + 1, 'Шекарадан асып кеткен'), (max(a, b), 'Үлкен қабырға алынған')],
                  f'$c<{a}+{b}={hi}$, ең үлкен бүтін мәні ${hi - 1}$.', F_INE, fmt=M)
    if lo == 0: raise Skip
    q = f'Үшбұрыштың екі қабырғасы ${a}$ және ${b}$. Үшінші қабырғасының ең кіші бүтін мәнін табыңыз.'
    return mk('A', TI, q, lo + 1, [(lo, 'Қатаң теңсіздік ескерілмеген (|a − b| болмайды)'), (hi - 1, 'Ең үлкен мәні табылған'), (lo - 1 if lo > 1 else None, 'Шекарадан кем'), (min(a, b), 'Кіші қабырға алынған')],
              f'$c>|{a}-{b}|={lo}$, ең кіші бүтін мәні ${lo + 1}$.', F_INE, fmt=M)
@T('A')
def ineq_which(r):
    a, b = r.sample(range(3, 30), 2); lo, hi = abs(a - b), a + b
    good = r.randint(lo + 1, hi - 1)
    W = [(hi, 'a + b-ға тең: үшбұрыш болмайды'), (lo, '|a − b|-ға тең: үшбұрыш болмайды'), (hi + r.randint(1, 6), 'a + b-дан үлкен'), (max(1, lo - r.randint(1, 3)) if lo > 1 else None, '|a − b|-дан кіші')]
    q = f'Үшбұрыштың екі қабырғасы ${a}$ см және ${b}$ см. Үшінші қабырғасы қандай болуы мүмкін (см)?'
    return mk('A', TI, q, good, W, f'${lo}<c<{hi}$ болуы керек, тек ${good}$ сәйкес келеді.', F_INE, fmt=M)
@T('B', 2)
def iso_per(r):
    a, b = r.sample(range(2, 30), 2)
    sm, bg = min(a, b), max(a, b)
    if 2 * sm > bg: raise Skip
    q = f'Теңбүйірлі үшбұрыштың екі қабырғасы ${sm}$ және ${bg}$. Периметрін табыңыз.'
    return mk('B', TI, q, 2 * bg + sm, [(2 * sm + bg, f'${sm}+{sm}\\le{bg}$: мұндай үшбұрыш жоқ'), (sm + bg, 'Екі қабырға ғана қосылған'), (2 * (sm + bg), 'Төрт қабырға қосылған'),
              (3 * bg, 'Теңқабырғалы деп алынған')],
              f'Бүйір қабырғасы ${sm}$ болса, ${sm}+{sm}\\le{bg}$ — үшбұрыш теңсіздігі орындалмайды. Сондықтан бүйір қабырғасы ${bg}$: $P={bg}+{bg}+{sm}={2 * bg + sm}$.', F_INE, fmt=M)
@T('C')
def iso_per2(r):
    a, b = r.sample(range(2, 30), 2)
    sm, bg = min(a, b), max(a, b)
    if 2 * sm <= bg: raise Skip
    q = f'Теңбүйірлі үшбұрыштың екі қабырғасы ${sm}$ және ${bg}$. Периметрі қандай болуы мүмкін?'
    return txt('C', TI, q, f'${2 * sm + bg}$ немесе ${2 * bg + sm}$', [(f'тек ${2 * bg + sm}$', f'${sm};{sm};{bg}$ үшбұрышы да бар екені ескерілмеген'),
               (f'тек ${2 * sm + bg}$', f'${bg};{bg};{sm}$ үшбұрышы ескерілмеген'), (f'${sm + bg}$ немесе ${2 * (sm + bg)}$', 'Периметр қате есептелген')],
               f'1) ${sm},{sm},{bg}$: ${2 * sm}>{bg}$ — үшбұрыш бар, $P={2 * sm + bg}$. 2) ${bg},{bg},{sm}$ — бар, $P={2 * bg + sm}$.', F_INE)
@T('C', 2)
def ineq_dec(r):
    while True:
        a = r.randint(3, 60) / 10; b = r.randint(3, 60) / 10
        lo, hi = abs(a - b), a + b
        ints = [k for k in range(1, 20) if lo < k < hi]
        if len(ints) == 1 and lo != int(lo) and hi != int(hi): break
    c = ints[0]
    q = f'Үшбұрыштың екі қабырғасы ${dec(a)}$ және ${dec(b)}$, ал үшінші қабырғасы бүтін сан. Үшінші қабырғаны табыңыз.'
    return mk('C', TI, q, c, [(c + 1, f'${c + 1}>{dec(hi)}$ — теңсіздік орындалмайды'), (c - 1 if c > 1 else c + 2, 'Теңсіздік шарты тексерілмеген'), (c + 2, 'a + b-дан үлкен мән'),
              (round(hi), 'Қосынды дөңгелектенген')],
              f'${dec(lo)}<c<{dec(hi)}$ аралығындағы жалғыз бүтін сан — ${c}$.', F_INE, fmt=M)
@T('B')
def ineq_points(r):
    a, b = r.sample(range(3, 40), 2); lo, hi = abs(a - b), a + b
    good = r.choice([lo, hi, r.randint(lo, hi)])
    q = f'$AB={a}$, $BC={b}$. $AC$ кесіндісінің ұзындығы қандай болуы мүмкін? ($A$, $B$, $C$ — жазықтықтағы кез келген нүктелер)'
    W = [(hi + r.randint(1, 8), f'$AC\\le AB+BC={hi}$ болуы керек'), (lo - r.randint(1, lo) if lo > 1 else None, f'$AC\\ge|AB-BC|={lo}$ болуы керек'),
         (hi + r.randint(9, 20), f'${hi}$-тен үлкен'), (2 * hi, 'Қосынды екі еселенген')]
    return mk('B', TI, q, good, W, f'Нүктелер бір түзуде жатуы да мүмкін, сондықтан ${lo}\\le AC\\le{hi}$. Тек ${good}$ осы аралықта.', r'|AB-BC|\le AC\le AB+BC', fmt=M)
@T('A')
def big_angle(r):
    s = sorted(r.sample(range(3, 30), 3))
    if not ok3(*s): raise Skip
    N = 'ABC'; perm = list(N); r.shuffle(perm)
    sides = {perm[0] + perm[1]: s[0], perm[1] + perm[2]: s[1], perm[0] + perm[2]: s[2]}
    opp = lambda side: [x for x in N if x not in side][0]
    ask = r.choice(['үлкен', 'кіші'])
    tgt = opp(perm[0] + perm[2]) if ask == 'үлкен' else opp(perm[0] + perm[1])
    st = ', '.join(f'${''.join(sorted(k))}={v}$' for k, v in sides.items())
    q = f'$ABC$ үшбұрышында {st}. Үшбұрыштың ең {ask} бұрышы қайсы?'
    W = [(f'$\\angle {x}$', 'Ең ' + ask + ' қабырғаға қарсы жатқан бұрыш емес') for x in N if x != tgt]
    W.append(('Анықтау мүмкін емес', 'Үлкен қабырғаға қарсы үлкен бұрыш жатады'))
    return txt('A', TI, q, f'$\\angle {tgt}$', W, f'Ең {ask} қабырғаға қарсы ең {ask} бұрыш жатады: $\\angle {tgt}$.', r'a>b\Leftrightarrow\alpha>\beta')
@T('C')
def per_range(r):
    a, b = r.sample(range(3, 30), 2); lo, hi = a + b + abs(a - b), 2 * (a + b)
    good = r.randint(lo + 1, hi - 1)
    q = f'Үшбұрыштың екі қабырғасы ${a}$ және ${b}$. Периметрі қайсысына тең болуы мүмкін?'
    return mk('C', TI, q, good, [(lo, f'$P={lo}$ болса, үшінші қабырға $|a-b|$-ға тең болады'), (hi, f'$P={hi}$ болса, үшінші қабырға $a+b$-ға тең болады'),
              (hi + r.randint(1, 9), 'Үшінші қабырға a + b-дан үлкен болып шығады'), (a + b, 'Үшінші қабырға 0 болып шығады')],
              f'$|{a}-{b}|<c<{a}+{b}$, онда ${lo}<P<{hi}$. Тек ${good}$ сәйкес.', r'|a-b|<c<a+b', fmt=M)

# ====================== СИНУСТАР / КОСИНУСТАР ======================
def tri_img(a, b, g, lab_c='?', names='ABC'):
    """CA=b, CB=a, C бұрышы g — сызба (A,B,C)."""
    gr = math.radians(g)
    C = (0.0, 0.0); B = (float(a), 0.0); A = (float(b) * math.cos(gr), float(b) * math.sin(gr))
    return fig_triangle(A, B, C, names=names, sides={names[1] + names[2]: str(a), names[0] + names[2]: str(b), names[0] + names[1]: lab_c}, angles={names[2]: f'{g}°'})
@T('A', 3)
def cos_side(r):
    g = r.choice([60, 120]); a, b = r.sample(range(2, 16), 2)
    c2 = a * a + b * b - 2 * a * b * COS(g); c = sqrt(c2)
    q = f'$ABC$ үшбұрышында $BC={a}$, $AC={b}$, $\\angle C={d(g)}$. $AB$-ны табыңыз.'
    other = a * a + b * b + 2 * a * b * COS(g)
    return mk('A' if sp.sqrt(c2).is_Integer else 'B', TS, q, c, [(sqrt(a * a + b * b), 'cos γ ескерілмеген (Пифагор теоремасы қолданылған)'), (sqrt(other), 'cos γ таңбасы қате алынған'),
              (c2, 'Түбір алынбаған'), (sqrt(a * a + b * b - a * b * COS(g)), '2-ге көбейтілмеген')],
              f'$AB^2={a}^2+{b}^2-2\\cdot{a}\\cdot{b}\\cdot\\cos{g}^\\circ={L(c2)}$, $AB={L(c)}$.', F_COS, img=tri_img(a, b, g) if r.random() < .45 else None)
cos_side.level = 'A'
def _cs(r, L_):
    g = r.choice([60, 120]); a, b = sorted(r.sample(range(2, 16), 2))
    c2 = a * a + b * b - 2 * a * b * COS(g)
    if (L_ == 'A') != sp.sqrt(c2).is_Integer: raise Skip
    return g, a, b, c2
@T('A', 2)
def cos_side_int(r):
    g, a, b, c2 = _cs(r, 'A'); c = sqrt(c2)
    other = a * a + b * b + 2 * a * b * COS(g)
    q = f'$ABC$ үшбұрышында $BC={a}$, $AC={b}$, $\\angle C={d(g)}$. $AB$-ны табыңыз.'
    return mk('A', TS, q, c, [(sqrt(a * a + b * b), 'cos γ ескерілмеген (Пифагор теоремасы қолданылған)'), (sqrt(other), 'cos γ таңбасы қате алынған'),
              (c2, 'Түбір алынбаған'), (sqrt(a * a + b * b - a * b * COS(g)), '2-ге көбейтілмеген'), (a + b, 'Қабырғалар қосылған')],
              f'$AB^2={a}^2+{b}^2-2\\cdot{a}\\cdot{b}\\cdot\\cos{g}^\\circ={L(c2)}$, $AB={L(c)}$.', F_COS, img=tri_img(a, b, g) if r.random() < .5 else None)
TEMPLATES_REG.remove(cos_side)
@T('B', 2)
def cos_side_rad(r):
    g, a, b, c2 = _cs(r, 'B'); c = sqrt(c2)
    other = a * a + b * b + 2 * a * b * COS(g)
    q = f'Үшбұрыштың екі қабырғасы ${a}$ және ${b}$, олардың арасындағы бұрыш ${d(g)}$. Үшінші қабырғасын табыңыз.'
    return mk('B', TS, q, c, [(sqrt(a * a + b * b), 'cos γ ескерілмеген (Пифагор теоремасы қолданылған)'), (sqrt(other), 'cos γ таңбасы қате алынған'),
              (c2, 'Түбір алынбаған'), (sqrt(a * a + b * b - a * b * COS(g)), '2-ге көбейтілмеген')],
              f'$c^2={a}^2+{b}^2-2\\cdot{a}\\cdot{b}\\cdot\\cos{g}^\\circ={L(c2)}$, $c={L(c)}$.', F_COS, img=tri_img(a, b, g) if r.random() < .4 else None)
@T('B', 2)
def cos_side_root(r):
    g = r.choice([45, 135, 30, 150]); rt = 2 if g in (45, 135) else 3
    p = r.randint(1, 6); b = r.randint(2, 12); a = p * sqrt(rt)
    c2 = sp.expand(a * a + b * b - 2 * a * b * COS(g)); c = sqrt(c2)
    if c2 <= 0: raise Skip
    q = f'$ABC$ үшбұрышында $BC={L(a)}$, $AC={b}$, $\\angle C={d(g)}$. $AB$-ны табыңыз.'
    return mk('B', TS, q, c, [(sqrt(sp.expand(a * a + b * b)), 'cos γ ескерілмеген'), (sqrt(sp.expand(a * a + b * b + 2 * a * b * COS(g))), 'cos γ таңбасы қате алынған'),
              (c2, 'Түбір алынбаған'), (sqrt(sp.expand(a * a + b * b - a * b * COS(g))), '2-ге көбейтілмеген')],
              f'$AB^2=({L(a)})^2+{b}^2-2\\cdot{L(a)}\\cdot{b}\\cdot\\cos{g}^\\circ={L(c2)}$, $AB={L(c)}$.', F_COS)
def int_triples(g):
    out = []
    for a in range(2, 20):
        for b in range(a + 1, 20):
            c2 = a * a + b * b - 2 * a * b * COS(g)
            if sp.sqrt(c2).is_Integer: out.append((a, b, int(sp.sqrt(c2))))
    return out
T60, T120 = int_triples(60), int_triples(120)
@T('B', 2)
def cos_angle(r):
    g = r.choice([60, 120]); a, b, c = r.choice(T60 if g == 60 else T120)
    k = r.choice([1, 1, 2]) if max(a, b, c) < 10 else 1
    a, b, c = a * k, b * k, c * k
    if g == 60 and c == max(a, b, c): raise Skip
    q = f'Үшбұрыштың қабырғалары ${a}$, ${b}$ және ${c}$. ${c}$-ке қарсы жатқан бұрышты табыңыз.'
    return mk('B', TS, q, g, [(180 - g, 'cos таңбасы қате анықталған'), (30 if g == 60 else 150, 'sin мен cos шатастырылған'), (90, 'Тікбұрышты деп алынған'), (45, 'Есептеу қатесі')],
              f'$\\cos\\gamma=\\dfrac{{{a}^2+{b}^2-{c}^2}}{{2\\cdot{a}\\cdot{b}}}={L(Q(a * a + b * b - c * c, 2 * a * b))}\\Rightarrow\\gamma={d(g)}$.',
              r'\cos\gamma=\dfrac{a^2+b^2-c^2}{2ab}', fmt=D)
@T('B', 2)
def cos_value(r):
    s = sorted(r.sample(range(2, 20), 3))
    if not ok3(*s): raise Skip
    a, b, c = s; v = Q(a * a + b * b - c * c, 2 * a * b)
    if v == 0: raise Skip
    q = f'Үшбұрыштың қабырғалары ${a}$, ${b}$, ${c}$. Ең үлкен бұрышының косинусын табыңыз.'
    return mk('B', TS, q, v, [(Q(a * a + b * b - c * c, a * b), 'Бөлімі 2-ге көбейтілмеген'), (-v, 'Таңбасы қате'), (Q(a * a + b * b + c * c, 2 * a * b), 'c² қосылған'),
              (Q(b * b + c * c - a * a, 2 * b * c), 'Ең кіші бұрыштың косинусы табылған')],
              f'Ең үлкен бұрыш ең үлкен қабырғаға (${c}$) қарсы: $\\cos\\gamma=\\dfrac{{{a}^2+{b}^2-{c}^2}}{{2\\cdot{a}\\cdot{b}}}={L(v)}$.',
              r'\cos\gamma=\dfrac{a^2+b^2-c^2}{2ab}', pos_only=False)
@T('B')
def tri_kind_sides(r):
    s = sorted(r.sample(range(2, 30), 3))
    if not ok3(*s): raise Skip
    a, b, c = s; d2 = a * a + b * b - c * c
    kind = 'Сүйірбұрышты' if d2 > 0 else 'Тікбұрышты' if d2 == 0 else 'Доғалбұрышты'
    if d2 == 0 and r.random() < .5: pass
    allk = {'Сүйірбұрышты': f'$c^2<a^2+b^2$ болса ғана', 'Тікбұрышты': '$c^2=a^2+b^2$ болса ғана', 'Доғалбұрышты': '$c^2>a^2+b^2$ болса ғана', 'Мұндай үшбұрыш жоқ': 'Үшбұрыш теңсіздігі орындалады'}
    q = f'Қабырғалары ${a}$, ${b}$, ${c}$ болатын үшбұрыштың түрін анықтаңыз.'
    return txt('B', TS, q, kind, [(k, v) for k, v in allk.items() if k != kind],
               f'${c}^2={c * c}$, ${a}^2+{b}^2={a * a + b * b}$. ' + ('$c^2<a^2+b^2$ → сүйірбұрышты.' if d2 > 0 else '$c^2=a^2+b^2$ → тікбұрышты.' if d2 == 0 else '$c^2>a^2+b^2$ → доғалбұрышты.'),
               r'c^2\ \vee\ a^2+b^2')
@T('A', 2)
def sin_side(r):
    A, B = r.sample([30, 45, 60, 90, 120, 135, 150], 2)
    if A + B >= 180: raise Skip
    a = r.randint(2, 14)
    b = sp.nsimplify(a * SIN(B) / SIN(A))
    q = f'$ABC$ үшбұрышында $BC={a}$, $\\angle A={d(A)}$, $\\angle B={d(B)}$. $AC$-ны табыңыз.'
    return mk('A' if b.is_Integer else 'B', TS, q, b, [(sp.nsimplify(a * SIN(A) / SIN(B)), 'Қатынас төңкерілген'), (sp.nsimplify(a * SIN(B)), 'sin A-ға бөлінбеген'),
              (Q(a * B, A), 'Синустың орнына бұрыштардың өзі алынған'), (2 * b, 'Екі еселенген')],
              f'$\\dfrac{{BC}}{{\\sin A}}=\\dfrac{{AC}}{{\\sin B}}\\Rightarrow AC=\\dfrac{{{a}\\cdot\\sin{B}^\\circ}}{{\\sin{A}^\\circ}}={L(b)}$.', F_SIN)
sin_side.level = 'A'
def _sinside(r, Lv):
    while True:
        A, B = r.sample([30, 45, 60, 90, 120, 135, 150], 2)
        if A + B < 180: break
    a = r.randint(2, 14); b = sp.nsimplify(a * SIN(B) / SIN(A))
    if (Lv == 'A') != bool(b.is_Integer or b.is_Rational): raise Skip
    return A, B, a, b
@T('A', 2)
def sin_side_a(r):
    A, B, a, b = _sinside(r, 'A')
    q = f'$ABC$ үшбұрышында $BC={a}$, $\\angle A={d(A)}$, $\\angle B={d(B)}$. $AC$-ны табыңыз.'
    return mk('A', TS, q, b, [(sp.nsimplify(a * SIN(A) / SIN(B)), 'Қатынас төңкерілген'), (sp.nsimplify(a * SIN(B)), 'sin A-ға бөлінбеген'),
              (Q(a * B, A), 'Синустың орнына бұрыштардың өзі алынған'), (2 * b, 'Екі еселенген')],
              f'$\\dfrac{{BC}}{{\\sin A}}=\\dfrac{{AC}}{{\\sin B}}\\Rightarrow AC=\\dfrac{{{a}\\cdot\\sin{B}^\\circ}}{{\\sin{A}^\\circ}}={L(b)}$.', F_SIN)
@T('B', 2)
def sin_side_b(r):
    A, B, a, b = _sinside(r, 'B')
    q = f'$ABC$ үшбұрышында $BC={a}$, $\\angle A={d(A)}$, $\\angle B={d(B)}$. $AC$-ны табыңыз.'
    return mk('B', TS, q, b, [(sp.nsimplify(a * SIN(A) / SIN(B)), 'Қатынас төңкерілген'), (sp.nsimplify(a * SIN(B)), 'sin A-ға бөлінбеген'),
              (sp.nsimplify(a * COS(B) / COS(A)) if A != 90 and B != 90 and A + B != 180 else None, 'Синус орнына косинус алынған'), (2 * b, 'Екі еселенген'), (Q(a * B, A), 'Синустың орнына бұрыштардың өзі алынған')],
              f'$AC=\\dfrac{{BC\\cdot\\sin B}}{{\\sin A}}=\\dfrac{{{a}\\cdot\\sin{B}^\\circ}}{{\\sin{A}^\\circ}}={L(b)}$.', F_SIN)
TEMPLATES_REG.remove(sin_side)
@T('A', 2)
def sin_R(r):
    A = r.choice([30, 45, 60, 90, 120, 135, 150]); a = r.randint(2, 20)
    if r.random() < .5:
        R = sp.nsimplify(a / (2 * SIN(A)))
        q = f'Үшбұрыштың ${a}$-ке тең қабырғасына қарсы жатқан бұрышы ${d(A)}$. Үшбұрышқа сырттай сызылған шеңбердің радиусын табыңыз.'
        return mk('A', TS, q, R, [(2 * R, '2R табылған'), (sp.nsimplify(a * SIN(A) / 2), 'Қабырға синусқа көбейтілген'), (sp.nsimplify(a / (2 * COS(A))) if A not in (90,) else a, 'Синус орнына косинус алынған'),
                  (sp.nsimplify(R / 2), 'Тағы екіге бөлінген')],
                  f'$\\dfrac{{a}}{{\\sin\\alpha}}=2R\\Rightarrow R=\\dfrac{{{a}}}{{2\\sin{A}^\\circ}}={L(R)}$.', F_SIN, pos_only=True)
    R = r.randint(2, 15); a = sp.nsimplify(2 * R * SIN(A))
    q = f'Радиусы ${R}$-ке тең шеңберге іштей сызылған үшбұрыштың бір бұрышы ${d(A)}$. Осы бұрышқа қарсы жатқан қабырғаны табыңыз.'
    return mk('A', TS, q, a, [(sp.nsimplify(R * SIN(A)), '2-ге көбейтілмеген'), (sp.nsimplify(2 * R * COS(A)) if A != 90 else 4 * R, 'Синус орнына косинус алынған'),
              (sp.nsimplify(R / SIN(A)), 'R синусқа бөлінген'), (2 * a, 'Екі еселенген')],
              f'$a=2R\\sin\\alpha=2\\cdot{R}\\cdot\\sin{A}^\\circ={L(a)}$.', F_SIN)
@T('B')
def sin_two_step(r):
    while True:
        A, B = r.sample([30, 45, 60, 90, 120, 135], 2)
        C = 180 - A - B
        if C in (30, 45, 60, 90, 120, 135, 150): break
    a = r.randint(2, 12); c = sp.nsimplify(a * SIN(C) / SIN(A))
    q = f'$ABC$ үшбұрышында $\\angle A={d(A)}$, $\\angle B={d(B)}$, $BC={a}$. $AB$-ны табыңыз.'
    return mk('B', TS, q, c, [(sp.nsimplify(a * SIN(B) / SIN(A)), 'AB-ға қарсы бұрыш ∠B деп алынған (∠C болу керек)'), (sp.nsimplify(a * SIN(A) / SIN(C)), 'Қатынас төңкерілген'),
              (sp.nsimplify(a * SIN(C)), 'sin A-ға бөлінбеген'), (2 * c, 'Екі еселенген')],
              f'$\\angle C=180^\\circ-{A}^\\circ-{B}^\\circ={d(C)}$. $AB=\\dfrac{{BC\\cdot\\sin C}}{{\\sin A}}=\\dfrac{{{a}\\sin{C}^\\circ}}{{\\sin{A}^\\circ}}={L(c)}$.', F_SIN)
@T('B')
def sin_ratio(r):
    sets = [(30, 60, 90), (30, 30, 120), (45, 45, 90), (30, 45, 105), (60, 60, 60), (45, 60, 75), (30, 120, 30), (90, 45, 45), (120, 30, 30), (60, 90, 30)]
    A, B, C = r.choice(sets)
    if C == 105 or C == 75: raise Skip
    v = [SIN(A), SIN(B), SIN(C)]
    m = min(v); rr = [sp.nsimplify(x / m) for x in v]
    fm = lambda t: '$' + ':'.join(L(x) for x in t) + '$'
    corr = fm(rr)
    g = math.gcd(math.gcd(A, B), C)
    W = [(f'${A // g}:{B // g}:{C // g}$', 'Қабырғалар бұрыштарға пропорционал деп алынған'), (fm(list(reversed(rr))), 'Рет керісінше алынған'),
         (fm([sp.nsimplify(COS(x) / COS(A)) if COS(A) else 1 for x in (A, B, C)]) if all(COS(x) > 0 for x in (A, B, C)) else '$1:2:3$', 'Синус орнына косинус алынған'),
         ('$1:2:3$', 'Бұрыштар қатынасы алынған')]
    W = [w for w in W if w[0] != corr]
    q = f'$ABC$ үшбұрышында $\\angle A={d(A)}$, $\\angle B={d(B)}$, $\\angle C={d(C)}$. $BC:AC:AB$ қатынасын табыңыз.'
    return txt('B', TS, q, corr, W, f'Синустар теоремасы: $BC:AC:AB=\\sin A:\\sin B:\\sin C$ $=' + ':'.join(L(x) for x in v) + '$ $=' + ':'.join(L(x) for x in rr) + '$.', F_SIN)
@T('C', 2)
def cos_rel(r):
    rels = [(r'ab', 60), (r'-ab', 120), (r'ab\sqrt{3}', 30), (r'-ab\sqrt{3}', 150), (r'ab\sqrt{2}', 45), (r'-ab\sqrt{2}', 135)]
    s, g = r.choice(rels)
    V = r.choice([('C', 'a', 'b', 'c'), ('A', 'b', 'c', 'a'), ('B', 'a', 'c', 'b')])
    s = s.replace('ab', V[1] + V[2])
    q = f'$ABC$ үшбұрышында ${V[1]}^2+{V[2]}^2-{V[3]}^2={s}$ ($a=BC$, $b=AC$, $c=AB$). $\\angle {V[0]}$-ны табыңыз.'
    alt = {60: 30, 120: 150, 30: 60, 150: 120, 45: 135, 135: 45}
    return mk('C', TS, q, g, [(alt[g], 'sin мен cos шатастырылған немесе таңбасы қате'), (180 - g, 'cos таңбасы қате анықталған'), (90, 'Пифагор теоремасы деп қарастырылған'),
              (alt[180 - g] if 180 - g in alt else 60, 'Есептеу қатесі')],
              f'Косинустар теоремасынан ${V[1]}^2+{V[2]}^2-{V[3]}^2=2{V[1]}{V[2]}\\cos {V[0]}$. Онда $2{V[1]}{V[2]}\\cos {V[0]}={s}\\Rightarrow\\cos {V[0]}={L(COS(g))}$, $\\angle {V[0]}={d(g)}$.', F_COS, fmt=D)
@T('C', 2)
def sin_angle(r):
    while True:
        A = r.choice([45, 60, 90, 120, 135]); B = r.choice([30, 45, 60])
        if A + B < 180 and SIN(B) < SIN(A) or A > 90 and A + B < 180: break
    a = r.randint(2, 12); b = sp.nsimplify(a * SIN(B) / SIN(A))
    q = f'$ABC$ үшбұрышында $BC={a}$, $AC={L(b)}$, $\\angle A={d(A)}$. $\\angle B$-ны табыңыз.'
    return mk('C', TS, q, B, [(180 - B, 'Синусы тең екінші бұрыш алынған, бірақ $AC<BC$ болғандықтан $\\angle B<\\angle A$'), (A, '∠A алынған'), (90 - B, 'cos мен sin шатастырылған'),
              (180 - A - B, '∠C табылған')],
              f'$\\sin B=\\dfrac{{AC\\cdot\\sin A}}{{BC}}={L(SIN(B))}$. $AC<BC$, сондықтан $\\angle B<\\angle A$ (сүйір): $\\angle B={d(B)}$.', F_SIN, fmt=D)
@T('C', 2)
def cos_perim(r):
    g = r.choice([60, 120]); a, b, c = r.choice(T60 if g == 60 else T120)
    if r.random() < .5: a, b = b, a
    q = f'Үшбұрыштың екі қабырғасы ${a}$ және ${b}$, олардың арасындағы бұрыш ${d(g)}$. Үшбұрыштың периметрін табыңыз.'
    o = int(sp.sqrt(a * a + b * b + 2 * a * b * COS(g))) if sp.sqrt(a * a + b * b + 2 * a * b * COS(g)).is_Integer else None
    return mk('C', TS, q, a + b + c, [(a + b + sqrt(a * a + b * b), 'Үшінші қабырға Пифагор бойынша табылған'), (a + b + o if o else a + b + c + 2, 'cos таңбасы қате'),
              (c, 'Тек үшінші қабырға табылған'), (a + b + c * c, 'Түбір алынбаған')],
              f'$c^2={a}^2+{b}^2-2\\cdot{a}\\cdot{b}\\cos{g}^\\circ={c * c}$, $c={c}$. $P={a}+{b}+{c}={a + b + c}$.', F_COS, img=tri_img(a, b, g, 'c') if r.random() < .5 else None)
@T('C', 2)
def R_from_sides(r):
    g = r.choice([60, 120]); a, b, c = r.choice(T60 if g == 60 else T120)
    R = sp.nsimplify(c / (2 * SIN(g)))
    q = f'Үшбұрыштың қабырғалары ${a}$, ${b}$ және ${c}$. Оған сырттай сызылған шеңбердің радиусын табыңыз.'
    return mk('C', TS, q, R, [(2 * R, '2R табылған'), (Q(c, 2), 'Бұрыш 90° деп алынған'), (sp.nsimplify(c / SIN(g)), 'Синус теоремасында 2-ге бөлінбеген'),
              (sp.nsimplify(c * SIN(g) / 2), 'Синусқа көбейтілген')],
              f'${c}$-ке қарсы бұрыш: $\\cos\\gamma=\\dfrac{{{a}^2+{b}^2-{c}^2}}{{2\\cdot{a}\\cdot{b}}}={L(COS(g))}$, $\\gamma={d(g)}$. $R=\\dfrac{{{c}}}{{2\\sin{g}^\\circ}}={L(R)}$.', F_SIN)
@T('C')
def cos_find_side(r):
    # a, c және C бұрышы 60° берілген → b (квадрат теңдеу, оң түбір)
    a, b, c = r.choice(T60)
    if r.random() < .5: a, b = b, a
    q = f'$ABC$ үшбұрышында $BC={a}$, $AB={c}$, $\\angle C=60^\\circ$. $AC$-ны табыңыз.'
    roots = sp.solve(sp.Symbol('x') ** 2 - a * sp.Symbol('x') + a * a - c * c, sp.Symbol('x'))
    pos = [x for x in roots if x > 0]
    if len(pos) != 1 or pos[0] != b: raise Skip
    neg = [x for x in roots if x < 0][0]
    return mk('C', TS, q, b, [(-neg, 'Квадрат теңдеудің теріс түбірі модулімен алынған'), (sqrt(c * c - a * a) if c > a else sqrt(a * a + c * c), 'Пифагор теоремасы қолданылған'),
              (sqrt(a * a + c * c - a * c), 'Косинустар теоремасы басқа бұрышқа жазылған'), (b + a, 'Есептеу қатесі')],
              f'$AB^2=BC^2+AC^2-2\\cdot BC\\cdot AC\\cos60^\\circ$: ${c * c}={a * a}+x^2-{a}x\\Rightarrow x^2-{a}x-{c * c - a * a}=0$, оң түбірі $x={b}$.', F_COS)

TEMPLATES = list(TEMPLATES_REG)

# ====================== ТЕОРИЯ ======================
THEORY = [
 txt('A', TB, 'Басы бар, бірақ соңы жоқ түзудің бөлігі қалай аталады?', 'Сәуле', [('Кесінді', 'Кесіндінің басы да, соңы да бар'), ('Түзу', 'Түзудің басы да, соңы да жоқ'), ('Хорда', 'Хорда — шеңбердің екі нүктесін қосатын кесінді')]),
 txt('A', TB, 'Басы да, соңы да бар түзудің бөлігі қалай аталады?', 'Кесінді', [('Сәуле', 'Сәуленің соңы жоқ'), ('Түзу', 'Түзудің басы да, соңы да жоқ'), ('Вектор', 'Вектор — бағытталған кесінді')]),
 txt('A', TB, 'Бір қабырғасы ортақ, ал қалған екі қабырғасы бір түзудің бойында жататын бұрыштар қалай аталады?', 'Сыбайлас', [('Вертикаль', 'Вертикаль бұрыштардың қабырғалары бірін-бірі толықтырады'), ('Сәйкес', 'Сәйкес бұрыштар параллель түзулер мен қиюшыда пайда болады'), ('Айқыш', 'Айқыш бұрыштар қиюшының екі жағында жатады')]),
 txt('A', TB, 'Бұрыштың төбесінен шығып, оны қақ бөлетін сәуле қалай аталады?', 'Биссектриса', [('Медиана', 'Медиана қабырғаның ортасына жүргізіледі'), ('Биіктік', 'Биіктік — перпендикуляр кесінді'), ('Диагональ', 'Диагональ көпбұрыштың көрші емес төбелерін қосады')]),
 txt('A', TB, '$1^\\circ$ неше секундқа тең?', '$3600$', [('$60$', '1° = 60 минут'), ('$360$', 'Толық бұрыштың градусы'), ('$100$', 'Ондық жүйе емес')]),
 txt('A', TB, 'Сыбайлас бұрыштардың биссектрисалары арасындағы бұрыш неге тең?', '$90^\\circ$', [('$180^\\circ$', 'Сыбайлас бұрыштардың қосындысы'), ('$45^\\circ$', 'Тағы екіге бөлінген'), ('$60^\\circ$', 'Негізсіз мән')]),
 txt('B', TB, 'Екі параллель түзу мен қиюшыдан пайда болған ішкі тұстас бұрыштардың биссектрисалары арасындағы бұрыш неге тең?', '$90^\\circ$', [('$180^\\circ$', 'Тұстас бұрыштардың қосындысы'), ('$45^\\circ$', 'Тағы екіге бөлінген'), ('$120^\\circ$', 'Негізсіз мән')]),
 txt('A', TB, 'Кез келген екі нүкте арқылы неше түзу жүргізуге болады?', 'Тек біреу', [('Екеу', 'Екі нүкте түзуді бір мәнді анықтайды'), ('Шексіз көп', 'Бір нүкте арқылы шексіз көп түзу өтеді'), ('Бірде-біреу жоқ', 'Аксиомаға қайшы')]),
 txt('A', TB, 'Жазықтықта жатқан, қиылыспайтын екі түзу қалай аталады?', 'Параллель', [('Перпендикуляр', 'Перпендикуляр түзулер тік бұрыш жасап қиылысады'), ('Айқас', 'Айқас түзулер кеңістікте ғана болады'), ('Көлбеу', 'Көлбеу — жазықтыққа перпендикуляр емес кесінді')]),
 txt('A', TB, 'Доғал бұрыштың градустық өлшемі қай аралықта жатады?', '$90^\\circ<\\alpha<180^\\circ$', [('$0^\\circ<\\alpha<90^\\circ$', 'Сүйір бұрыш'), ('$\\alpha=180^\\circ$', 'Жазыңқы бұрыш'), ('$180^\\circ<\\alpha<360^\\circ$', 'Үшбұрыштың ішкі бұрышы бола алмайды')]),
 txt('A', TB, 'Геометрияның кеңістіктегі фигураларды зерттейтін бөлімі қалай аталады?', 'Стереометрия', [('Планиметрия', 'Жазықтықтағы фигураларды зерттейді'), ('Тригонометрия', 'Бұрыштардың функцияларын зерттейді'), ('Алгебра', 'Геометрия бөлімі емес')]),
 txt('A', TU, 'Үшбұрыштың бір төбесіндегі ішкі және сыртқы бұрыштарының қосындысы неге тең?', '$180^\\circ$', [('$360^\\circ$', 'Барлық сыртқы бұрыштардың қосындысы'), ('$90^\\circ$', 'Тікбұрышты үшбұрыштың сүйір бұрыштарының қосындысы'), ('$270^\\circ$', 'Негізсіз мән')]),
 txt('A', TU, 'Үшбұрыштың сыртқы бұрыштарының (әр төбеде біреуден) қосындысы неге тең?', '$360^\\circ$', [('$180^\\circ$', 'Ішкі бұрыштардың қосындысы'), ('$540^\\circ$', 'Ішкі және сыртқы бұрыштардың барлығы'), ('$270^\\circ$', 'Негізсіз мән')]),
 txt('A', TU, 'Үшбұрыштың сыртқы бұрышы неге тең?', 'Онымен сыбайлас емес екі ішкі бұрыштың қосындысына', [('Онымен сыбайлас ішкі бұрыш пен басқа бір ішкі бұрыштың қосындысына', 'Сыбайлас ішкі бұрыш қосылмайды'), ('Онымен сыбайлас емес екі ішкі бұрыштың айырмасына', 'Айырма емес, қосынды болу керек'), ('Онымен сыбайлас ішкі бұрыштың екі еселенген мәніне', 'Сыртқы және сыбайлас ішкі бұрыштың қосындысы 180°')]),
 txt('A', TU, 'Теңқабырғалы үшбұрыштың сыртқы бұрышы неге тең?', '$120^\\circ$', [('$60^\\circ$', 'Ішкі бұрыш алынған'), ('$90^\\circ$', 'Негізсіз мән'), ('$180^\\circ$', 'Ішкі және сыртқы бұрыштың қосындысы')]),
 txt('A', TU, 'Тікбұрышты үшбұрыштың сүйір бұрыштарының қосындысы неге тең?', '$90^\\circ$', [('$180^\\circ$', 'Барлық бұрыштардың қосындысы'), ('$45^\\circ$', 'Бір сүйір бұрыш (теңбүйірлі жағдайда)'), ('$120^\\circ$', 'Негізсіз мән')]),
 txt('A', TU, 'Екі бүйір қабырғасы тең үшбұрыш қалай аталады?', 'Теңбүйірлі', [('Теңқабырғалы', 'Үш қабырғасы тең'), ('Тікбұрышты', 'Бір бұрышы тік'), ('Әртүрлі қабырғалы', 'Барлық қабырғалары әртүрлі')]),
 txt('A', TI, 'Үшбұрыштың ең үлкен бұрышына қарсы қандай қабырға жатады?', 'Ең үлкен қабырға', [('Ең кіші қабырға', 'Кіші бұрышқа кіші қабырға қарсы жатады'), ('Ортаңғы қабырға', 'Бұрыш пен қабырғаның реті сәйкес'), ('Кез келген қабырға', 'Үлкен бұрышқа үлкен қабырға қарсы жатады')]),
 txt('A', TS, 'Синустар теоремасы бойынша $\\dfrac{a}{\\sin\\alpha}$ қатынасы неге тең?', '$2R$', [('$R$', '2-ге көбейтілмеген'), ('$2r$', 'r — іштей сызылған шеңбердің радиусы'), ('$\\dfrac{R}{2}$', 'Формула төңкерілген')], f=F_SIN),
 txt('A', TS, 'Косинустар теоремасының дұрыс жазылуын көрсетіңіз.', '$c^2=a^2+b^2-2ab\\cos\\gamma$', [('$c^2=a^2+b^2+2ab\\cos\\gamma$', 'Таңбасы қате'), ('$c^2=a^2+b^2-ab\\cos\\gamma$', '2 көбейткіші жоқ'), ('$c=a+b-2ab\\cos\\gamma$', 'Квадраттар жоқ')], f=F_COS),
 txt('B', TS, 'Үшбұрыштың қабырғалары үшін $c^2>a^2+b^2$ орындалса, үшбұрыш қандай?', 'Доғалбұрышты', [('Сүйірбұрышты', '$c^2<a^2+b^2$ болуы керек'), ('Тікбұрышты', '$c^2=a^2+b^2$ болуы керек'), ('Теңбүйірлі', 'Қабырғалар теңдігі туралы ақпарат жоқ')], f=F_COS),
]
