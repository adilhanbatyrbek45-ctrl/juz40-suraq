#!/usr/bin/env python3
"""Математика: B және C деңгейіне қосымша есеп түрлері (Рустюмова, «Қызыл кітап» тақырыптары бойынша). newtypes.py құралдарын қолданады.
python3 tools/math/newtypes2.py [-w] [-v]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newtypes as nt
from newtypes import *
nt.G.clear(); T = nt.T
from math import gcd, isqrt, comb
def srt(n):                                # √n ықшам түрі
    k = 1
    for d in range(isqrt(n), 1, -1):
        if n % (d*d) == 0: k, n = d, n//(d*d); break
    return str(k) if n == 1 else ('' if k == 1 else str(k)) + rf'\sqrt{{{n}}}'
PT = [(3,4,5),(5,12,13),(8,15,17),(7,24,25)]
PI = lambda f: '0' if f == 0 else (('-' if f < 0 else '') + (lambda a, b: (r'\pi' if a == 1 else rf'{a}\pi') if b == 1 else rf'\dfrac{{{"" if a == 1 else a}\pi}}{{{b}}}')(abs(Fr(f)).numerator, Fr(f).denominator))
# 1
@T(1,'B','Дәреже')
def f(r):
    a, b, c = r.choice([(2,4,8),(3,9,27),(5,25,125)]); m, n, k = r.randint(2,6), r.randint(2,5), r.randint(1,4); v = m+2*n-3*k; need(v and abs(v) < 8)
    return rf'${a}^{m}\cdot {b}^{n}:{c}^{k}$ өрнегін ${a}$ негізді дәреже түрінде жазыңыз.', rf'{a}^{{{v}}}', [rf'{a}^{{{m+n-k}}}', rf'{a}^{{{m+2*n+3*k}}}', rf'{a}^{{{v+1}}}', rf'{a}^{{{v-2}}}'], rf'${a}^{m}\cdot {a}^{{{2*n}}}:{a}^{{{3*k}}}={a}^{{{v}}}$.', r'(a^m)^n=a^{mn}'
@T(1,'C','Пайыз')
def f(r):
    p = r.choice([10,20,25,50]); v = {10:Fr(100,11),20:Fr(50,3),25:20,50:Fr(100,3)}[p]; w = {10:Fr(100,9),20:25,25:Fr(100,3),50:100}[p]
    up = r.choice([0,1])
    return rf'Тауар бағасы ${p}\%$-ға {"қымбаттады" if up else "арзандады"}. Бастапқы бағаға қайту үшін жаңа бағаны неше пайызға {"арзандату" if up else "қымбаттату"} керек?', N(v if up else w)+r'\%', [N(p)+r'\%', N(w if up else v)+r'\%', N(p*2 if p != 50 else 75)+r'\%', N(p+5)+r'\%'], rf'Жаңа баға ${N((100+p if up else 100-p)/100)}a$; өзгеріс $\dfrac{{{p}}}{{{100+p if up else 100-p}}}\cdot 100\%={N(v if up else w)}\%$.', r'\dfrac{p}{100\pm p}\cdot100\%'
@T(1,'C','Арифметикалық амалдар')
def f(r):
    p, q = r.sample([2,3,5,7], 2); a, b = r.randint(1,4), r.randint(1,3); n = p**a*q**b; need(n < 1500); v = (a+1)*(b+1)
    return rf'${n}$ санының неше натурал бөлгіші бар?', v, [a+b, a*b, v-1 if v-1 != a*b else v+2, v-2, v+1], rf'${n}={p}^{a}\cdot {q}^{b}$; бөлгіштер саны $({a}+1)({b}+1)={v}$.', r'\tau(p^aq^b)=(a+1)(b+1)'
@T(1,'C','Арифметикалық түбір')
def f(r):
    n = r.choice([9,16,25,36,49,64]); k = isqrt(n)
    return rf'Есептеңіз: $\dfrac{{1}}{{1+\sqrt2}}+\dfrac{{1}}{{\sqrt2+\sqrt3}}+\ldots+\dfrac{{1}}{{\sqrt{{{n-1}}}+\sqrt{{{n}}}}}$', k-1, [k, k+1, n-1, Fr(1,k)], rf'Әр бөлшек $\sqrt{{k+1}}-\sqrt{{k}}$-ға тең, аралық мүшелер жойылады: $\sqrt{{{n}}}-1={k-1}$.', r'\dfrac{1}{\sqrt{k}+\sqrt{k+1}}=\sqrt{k+1}-\sqrt{k}'
@T(1,'C','Арифметикалық амалдар')
def f(r):
    n = r.randint(5, 40)
    return rf'Есептеңіз: $\dfrac{{1}}{{1\cdot 2}}+\dfrac{{1}}{{2\cdot 3}}+\ldots+\dfrac{{1}}{{{n}\cdot {n+1}}}$', Fr(n,n+1), [Fr(1,n+1), Fr(n+1,n), Fr(n-1,n), Fr(n,n+2)], rf'$\dfrac{{1}}{{k(k+1)}}=\dfrac1k-\dfrac{{1}}{{k+1}}$; қосынды $1-\dfrac{{1}}{{{n+1}}}={N(Fr(n,n+1))}$.', r'\dfrac{1}{k(k+1)}=\dfrac1k-\dfrac1{k+1}'
# 2
@T(2,'B','Қысқаша көбейту формулалары')
def f(r):
    a, b = r.randint(2,9), r.randint(1,9); need(a != b); s = r.choice([-1,1]); c = 2*a*b*s
    return rf'$k$-ның қандай мәнінде ${a*a}x^2{S(c)}x+k$ үшмүшесі толық квадрат болады?', b*b, [b, 2*b, a*b, abs(c)], rf'$({a}x{S(s*b)})^2={a*a}x^2{S(c)}x+{b*b}$ ⇒ $k={b*b}$.', r'(ax\pm b)^2=a^2x^2\pm2abx+b^2'
@T(2,'C','Қысқаша көбейту формулалары')
def f(r):
    a, b = r.randint(-5,5), r.randint(-5,5); need(a and b and a != b); c = a*a+b*b; sg = lambda k, v: f'+{2*k}{v}' if k > 0 else f'-{-2*k}{v}'
    return rf'$x^2+y^2{sg(-a,"x")}{sg(-b,"y")}+{c}=0$ болса, $x+y$ мәнін табыңыз.', a+b, [-(a+b) if a+b else 1, a-b, a*b, c], rf'$(x{S(-a)})^2+(y{S(-b)})^2=0$ ⇒ $x={a}$, $y={b}$; қосындысы ${a+b}$.', r'u^2+v^2=0\Rightarrow u=v=0'
@T(2,'C','Қысқаша көбейту формулалары')
def f(r):
    s, p = r.randint(3,9), r.randint(1,6); v = (s*s-2*p)**2-2*p*p; need(v > 0)
    return rf'$a+b={s}$, $ab={p}$ болса, $a^4+b^4$ мәнін табыңыз.', v, [(s*s-2*p)**2, s**4-2*p*p, (s*s-2*p)**2-p*p, v+4*p*p], rf'$a^2+b^2={s*s-2*p}$; $a^4+b^4={s*s-2*p}^2-2\cdot {p*p}={v}$.', r'a^4+b^4=(a^2+b^2)^2-2a^2b^2'
@T(2,'B','Бірмүше, көпмүше')
def f(r):
    a, b = r.randint(2,9), r.randint(2,9); need(a != b); n = r.choice([2,3]); v = (a-b)**n
    return rf'$({a}x-{b})^{n}$ көпмүшесінің барлық коэффициенттерінің қосындысын табыңыз.', v, [(a+b)**n, a**n-b**n if a**n-b**n != v else v+1, a**n+b**n, -v if v else 1], rf'$x=1$ қойсақ, коэффициенттер қосындысы шығады: $({a}-{b})^{n}={v}$.', r'P(1)=a_0+a_1+\ldots+a_n'
@T(2,'C','Иррационалдықтан арылту')
def f(r):
    a = r.choice([2,3,4,5]); b = r.choice([1,2]); need(a > b); n = a**3-b**3 ; c = r.choice([1,2,3])*n
    x = r.choice([2,3,5,7]); d = x-1; k = r.randint(1,5)*d
    return rf'Бөлімін иррационалдықтан арылтыңыз: $\dfrac{{{k}}}{{\sqrt[3]{{{x}}}-1}}$', (str(k//d) if k//d != 1 else '')+rf'\left(\sqrt[3]{{{x*x}}}+\sqrt[3]{{{x}}}+1\right)', [(str(k//d) if k//d != 1 else '')+rf'\left(\sqrt[3]{{{x*x}}}-\sqrt[3]{{{x}}}+1\right)', (str(k//d) if k//d != 1 else '')+rf'\left(\sqrt[3]{{{x}}}+1\right)', str(k if k != k//d else k+1)+rf'\left(\sqrt[3]{{{x*x}}}+1\right)'], rf'Толымсыз квадратқа көбейтеміз: бөлімі $\left(\sqrt[3]{{{x}}}\right)^3-1={d}$.', r'(a-b)(a^2+ab+b^2)=a^3-b^3'
# 3
@T(3,'C','Виет теоремасы')
def f(r):
    b, c = R(r,-9,9), R(r,-9,9); need(b*b-4*c > 0); v = Fr(-b, c)
    return rf'$x_1$, $x_2$ — $x^2{S(b)[0]}{X(abs(b))}{S(c)}=0$ теңдеуінің түбірлері. $\dfrac{{1}}{{x_1}}+\dfrac{{1}}{{x_2}}$ мәнін табыңыз.', v, [-v, Fr(-c,b), -b, Fr(1,c)], rf'$\dfrac{{x_1+x_2}}{{x_1x_2}}=\dfrac{{{-b}}}{{{c}}}={N(v)}$.', r'\dfrac1{x_1}+\dfrac1{x_2}=\dfrac{x_1+x_2}{x_1x_2}'
@T(3,'C','Виет теоремасы')
def f(r):
    b, c = R(r,-8,8), R(r,-9,9); need(b*b-4*c > 0); v = -b**3+3*b*c
    return rf'$x_1$, $x_2$ — $x^2{S(b)[0]}{X(abs(b))}{S(c)}=0$ теңдеуінің түбірлері. $x_1^3+x_2^3$ мәнін табыңыз.', v, [-b**3-3*b*c, -b**3, b**3-3*b*c, v+c], rf'$(x_1+x_2)^3-3x_1x_2(x_1+x_2)=({-b})^3-3\cdot({c})\cdot({-b})={v}$.', r'x_1^3+x_2^3=(x_1+x_2)^3-3x_1x_2(x_1+x_2)'
@T(3,'C','Квадрат теңдеу')
def f(r):
    a, c = r.randint(1,5), r.randint(1,9); need(a != c); b = a+c; sgn = r.choice([1,-1])
    return rf'${X(a,"x^2")}{"+" if sgn>0 else "-"}{b}x+{c}=0$ теңдеуінің түбірлерін есептемей табыңыз.', rf'{-sgn};\ {N(Fr(-sgn*c,a))}', [rf'{sgn};\ {N(Fr(sgn*c,a))}', rf'{-sgn};\ {N(Fr(sgn*c,a))}', rf'{-sgn};\ {N(Fr(-sgn*a,c))}'], rf'{"$a-b+c=0$" if sgn>0 else "$a+b+c=0$"} болғандықтан $x_1={-sgn}$, $x_2={N(Fr(-sgn*c,a))}$.', r'a+b+c=0\Rightarrow x_1=1,\ x_2=\dfrac ca'
@T(3,'B','Қос теңсіздік')
def f(r):
    x, y = R(r,-6,8), R(r,-6,8); a, b, c, d = [R(r,-5,6) for _ in range(4)]; need(a*d-b*c and x+y and abs(a)+abs(b) > 1); k = r.randint(2,4)
    return rf'$({k}x{S(k*0)}-{k*x})^2+|y{S(-y)}|=0$ болса, $x\cdot y$ мәнін табыңыз.', x*y, [x+y, -x*y, x-y, x*x], rf'Екі қосылғыш та теріс емес, сондықтан $x={x}$, $y={y}$; $xy={x*y}$.', r'u^2+|v|=0\Rightarrow u=0,\ v=0'
@T(3,'C','Сызықтық теңдеу')
def f(r):
    a, b, m, t = r.randint(2,9), r.randint(2,9), r.randint(1,5), r.choice([2,3,5]); x = r.randint(10,30)
    n1, k = r.randint(10,45), r.choice([2,3,4]); f0 = n1*k; t = r.randint(2,12); d = f0-n1  # t жылдан кейін k2 есе
    k2 = r.choice([2,3]); need(k2 < k); v = Fr(f0-k2*n1, k2-1); need(v.denominator == 1 and 0 < v < 40 and f0 < 90 and n1 < 25)
    return rf'Әкесі ${f0}$ жаста, ұлы ${n1}$ жаста. Неше жылдан кейін әкесі ұлынан ${k2}$ есе үлкен болады?', v, [f0-n1, v+2, f0-k2*n1 if f0-k2*n1 != v else v+3, n1], rf'${f0}+x={k2}({n1}+x)$ ⇒ $x={v}$.', r'a+x=k(b+x)'
# 4
@T(4,'C','Жоғары дәрежелі теңдеу')
def f(r):
    a = r.randint(1,5); p, q = r.sample([x*x+a*0 for x in range(1,6)],2); b = 2*a; u1, u2 = -a*a+p, -a*a+q; s, m = u1+u2, u1*u2; need(s and m); n = 4
    return rf'$(x^2+{b}x)^2{S(-s)[0]}{X(abs(s),f"(x^2+{b}x)")}{S(m)}=0$ теңдеуінің түбірлерінің қосындысын табыңыз.', -4*a, [-2*a, 4*a, s, -a*a], rf'$t=x^2+{b}x$: $t={u1}$, $t={u2}$; әр теңдеудің түбірлер қосындысы $-{b}$, барлығы ${-4*a}$ (4 түбір де нақты).', r't=x^2+bx'
@T(4,'C','Жоғары дәрежелі теңдеу')
def f(r):
    k, m = r.randint(2,6), r.randint(1,4); a = r.randint(1,4); t = k*k; P = lambda x: (x)*(x+a)*(x+2*a)*(x+3*a); x0 = r.randint(1,5); v = P(x0)
    return rf'$x(x+{a})(x+{2*a})(x+{3*a})={v}$ теңдеуінің нақты түбірлерінің қосындысын табыңыз.', -3*a, [-6*a, x0, 3*a, -a], rf'$t=x^2+{3*a}x$: $t(t+{2*a*a})={v}$ ⇒ $t={x0*x0+3*a*x0}$ (екіншісі нақты түбір бермейді); қосындысы $-{3*a}$.', r'(x^2+3ax)(x^2+3ax+2a^2)=c'
@T(4,'C','Көпмүшені бөлу')
def f(r):
    a, b = r.sample([-3,-2,-1,1,2,3],2); p, q = R(r,-4,4), R(r,-6,6); ra, rb = p*a+q, p*b+q
    return rf'$P(x)$ көпмүшесін $(x{S(-a)})$-ге бөлгенде қалдық ${ra}$, $(x{S(-b)})$-ге бөлгенде қалдық ${rb}$. $P(x)$-ті $(x{S(-a)})(x{S(-b)})$-ге бөлгендегі қалдықты табыңыз.', X(p)+S(q), [X(p)+S(-q), X(-p)+S(q), str(ra+rb) if ra+rb else '1', str(ra*rb) if ra*rb else '2'], rf'Қалдық $px+q$: ${a}p+q={ra}$, ${b}p+q={rb}$ ⇒ $p={p}$, $q={q}$.', r'P(x)=(x-a)(x-b)Q(x)+px+q'
@T(4,'C','Квадрат теңсіздік')
def f(r):
    a, c = r.randint(1,4), r.randint(1,9); k = 4*a*c; v = isqrt(k); need(v*v == k)
    return rf'$b$-ның қандай мәндерінде ${X(a,"x^2")}+bx+{c}\geq 0$ теңсіздігі барлық $x$ үшін орындалады?', rf'[-{v};\,{v}]', [rf'(-\infty;\,-{v}]\cup[{v};\,+\infty)', rf'[0;\,{v}]', rf'[-{k};\,{k}]'], rf'$D=b^2-{k}\leq 0$ ⇒ $-{v}\leq b\leq {v}$.', r'a>0,\ D\leq0'
# 5
@T(5,'C','Модуль анықтамасы')
def f(r):
    a, b = sorted(r.sample(range(-9,10),2)); need(a and b)
    return rf'$y=|x{S(-a)}|+|x{S(-b)}|$ функциясының ең кіші мәнін табыңыз.', b-a, [abs(a+b), 0, 2*(b-a), abs(a*b)], rf'${a}\leq x\leq {b}$ болғанда қосынды тұрақты және ең кіші: ${b}-({a})={b-a}$.', r'|x-a|+|x-b|\geq|a-b|'
@T(5,'C','Бөлшек рационал теңдеу')
def f(r):
    n, t = r.randint(2,6), r.randint(2,5); x = r.randint(6,20); d = r.randint(3,12); v = Fr(x*(x+d), 2*x+d); need(v.denominator == 1)
    return rf'Бірінші құбыр бассейнді екіншісінен ${d}$ сағатқа тез толтырады. Екеуі бірге ${v}$ сағатта толтырады. Бірінші құбыр бассейнді неше сағатта толтырады?', x, [x+d, 2*v, x-1, x+2], rf'$\dfrac1x+\dfrac{{1}}{{x+{d}}}=\dfrac{{1}}{{{v}}}$ ⇒ $x={x}$.', r'\dfrac1x+\dfrac1y=\dfrac1t'
@T(5,'C','Күрделі жүйе')
def f(r):
    x, y, z = r.sample(range(-4,9),3); need(x*y*z and x+y+z); 
    return rf'$\begin{{cases}}x+y={x+y}\\y+z={y+z}\\x+z={x+z}\end{{cases}}$ жүйесінен $x+y+z$ мәнін табыңыз.', x+y+z, [2*(x+y+z), x*y*z, x+y, x+y+z+1, x+y+z-2], rf'Үшеуін қосамыз: $2(x+y+z)={2*(x+y+z)}$ ⇒ ${x+y+z}$.', r'(x+y)+(y+z)+(x+z)=2(x+y+z)'
@T(5,'C','Бөлшек рационал теңдеу')
def f(r):
    a = r.randint(2,7); v = a*a+2; need(1)
    return rf'$x-\dfrac1x={a}$ болса, $x^2+\dfrac{{1}}{{x^2}}+x-\dfrac1x$ мәнін табыңыз.', v+a, [v, a*a-2+a, a*a+a, v-a], rf'$x^2+\dfrac{{1}}{{x^2}}={a}^2+2={v}$; қосындысы ${v+a}$.', r'\left(x-\dfrac1x\right)^2=x^2-2+\dfrac1{x^2}'
@T(5,'B','Бөлшек рационал теңсіздік')
def f(r):
    a, b = sorted(r.sample(range(-8,9),2)); need(a and b and b-a > 1); v = b-a-1
    return rf'$\dfrac{{x{S(-a)}}}{{x{S(-b)}}}<0$ теңсіздігінің бүтін шешімдерінің санын табыңыз.', v, [v+1, v+2, abs(a+b), v-1], rf'$({a};\,{b})$ аралығындағы бүтін сандар: ${b}-({a})-1={v}$.', r'\dfrac uv<0\Leftrightarrow uv<0'
# 6
@T(6,'C','Иррационал теңдеу')
def f(r):
    b = r.randint(-3,5); k = r.randint(2,7); c = r.randint(k*k, k*k+20); s = -b*1
    p, q = r.randint(1,4), 0; t = k; m = t*t-t; need(m); B, C0 = r.randint(1,6), r.randint(3,30)
    return rf'$x^2+{B}x+{C0}-\sqrt{{x^2+{B}x+{C0}}}={m}$ теңдеуінде $t=\sqrt{{x^2+{B}x+{C0}}}$ деп алынды. $t$-ның мәнін табыңыз.', t, [rf'{t};\ {1-t}', 1-t, t*t, t+1], rf'$t^2-t-{m}=0$ ⇒ $t={t}$ немесе $t={1-t}$; $t\geq 0$, сондықтан $t={t}$.', r't=\sqrt u\geq0'
@T(6,'C','Иррационал теңдеу')
def f(r):
    a, b = r.randint(1,4), r.randint(1,4); need(a != b); t1, t2 = a, b; s, p = t1+t2, t1*t2
    return rf'$\sqrt[3]{{x^2}}-{s}\sqrt[3]{{x}}+{p}=0$ теңдеуінің түбірлерінің қосындысын табыңыз.', a**3+b**3, [s, s**3, p, a*a+b*b], rf'$t=\sqrt[3]{{x}}$: $t={a}$, $t={b}$ ⇒ $x={a**3}$, $x={b**3}$; қосындысы ${a**3+b**3}$.', r't=\sqrt[3]x'
@T(6,'C','Модуль теңсіздік')
def f(r):
    a, b = r.randint(1,6), r.randint(7,14); lo = r.randint(0,1); n = 2*(b-a+1)-0
    return rf'${a}\leq|x|\leq {b}$ теңсіздігінің бүтін шешімдерінің санын табыңыз.', n, [b-a+1, 2*(b-a), 2*b+1, 2*b], rf'Оң бүтін шешімдер ${b-a+1}$, теріс те сонша: барлығы ${n}$.', r'a\leq|x|\leq b\Leftrightarrow x\in[-b;-a]\cup[a;b]'
@T(6,'C','Иррационал теңсіздік')
def f(r):
    a = r.randint(2,6); b = a+r.randint(2,6); 
    return rf'$\sqrt{{x^2-{(a+b)}x+{a*b}}}\geq 0$ теңсіздігін шешіңіз.', rf'(-\infty;\,{a}]\cup[{b};\,+\infty)', [ALL, rf'[{a};\,{b}]', rf'({b};\,+\infty)'], rf'Түбір анықталған жерде әрқашан $\geq 0$: $x^2-{a+b}x+{a*b}\geq 0$.', r'\sqrt u\geq0\Leftrightarrow u\geq0'
@T(6,'B','Иррационал теңдеу')
def f(r):
    a, b = r.randint(1,9), r.randint(10,40)
    return rf'$\sqrt{{{a}-x}}+\sqrt{{x-{b}}}=5$ теңдеуінің неше түбірі бар?', 0, [1, 2, r'\text{шексіз көп}'], rf'$x\leq {a}$ және $x\geq {b}$ бір мезгілде орындалмайды, анықталу облысы бос.', r'\sqrt u:\ u\geq0'
# 7
@T(7,'C','Логарифм')
def f(r):
    a = r.choice([2,3]); m = r.randint(2,4); n = a**m; 
    return rf'Есептеңіз: $\log_{{{a}}}{a+1}\cdot \log_{{{a+1}}}{a+2}\cdot\ldots\cdot \log_{{{n-1}}}{n}$', m, [n, n-a, m+1, Fr(1,m)], rf'Тізбек $\log_{{{a}}}{n}={m}$-ге жинақталады.', r'\log_ab\cdot\log_bc=\log_ac'
@T(7,'C','Логарифм')
def f(r):
    a, b = r.choice([(2,3),(2,5),(3,2),(3,5),(5,2),(5,3),(2,7)]); k = r.randint(1,2)
    v = rf'\dfrac{{1+a}}{{{"" if k==1 else k}a}}' if 0 else None
    # log_{b^k}(ab) , a:=log_a b
    return rf'$\log_{{{a}}}{b}=m$ болса, $\log_{{{b}}}{a*b}$ өрнегін $m$ арқылы өрнектеңіз.', r'\dfrac{m+1}{m}', [r'\dfrac{m}{m+1}', r'm+1', r'\dfrac{1}{m+1}'], rf'$\log_{{{b}}}{a*b}=\dfrac{{\log_{{{a}}}{a*b}}}{{\log_{{{a}}}{b}}}=\dfrac{{1+m}}{{m}}$.', r'\log_bc=\dfrac{\log_ac}{\log_ab}'
@T(7,'C','Көрсеткіштік теңдеу')
def f(r):
    a, b = r.choice([(2,3),(2,5),(3,2),(5,2),(3,5)]); m, n = r.randint(1,3), r.randint(1,3); x = n+0
    # a^{x+m}... equal exponents: a^{x-n}=b^{x-n}
    return rf'Теңдеуді шешіңіз: ${a}^{{x-{n}}}={b}^{{x-{n}}}$', n, [0, NO, -n, 1 if n != 1 else 2], rf'$\left(\dfrac{{{a}}}{{{b}}}\right)^{{x-{n}}}=1$ ⇒ $x-{n}=0$, $x={n}$.', r'\left(\dfrac ab\right)^u=1\Rightarrow u=0'
@T(7,'C','Көрсеткіштік теңдеу')
def f(r):
    a = r.choice([2,3,5]); m, n = r.sample(range(0,4),2); s = a**m+a**n; p = m+n
    return rf'${a*a}^x-{s}\cdot {a}^x+{a**p}=0$ теңдеуінің түбірлерінің қосындысын табыңыз.', m+n, [s, a**p if a**p != p else p+1, m*n if m*n != p else p+2, p-1], rf'Виет бойынша ${a}^{{x_1}}\cdot {a}^{{x_2}}={a**p}={a}^{p}$ ⇒ $x_1+x_2={p}$.', r'a^{x_1}a^{x_2}=a^{x_1+x_2}'
@T(7,'B','Көрсеткіштік теңсіздік')
def f(r):
    n = r.choice([2,3,5]); k = r.randint(2,6); b = R(r,-5,5)
    return rf'Теңсіздікті шешіңіз: $\left(\dfrac{{1}}{{{n}}}\right)^{{x{S(b)}}}<{n**k if n**k < 1000 else n**2}$', rf'({-(k if n**k<1000 else 2)-b};\,+\infty)', [rf'(-\infty;\,{-(k if n**k<1000 else 2)-b})', rf'({(k if n**k<1000 else 2)-b};\,+\infty)', rf'(-\infty;\,{(k if n**k<1000 else 2)-b})'], rf'Негіз 1-ден кіші: $x{S(b)}>-{k if n**k<1000 else 2}$ ⇒ $x>{-(k if n**k<1000 else 2)-b}$.', r'0<a<1:\ a^f<a^g\Leftrightarrow f>g'
# 10
@T(10,'C','Қос және жарты бұрыш')
def f(r):
    n, d = r.choice([(1,3),(1,2),(3,5),(4,5),(5,13),(7,25)]); v = 1-Fr(n,d)**2
    return rf'$\sin\alpha-\cos\alpha={N(Fr(n,d))}$ болса, $\sin2\alpha$ мәнін табыңыз.', v, [-v, v/2, Fr(n,d)**2, 1+Fr(n,d)**2], rf'Квадраттаймыз: $1-\sin2\alpha={N(Fr(n,d)**2)}$ ⇒ $\sin2\alpha={N(v)}$.', r'(\sin\alpha-\cos\alpha)^2=1-\sin2\alpha'
@T(10,'C','Қос және жарты бұрыш')
def f(r):
    a, b, c = r.choice(PT); need(1); v = Fr(c-b, a)
    return rf'$\alpha$ — сүйір бұрыш, $\sin\alpha={N(Fr(a,c))}$. $\mathrm{{tg}}\,\dfrac{{\alpha}}{{2}}$ мәнін табыңыз.', v, [Fr(a,b), Fr(a,2*b), Fr(c+b,a), Fr(b,c)], rf'$\cos\alpha={N(Fr(b,c))}$; $\mathrm{{tg}}\,\dfrac\alpha2=\dfrac{{1-\cos\alpha}}{{\sin\alpha}}={N(v)}$.', r'\mathrm{tg}\,\dfrac\alpha2=\dfrac{1-\cos\alpha}{\sin\alpha}'
@T(10,'C','Қос және жарты бұрыш')
def f(r):
    k = r.choice([(20,40,80,Fr(1,8)),(36,72,None,Fr(1,4)),(24,48,96,Fr(1,16))]); q = {20:r'\cos20^\circ\cos40^\circ\cos80^\circ',36:r'\cos36^\circ\cos72^\circ',24:r'\cos12^\circ\cos24^\circ\cos48^\circ\cos96^\circ'}[k[0]]; m = r.choice([1,2,4,8]); v = k[3]*m*(-1 if k[0] == 24 else 1)
    return rf'Есептеңіз: ${"" if m==1 else str(m)+chr(92)+"cdot "}{q}$', v, [-v, 2*v, v/2, 1 if v != 1 else 0], rf'$2\sin\alpha$-ға көбейтіп-бөліп, қос бұрыш формуласын қайталап қолданамыз: {"$"+N(k[3]*(-1 if k[0]==24 else 1))+"$"}{"" if m==1 else ", сосын "+str(m)+"-ге көбейтеміз"}.', r'\sin2\alpha=2\sin\alpha\cos\alpha'
# 12
@T(12,'C','Күрделі тригонометриялық теңдеу')
def f(r):
    a, b = r.choice([(3,4),(5,12),(1,2),(2,3),(6,8)]); m = a*a+b*b; k = isqrt(m); s = r.choice([0,1])
    A = rf'[-{k};\,{k}]' if k*k == m else rf'[-\sqrt{{{m}}};\,\sqrt{{{m}}}]'
    return rf'$c$-ның қандай мәндерінде ${X(a,chr(92)+"sin x")}+{X(b,chr(92)+"cos x")}=c$ теңдеуінің шешімі бар?', A, [rf'[-{a+b};\,{a+b}]', r'[-1;\,1]', rf'[0;\,{a+b}]'], rf'$|c|\leq\sqrt{{{a}^2+{b}^2}}$.', r'|a\sin x+b\cos x|\leq\sqrt{a^2+b^2}'
@T(12,'C','Күрделі тригонометриялық теңдеу')
def f(r):
    n = r.choice([2,3,4]); fn = r.choice(['sin','cos']); 
    v = {('sin'):2*n+1,('cos'):2*n}[fn]
    return rf'$\{fn} {n}x=0$ теңдеуінің $[0;\,2\pi]$ кесіндісіндегі түбірлерінің санын табыңыз.', v, [n, 2*n if fn == 'sin' else 2*n+1, n+1, 2*n-1], (rf'$x=\dfrac{{\pi k}}{{{n}}}$, $k=0,\ldots,{2*n}$: {v} түбір.' if fn == 'sin' else rf'$x=\dfrac{{\pi}}{{{2*n}}}+\dfrac{{\pi k}}{{{n}}}$, $k=0,\ldots,{2*n-1}$: {v} түбір.'), r'\sin t=0\Rightarrow t=\pi k;\ \cos t=0\Rightarrow t=\dfrac\pi2+\pi k'
@T(12,'C','Күрделі тригонометриялық теңдеу')
def f(r):
    a = r.randint(1,5); fn, g = r.choice([('sin','cos'),('cos','sin')])
    return rf'$\sin^{{{2*a}}}x+\cos^{{{2*a+2}}}x=1$ теңдеуінің $[0;\,2\pi)$ аралығындағы түбірлерінің санын табыңыз.', 4, [2, 3, 1, 8], rf'{"$1-\\cos^2x+\\cos^4x=1$ ⇒ $\\cos^2x(\\cos^2x-1)=0$" if a==1 else "$\\sin^{%d}x\\leq\\sin^2x$, $\\cos^{%d}x\\leq\\cos^2x$, теңдік тек $\\sin x$ не $\\cos x$ нөл болғанда"%(2*a,2*a+2)}: $0$, $\dfrac\pi2$, $\pi$, $\dfrac{{3\pi}}{{2}}$.', r'|\sin x|\leq1,\ |\cos x|\leq1'
# 13
@T(13,'C','Арифметикалық прогрессия')
def f(r):
    n = r.randint(4,12); L = r.choice([100,200,300]); k, q = r.choice([(3,1),(4,1),(5,2),(7,3),(6,5)]); xs = [x for x in range(10,100) if x % k == q]; s = sum(xs)
    return rf'${k}$-ке бөлгенде ${q}$ қалдық қалатын барлық екі таңбалы сандардың қосындысын табыңыз.', s, [s-xs[0], s+k, s-xs[-1], len(xs)*50], rf'$a_1={xs[0]}$, $a_n={xs[-1]}$, $n={len(xs)}$; $S=\dfrac{{{xs[0]}+{xs[-1]}}}{{2}}\cdot {len(xs)}={s}$.', r'S_n=\dfrac{a_1+a_n}{2}n'
@T(13,'C','Арифметикалық прогрессия')
def f(r):
    m = r.randint(3,9); s1 = r.randint(2,12); s2 = r.randint(1,9); a = r.randint(1,6); d = r.randint(1,5); S = lambda n: n*(2*a+(n-1)*d)//2; A, B = S(m), S(2*m); v = S(3*m)
    return rf'Арифметикалық прогрессияда $S_{{{m}}}={A}$, $S_{{{2*m}}}={B}$. $S_{{{3*m}}}$-ді табыңыз.', v, [A+B, 2*B-A, 3*B, v+d*m], rf'$S_{{{m}}}$, $S_{{{2*m}}}-S_{{{m}}}$, $S_{{{3*m}}}-S_{{{2*m}}}$ — арифметикалық прогрессия: $S_{{{3*m}}}=3(S_{{{2*m}}}-S_{{{m}}})={v}$.', r'S_{3m}=3(S_{2m}-S_m)'
@T(13,'B','Тізбек')
def f(r):
    b, c = 2*r.randint(3,9), r.randint(1,30); n = b//2; v = c-n*n
    return rf'$a_n=n^2-{b}n+{c}$ тізбегінің ең кіші мүшесін табыңыз.', v, [n, c, v+1, 1-b+c], rf'$a_n=(n-{n})^2{S(v)}$; $n={n}$ болғанда $a_{{{n}}}={v}$.', r'n_0=-\dfrac{b}{2a}'
@T(13,'B','Арифметикалық прогрессия')
def f(r):
    a, d = R(r,-9,9), R(r,-5,6); need(1); f0 = lambda n: X(1) ; A, B = Fr(d,2), a-Fr(d,2); need(A.denominator == 1 and B.denominator == 1 and B)
    return rf'Арифметикалық прогрессияның қосындысы $S_n={X(A,"n^2")}{S(B)[0]}{X(abs(B),"n")}$. Айырмасын табыңыз.', d, [A, B, 2*B if 2*B != d else B+1, a if a != d else a+1], rf'$S_n=\dfrac d2n^2+\left(a_1-\dfrac d2\right)n$ ⇒ $\dfrac d2={A}$, $d={d}$.'.replace('$S_n=','$S_n=').replace(r'\dfrac d2n^2', r'\dfrac{d}{2}n^2'), r'S_n=\dfrac d2n^2+\left(a_1-\dfrac d2\right)n'
# 14
@T(14,'C','Геометриялық прогрессия')
def f(r):
    q, m = r.choice([2,3]), r.randint(2,4); b = r.randint(1,4); S = lambda n: b*(q**n-1)//(q-1); A, B = S(m), S(2*m); v = S(3*m); need(v < 60000)
    return rf'Оң мүшелі геометриялық прогрессияда $S_{{{m}}}={A}$, $S_{{{2*m}}}={B}$. $S_{{{3*m}}}$-ді табыңыз.', v, [2*B-A, 3*(B-A), B*q**m, A+B], rf'$q^{m}=\dfrac{{{B}-{A}}}{{{A}}}={q**m}$; $S_{{{3*m}}}={B}+{B-A}\cdot {q**m}={v}$.', r'S_{3m}=S_{2m}+(S_{2m}-S_m)q^m'
@T(14,'C','Геометриялық прогрессия')
def f(r):
    b, q = r.randint(1,4), r.choice([2,3]); k = r.choice([3,5]); p = 1
    for i in range(k): p *= b*q**i
    mid = b*q**(k//2); need(p < 10**7)
    return rf'Геометриялық прогрессияның $b_{k//2+1}={mid}$. Алғашқы ${k}$ мүшесінің көбейтіндісін табыңыз.', rf'{mid}^{k}', [rf'{mid}^{k-1}', rf'{k}\cdot {mid}', rf'{mid}^{k+1}'], rf'Ортаңғы мүшеден бірдей алыс мүшелердің көбейтіндісі $b_{k//2+1}^2$: барлығы ${mid}^{k}$.', r'b_{n-k}b_{n+k}=b_n^2'
@T(14,'B','Функция ұғымы')
def f(r):
    a, b, c = r.randint(1,5), R(r,-6,6), R(r,-6,6); x = R(r,-5,5); g = X(1)+S(b)
    return rf'$f\left(\dfrac{{x{S(b)}}}{{2}}\right)={X(a)}{S(c)}$ болса, $f({x})$ мәнін табыңыз.', a*(2*x-b)+c, [a*x+c, a*Fr(x+b,2)+c, a*(2*x+b)+c, a*(2*x-b)], rf'$\dfrac{{x{S(b)}}}{{2}}={x}$ ⇒ $x={2*x-b}$; $f({x})={a}\cdot({2*x-b}){S(c)}={a*(2*x-b)+c}$.', r'f(g(x)):\ g(x)=c'
# 15
@T(15,'C','Мәндер жиыны')
def f(r):
    a, b = r.randint(1,6), R(r,-9,9)
    return rf'$y=x+\dfrac{{{a*a}}}{{x}}$ функциясының $x>0$ болғандағы ең кіші мәнін табыңыз.', 2*a, [a, a*a, a*a+1 if a > 1 else 3, 0], rf'Коши теңсіздігі: $x+\dfrac{{{a*a}}}{{x}}\geq2\sqrt{{{a*a}}}={2*a}$, теңдік $x={a}$ болғанда.', r'u+v\geq2\sqrt{uv}'
@T(15,'C','Функцияның периоды')
def f(r):
    a, b = r.choice([(2,3),(3,4),(2,5),(4,6),(3,5),(4,5),(6,9),(2,4)]); g = gcd(a,b); 
    return rf'$y=\sin {a}x+\cos {b}x$ функциясының ең кіші оң периодын табыңыз.', PI(Fr(2,g)), [PI(Fr(2,a)), PI(Fr(2,b)), PI(Fr(2,a*b)), PI(2*Fr(a*b,1))], rf'Периодтары ${PI(Fr(2,a))}$ және ${PI(Fr(2,b))}$; ортақ ең кіші периоды ${PI(Fr(2,g))}$.', r'T=\text{ЕКОЕ}(T_1;T_2)'
@T(15,'C','Жұп және тақ функция')
def f(r):
    a, b, c, m, v = R(r,-5,5), R(r,-5,5), r.randint(1,9), r.randint(2,6), R(r,-12,12); 
    return rf'$f(x)=ax^5+bx^3+cx{S(c)}$ және $f({m})={v}$. $f(-{m})$ мәнін табыңыз.', 2*c-v, [-v, v, v-2*c, 2*c+v], rf'$g(x)=f(x)-{c}$ — тақ функция: $f(-{m})={c}-({v}-{c})={2*c-v}$.', r'g(-x)=-g(x)'
# 16
@T(16,'C','Шеңбер теңдеуі')
def f(r):
    a, b, c = r.choice(PT[:3]); R0 = r.randint(1,min(c-1,6)); 
    return rf'Координаталар басынан $(x-{a})^2+(y-{b})^2={R0*R0}$ шеңберіне дейінгі ең үлкен қашықтықты табыңыз.', c+R0, [c-R0, c, c*c+R0*R0 if c*c+R0*R0 != c+R0 else 1, 2*R0+c], rf'Центрге дейін ${c}$, оған радиус ${R0}$ қосылады: ${c+R0}$.', r'd_{\max}=OC+R'
@T(16,'C','Екі айнымалы теңсіздік')
def f(r):
    a = r.randint(2,9); 
    return rf'$|x|+|y|\leq {a}$ теңсіздігімен берілген фигураның ауданын табыңыз.', 2*a*a, [a*a, 4*a*a, 4*a if 4*a not in (2*a*a,a*a) else 3*a, 8*a*a], rf'Диагональдары ${2*a}$ болатын шаршы: $S=\dfrac{{{2*a}\cdot {2*a}}}{{2}}={2*a*a}$.', r'S=\dfrac{d^2}{2}'
# 17
@T(17,'C','Жанама')
def f(r):
    a, b = R(r,-4,4), R(r,-6,6); k = r.choice([1,-1,2,3]); x = Fr(k-a,2); 
    return rf'$y=x^2{S(a)[0]}{X(abs(a))}{S(b)}$ парабаласының қай абсциссалы нүктесіндегі жанама $y={X(k)}+7$ түзуіне параллель?'.replace('парабаласының','параболасының'), x, [Fr(k+a,2), k-a, -x if x else 1, Fr(a,2)], rf"$y'=2x{S(a)}={k}$ ⇒ $x={N(x)}$.", r"f'(x_0)=k"
@T(17,'C','Туындының физикалық')
def f(r):
    a, b = r.randint(1,3), r.randint(2,9); t = r.randint(1,5); v = 6*a*t-2*b; 
    return rf'Нүкте $s(t)={X(a,"t^3")}-{X(b,"t^2")}+5t$ (м) заңымен қозғалады. $t={t}$ с кезіндегі үдеуін табыңыз (м/с²).', v, [3*a*t*t-2*b*t+5, 6*a*t+2*b, a*t**3-b*t*t+5*t, v+5], rf"$v=s'={3*a}t^2-{2*b}t+5$, $a=v'={6*a}t-{2*b}={v}$.", r"a(t)=s''(t)"
@T(17,'B','Күрделі функцияның')
def f(r):
    n = r.randint(3,7); a = r.randint(2,6)
    return rf'$f(x)=\ln({a}x+{n})$ болса, $f\'(1)$ мәнін табыңыз.', Fr(a,a+n), [Fr(1,a+n), a, Fr(a+n,a), Fr(n,a+n)], rf"$f'(x)=\dfrac{{{a}}}{{{a}x+{n}}}$; $f'(1)={N(Fr(a,a+n))}$.", r"(\ln u)'=\dfrac{u'}{u}"
# 18
@T(18,'C','Монотондылық, экстремум')
def f(r):
    k = r.randint(1,5); v = 3*k*k
    return rf'$a$-ның қандай мәндерінде $f(x)=x^3+{3*k}x^2+ax$ функциясы бүкіл сан түзуінде өседі?', rf'[{v};\,+\infty)', [rf'(-\infty;\,{v}]', rf'[-{v};\,{v}]', rf'[{9*k*k};\,+\infty)', r'[0;\,+\infty)'], rf"$f'(x)=3x^2+{6*k}x+a\geq0$ ⇒ $D={36*k*k}-12a\leq0$ ⇒ $a\geq {v}$.", r"f'(x)\geq0,\ D\leq0"
@T(18,'C','Монотондылық, экстремум')
def f(r):
    k = r.randint(1,4); c = R(r,-9,9); mx = 2*k**3+c; mn = -2*k**3+c; need(mx*mn)
    lo, hi = -2*k**3, 2*k**3
    return rf'$a$-ның қандай мәндерінде $x^3-{3*k*k}x=a$ теңдеуінің үш әртүрлі түбірі бар?', rf'({lo};\,{hi})', [rf'[{lo};\,{hi}]', rf'(-\infty;\,{lo})\cup({hi};\,+\infty)', rf'(-{3*k*k};\,{3*k*k})', rf'(0;\,{hi})'], rf'Экстремумдары: $f(-{k})={hi}$, $f({k})={lo}$; $a$ солардың арасында болуы керек.', r'f_{\min}<a<f_{\max}'
@T(18,'C','Ең үлкен және ең кіші')
def f(r):
    s = 3*r.randint(2,8); v = 4*(s//3)**3
    return rf'Қосындысы ${s}$-ке тең екі оң санның бірінің квадраты мен екіншісінің көбейтіндісінің ең үлкен мәнін табыңыз.', v, [Fr(s,2)**3, (s//3)**3, v//2, s*s], rf"$f(x)=x^2({s}-x)$, $f'(x)=0$ ⇒ $x={2*s//3}$; $f={(2*s//3)**2}\cdot {s//3}={v}$.", r"f(x)=x^2(s-x),\ x=\dfrac{2s}{3}"
# 19
@T(19,'C','Анықталмаған интеграл')
def f(r):
    k = r.randint(1,5); fn = r.choice(['sin','cos']); kx = 'x' if k == 1 else f'{k}x'
    s = '-' if fn == 'sin' else '+'; A = rf'\dfrac{{x}}{{2}}{s}\dfrac{{\sin {2*k}x}}{{{4*k}}}+C'
    return rf'Интегралды табыңыз: $\displaystyle\int \{fn}^2 {kx}\,dx$', A, [rf'\dfrac{{x}}{{2}}{"+" if s=="-" else "-"}\dfrac{{\sin {2*k}x}}{{{4*k}}}+C', rf'\dfrac{{\{fn}^3 {kx}}}{{3}}+C', rf'x{s}\dfrac{{\sin {2*k}x}}{{{2*k}}}+C'], rf'$\{fn}^2 {kx}=\dfrac{{1{s}\cos {2*k}x}}{{2}}$ — дәрежені төмендетеміз.', r'\sin^2x=\dfrac{1-\cos2x}{2},\ \cos^2x=\dfrac{1+\cos2x}{2}'
@T(19,'C','Анықталмаған интеграл')
def f(r):
    a = r.randint(2,9)
    k = r.choice([0,1])
    return rf'Интегралды табыңыз: $\displaystyle\int \dfrac{{dx}}{{x^2+{a*a}}}$', rf'\dfrac{{1}}{{{a}}}\,\mathrm{{arctg}}\,\dfrac{{x}}{{{a}}}+C', [rf'\mathrm{{arctg}}\,\dfrac{{x}}{{{a}}}+C', rf'\ln\left(x^2+{a*a}\right)+C', rf'\dfrac{{1}}{{{a*a}}}\,\mathrm{{arctg}}\,\dfrac{{x}}{{{a}}}+C'], rf'Кестелік интеграл, $a={a}$.', r'\int\dfrac{dx}{x^2+a^2}=\dfrac1a\,\mathrm{arctg}\,\dfrac xa+C'
@T(19,'C','Бөліктеп интегралдау')
def f(r):
    n = r.randint(1,5); xn = 'x' if n == 1 else f'x^{n}'
    return rf'Интегралды табыңыз: $\displaystyle\int {xn}\ln x\,dx$', rf'\dfrac{{x^{n+1}\ln x}}{{{n+1}}}-\dfrac{{x^{n+1}}}{{{(n+1)**2}}}+C', [rf'\dfrac{{x^{n+1}\ln x}}{{{n+1}}}+\dfrac{{x^{n+1}}}{{{(n+1)**2}}}+C', rf'\dfrac{{x^{n+1}\ln x}}{{{n+1}}}+C', rf'x^{n+1}\ln x-x^{n+1}+C'], rf'$u=\ln x$, $dv={xn}dx$.', r'\int u\,dv=uv-\int v\,du'
@T(19,'C','Алғашқы функция')
def f(r):
    a, b = r.randint(1,5), R(r,-6,6); c = R(r,-6,6); x0 = r.choice([1,2,-1]); 
    v = -Fr(b,2*a)
    return rf'$f(x)={2*a}x{S(b)}$ функциясының алғашқы функциясы $F(x)$-тің графигі $Ox$ осімен жанасады. Жанасу нүктесінің абсциссасын табыңыз.', v, [-v, Fr(-b,a), b, Fr(b,a)], rf"Жанасу нүктесінде $F'(x)=f(x)=0$ ⇒ $x={N(v)}$.", r"F'(x_0)=f(x_0)=0"
# 20
@T(20,'C','Интегралдың геометриялық')
def f(r):
    a = r.randint(1,6); v = Fr((2*a)**3,6) if 0 else Fr(4*a**3,3)
    return rf'$y={a*a}-x^2$ параболасы мен $Ox$ осімен шектелген фигураның ауданын табыңыз.', v, [v/2, Fr(2*a**3,3)*4, a**3 if a**3 != v else 5, Fr(a**3,3)], rf'$2\int_0^{{{a}}}({a*a}-x^2)dx=2\left({a**3}-\dfrac{{{a**3}}}{{3}}\right)={N(v)}$.', r'S=\int_{-a}^{a}(a^2-x^2)dx=\dfrac43a^3'
@T(20,'C','Анықталған интеграл')
def f(r):
    R0 = r.randint(1,8); h = r.choice([0,1]); v = Fr(R0*R0, 2 if h else 4)
    return rf'Геометриялық мағынасын пайдаланып есептеңіз: $\displaystyle\int_{{{-R0 if h else 0}}}^{{{R0}}}\sqrt{{{R0*R0}-x^2}}\,dx$', PI(v), [PI(2*v), PI(v/2), PI(R0*2), N(v)], rf'Радиусы ${R0}$ дөңгелектің {"жартысы" if h else "төрттен бірі"}: ${PI(v)}$.', r'S=\pi R^2'
if __name__ == '__main__': nt.main()
