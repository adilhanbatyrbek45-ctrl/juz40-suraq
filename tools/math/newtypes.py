#!/usr/bin/env python3
"""Математика: аз үлгілі апталарға жаңа есеп түрлері. Жауапты код есептейді, түбір/шешім орнына қойып тексеріледі (assert).
python3 tools/math/newtypes.py [-w]  — ең көп қайталанған үлгілердің артық нұсқаларын ауыстырады, соңынан tools/typetag.py math"""
import random, re, json, sys, os, math, collections
from fractions import Fraction as Fr
D = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'math')
G = []
def T(w, l, t):
    def deco(fn): G.append((w, l, t, fn)); return fn
    return deco
def N(v):
    if isinstance(v, str): return v
    if isinstance(v, float): v = Fr(str(v)); return ('%s' % float(v)).rstrip('0').rstrip('.').replace('.', '{,}')
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator)
    return ('-' if v < 0 else '') + r'\dfrac{%d}{%d}' % (abs(v.numerator), v.denominator)
def S(n): return f'+{n}' if n > 0 else f'-{-n}' if n < 0 else ''
def X(k, v='x'): return v if k == 1 else '-' + v if k == -1 else f'{k}{v}'
def sq(b, c): return f'x^2{S(b)[0] + X(abs(b)) if b else ""}{S(c)}'
def I(a, b, l='(', r=')'): return rf'{l}{N(a)};\,{N(b)}{r}'
INF, NO, ALL = r'+\infty', r'\text{шешімі жоқ}', r'(-\infty;\,+\infty)'
def out(a, b): return rf'(-\infty;\,{a})\cup({b};\,+\infty)'
class Skip(Exception): pass
def need(c):
    if not c: raise Skip
R = lambda r, a, b: r.choice([x for x in range(a, b + 1) if x])

# ---------- 1-апта
@T(1, 'A', 'Арифметикалық амалдар')
def f(r):
    a, b = r.randint(12, 60), r.randint(8, 50); g = math.gcd(a, b); need(g > 2 and a != b and a % b and b % a)
    return rf'ЕҮОБ$({a};\,{b})\cdot$ЕКОЕ$({a};\,{b})$ көбейтіндісін табыңыз.', a*b, [a*b//g, a*b*g, g, a+b], rf'Екі санның ЕҮОБ-і мен ЕКОЕ-інің көбейтіндісі сандардың көбейтіндісіне тең: ${a}\cdot {b}={a*b}$.', r'\text{ЕҮОБ}(a;b)\cdot\text{ЕКОЕ}(a;b)=ab'
@T(1, 'A', 'Пайыз')
def f(r):
    b = r.choice([20, 25, 40, 50, 80, 200]); p = r.choice([15, 35, 45, 60, 120, 130]); a = Fr(b*p, 100); need(a.denominator == 1)
    return rf'${a}$ саны ${b}$ санының неше пайызы болады?', rf'{p}\%', [rf'{N(round(float(Fr(b, a)*100)))}\%', rf'{a}\%', rf'{p+10}\%', rf'{abs(100-p)}\%'], rf'$\dfrac{{{a}}}{{{b}}}\cdot 100\%={p}\%$.', r'\dfrac ab\cdot 100\%'
@T(1, 'A', 'Пайыз')
def f(r):
    b = r.randint(4, 30)*20; p = r.choice([5, 15, 20, 25, 30, 35]); v = Fr(b*(100+p), 100); need(v.denominator == 1); d = v-b
    return rf'${b}$ санын $5$ есе емес, ${p}\%$-ға арттырғанда қандай сан шығады?'.replace('$5$ есе емес, ', ''), v, [d, b-d, b+p, v+d], rf'${b}\cdot(1+{N(p/100)})={v}$.', r'a\left(1+\dfrac{p}{100}\right)'
# ---------- 3-апта
@T(3, 'A', 'Сызықтық')
def f(r):
    a, b = R(r, -9, 9), R(r, 2, 12); k = r.choice([1, 2, 3]); v = Fr(-a, k)
    return rf'$k$-ның қандай мәнінде $({X(k,"k")}{S(a)})x={b}$ теңдеуінің шешімі болмайды?', v, [-v, b, Fr(b, k), v+1, 0], rf'$0\cdot x={b}$ болғанда шешім жоқ: ${X(k,"k")}{S(a)}=0$, $k={N(v)}$.', r'ax=b:\ a=0,\ b\ne0\Rightarrow\varnothing'
@T(3, 'A', 'Виет теоремасы')
def f(r):
    p, q = R(r, -8, 8), R(r, -8, 8); need(p != -q and p != q)
    return rf'Түбірлері ${p}$ және ${q}$ болатын келтірілген квадрат теңдеуді көрсетіңіз.', sq(-(p+q), p*q)+'=0', [sq(p+q, p*q)+'=0', sq(-(p+q), -p*q)+'=0', sq(p+q, -p*q)+'=0'], rf'$x_1+x_2={p+q}$, $x_1x_2={p*q}$ ⇒ ${sq(-(p+q), p*q)}=0$.', r'x^2-(x_1+x_2)x+x_1x_2=0'
@T(3, 'A', 'Квадрат теңдеу')
def f(r):
    a, b, c = r.choice([1, 2, 3]), R(r, -8, 8), R(r, -9, 9); d = b*b-4*a*c; n = 2 if d > 0 else 1 if d == 0 else 0
    return rf'${X(a,"x^2")}{S(b)[0]}{X(abs(b))}{S(c)}=0$ теңдеуінің неше нақты түбірі бар?', n, [x for x in (0, 1, 2) if x != n]+[r'\text{шексіз көп}'], rf'$D={b}^2-4\cdot {a}\cdot({c})={d}$'.replace(f'={b}^2', f'=({b})^2')+(', $D>0$ — екі түбір.' if n == 2 else ', $D=0$ — бір түбір.' if n else ', $D<0$ — нақты түбір жоқ.'), r'D=b^2-4ac'
@T(3, 'A', 'Сызықтық')
def f(r):
    a, b, c = r.randint(2, 7), R(r, -15, 15), r.randint(5, 40); v = math.floor(Fr(c-b, a)); need(Fr(c-b, a).denominator > 1)
    return rf'${X(a)}{S(b)}\leq {c}$ теңсіздігінің ең үлкен бүтін шешімін табыңыз.', v, [v+1, v-1, c-b, -v], rf'$x\leq {N(Fr(c-b,a))}$, ең үлкен бүтін сан — ${v}$.', r'ax\leq b,\ a>0\Rightarrow x\leq\dfrac ba'
@T(3, 'A', 'Виет теоремасы')
def f(r):
    p, q = R(r, -7, 7), R(r, -7, 7); need(p != q); b = -(p+q); need(b)
    return rf'$x^2{S(b)[0]}{X(abs(b))}+c=0$ теңдеуінің бір түбірі ${p}$-ге тең. Екінші түбірін табыңыз.', q, [-q, p+q, p*q, -p], rf'Виет бойынша $x_1+x_2={-b}$ ⇒ $x_2={-b}-({p})={q}$.', r'x_1+x_2=-\dfrac ba'
# ---------- 4-апта
@T(4, 'A', 'Жоғары дәрежелі теңдеу')
def f(r):
    a, b, c = r.sample([x for x in range(-7, 8) if x], 3); s = a+b+c; need(s)
    return rf'$(x{S(-a)})(x{S(-b)})(x{S(-c)})=0$ теңдеуінің түбірлерінің қосындысын табыңыз.', s, [-s, a*b*c, abs(a)+abs(b)+abs(c), s+1, s-2], rf'Түбірлері: ${a}$, ${b}$, ${c}$; қосындысы ${s}$.', r'uvw=0\Rightarrow u=0,\ v=0,\ w=0'
@T(4, 'A', 'Жоғары дәрежелі теңдеу')
def f(r):
    a, c = r.randint(2, 6), r.choice([1, 2, 3])
    return rf'Теңдеуді шешіңіз: ${X(c,"x^3")}+{c*a**3}=0$', -a, [a, rf'\pm {a}', NO], rf'$x^3=-{a**3}$ ⇒ $x=-{a}$: куб түбір теріс саннан да шығады.', r'x^3=a\Rightarrow x=\sqrt[3]{a}'
@T(4, 'A', 'Жоғары дәрежелі теңдеу')
def f(r):
    a = r.randint(2, 6); need(a)
    return rf'$x^4={a**4}$ теңдеуінің барлық нақты түбірлерін көрсетіңіз.', rf'\pm {a}', [a, rf'\pm {a*a}', -a], rf'$x^2={a*a}$ ($x^2=-{a*a}$ мүмкін емес) ⇒ $x=\pm {a}$.', r'x^{2n}=a,\ a>0\Rightarrow x=\pm\sqrt[2n]{a}'
@T(4, 'A', 'Көпмүшені бөлу')
def f(r):
    a, b, c, x = r.choice([1, 2, 3]), R(r, -5, 5), R(r, -9, 9), r.choice([-3, -2, 2, 3]); v = a*x**3+b*x*x+c
    return rf'$P(x)={X(a,"x^3")}{S(b)[0]}{X(abs(b),"x^2")}{S(c)}$ болса, $P({x})$ мәнін табыңыз.', v, [-a*x**3+b*x*x+c, a*x**3-b*x*x+c, v-2*c, v+x], rf'$P({x})={a}\cdot({x**3}){S(b)}\cdot {x*x}{S(c)}={v}$.', r'P(a):\ x=a'
@T(4, 'A', 'Көпмүшені бөлу')
def f(r):
    m, n, k = r.randint(2, 4), r.randint(2, 5), r.randint(1, 4); a, b = r.randint(1, 5), r.randint(1, 5); v = m*n+k
    return rf'$(x^{m}+{a})^{n}\cdot(x-{b})^{k}$ көпмүшесінің дәрежесін табыңыз.'.replace('^1$', '$'), v, [m+n+k, m*n*k, m*n, v+1, v-1], rf'${m}\cdot {n}+{k}={v}$.', r'\deg(P^nQ^k)=n\deg P+k\deg Q'
@T(4, 'A', 'Жоғары дәрежелі теңдеу')
def f(r):
    a, c = r.randint(2, 9), r.choice([1, 2, 3, 5])
    return rf'${X(c,"x^3")}-{X(c*a*a)}=0$ теңдеуінің ең үлкен түбірін табыңыз.', a, [0, a*a, -a, c*a], rf'${X(c)}(x^2-{a*a})=0$ ⇒ $x=0$, $x=\pm {a}$; ең үлкені ${a}$.', r'x(x^2-a^2)=0\Rightarrow x=0,\ x=\pm a'
@T(4, 'A', 'Квадрат теңсіздік')
def f(r):
    a = R(r, -6, 3); b = a+r.randint(2, 5); L = list(range(a, b+1)); s = sum(L); need(a+b and a*b)
    return rf'${sq(-(a+b), a*b)}\leq 0$ теңсіздігінің барлық бүтін шешімдерінің қосындысын табыңыз.', s, [sum(L[1:-1]), len(L), a+b, s+b, s-1], rf'Шешімі $[{a};\,{b}]$; бүтін сандар қосындысы ${s}$.', r'a>0:\ ax^2+bx+c\leq0\Rightarrow[x_1;x_2]'
@T(4, 'A', 'Квадрат теңсіздік')
def f(r):
    a = R(r, -9, 9); k = r.choice(['>', r'\leq', '<', r'\geq'])
    A = {'>': out(a, a), r'\leq': rf'x={a}', '<': NO, r'\geq': ALL}
    return rf'Теңсіздікті шешіңіз: $(x{S(-a)})^2{k} 0$', A[k], [v for kk, v in A.items() if kk != k], rf'Квадрат әрқашан $\geq 0$, тек $x={a}$ болғанда нөлге тең.', r'(x-a)^2\geq 0'
@T(4, 'A', 'Квадрат теңсіздік')
def f(r):
    a = R(r, -7, 4); b = a+r.randint(2, 7); need(a+b and b)
    return rf'Шешімі $({a};\,{b})$ аралығы болатын квадрат теңсіздікті көрсетіңіз.', sq(-(a+b), a*b)+'<0', [sq(-(a+b), a*b)+'>0', sq(a+b, a*b)+'<0', sq(a+b, a*b)+'>0'], rf'$(x{S(-a)})(x{S(-b)})<0$ — түбірлер арасы.', r'(x-x_1)(x-x_2)<0\Rightarrow(x_1;x_2)'
@T(4, 'A', 'Квадрат теңсіздік')
def f(r):
    b, c = r.randint(1, 5), r.randint(8, 15); p, q = r.randint(1, 5), r.randint(1, 5); need(p != q)
    return 'Барлық нақты $x$ үшін орындалатын теңсіздікті көрсетіңіз.', sq(b, c)+'>0', [sq(-(p+q), p*q)+'>0', sq(b, c)+'<0', f'x^2-{p*p+q}>0'], rf'${sq(b,c)}$ үшмүшесінде $D={b*b}-{4*c}<0$ және $a=1>0$, сондықтан ол әрқашан оң.', r'a>0,\ D<0\Rightarrow ax^2+bx+c>0'
@T(4, 'B', 'Квадрат теңсіздік')
def f(r):
    a = R(r, -7, 3); b = a+r.randint(2, 8); p, q = -(a+b), a*b; need(b and p and p+q)
    return rf'$x^2+px+q<0$ теңсіздігінің шешімі $({a};\,{b})$. $p+q$ мәнін табыңыз.', p+q, [-p+q, p-q, p*q, -(p+q)], rf'Виет бойынша $p=-({a}{S(b)})={p}$, $q={q}$; $p+q={p+q}$.', r'p=-(x_1+x_2),\ q=x_1x_2'
# ---------- 5-апта
@T(5, 'A', 'Модуль теңдеу')
def f(r):
    a, b = R(r, -9, 9), r.randint(2, 12); need(abs(a) != b)
    return rf'$|x{S(-a)}|={b}$ теңдеуінің түбірлерінің қосындысын табыңыз.', 2*a, [2*b, a, a*a-b*b, -2*a], rf'$x={a}\pm {b}$; қосындысы $2\cdot({a})={2*a}$.', r'|x-a|=b\Rightarrow x=a\pm b'
@T(5, 'A', 'Модуль теңдеу')
def f(r):
    a, b = R(r, -9, 9), R(r, -9, 9); need(a != b and a+b); v = Fr(a+b, 2)
    return rf'Теңдеуді шешіңіз: $|x{S(-a)}|=|x{S(-b)}|$', v, [Fr(abs(a-b), 2), -v, a+b, NO], rf'${a}$ және ${b}$ нүктелерінен бірдей қашықтық — кесіндінің ортасы: $\dfrac{{{a}{S(b)}}}{{2}}={N(v)}$.', r'|x-a|=|x-b|\Rightarrow x=\dfrac{a+b}{2}'
@T(5, 'A', 'Бөлшек рационал')
def f(r):
    c, x, b = R(r, -6, 6), R(r, -9, 9), R(r, -7, 7); a = c*(x-b); need(a and x != b)
    return rf'Теңдеуді шешіңіз: $\dfrac{{{a}}}{{x{S(-b)}}}={c}$', x, [x-b, x-2*b, -x, b, x+c], rf'$x{S(-b)}={a}:({c})={x-b}$ ⇒ $x={x}$.', r'\dfrac{a}{x-b}=c\Rightarrow x-b=\dfrac ac'
@T(5, 'A', 'Бөлшек рационал')
def f(r):
    x = r.randint(4, 15); ds = [d for d in range(2, x*x) if x*x % d == 0 and d != x]; need(ds); a = r.choice(ds); b = x*x//a; need(b > 1)
    return rf'$\dfrac{{x}}{{{a}}}=\dfrac{{{b}}}{{x}}$ теңдеуінің оң түбірін табыңыз.', x, [x*x, a+b, abs(a-b) or 1, x+2], rf'$x^2={a}\cdot {b}={x*x}$ ⇒ $x={x}$.', r'\dfrac ab=\dfrac cd\Rightarrow ad=bc'
@T(5, 'A', 'Модуль анықтамасы')
def f(r):
    a, b = -r.randint(2, 15), r.randint(2, 15); need(-a != b)
    return rf'Координаталық түзудегі $A({a})$ және $B({b})$ нүктелерінің арақашықтығын табыңыз.', b-a, [abs(a+b), a-b, -a*b, a+b], rf'$|{b}-({a})|={b-a}$.', r'AB=|a-b|'
@T(5, 'A', 'Модуль анықтамасы')
def f(r):
    n, m = r.randint(2, 9), r.randint(1, 9); need(n != m)
    return rf'$x<0$ болса, $|{n}x|+{X(m)}$ өрнегін ықшамдаңыз.', X(m-n), [X(n+m), X(n-m), X(-n-m)], rf'$x<0$ ⇒ $|{n}x|=-{n}x$; $-{n}x+{X(m)}={X(m-n)}$.', r'x<0\Rightarrow|x|=-x'
@T(5, 'A', 'Модуль анықтамасы')
def f(r):
    a = r.randint(4, 30)
    return rf'Модулі ${a}$-ден кіші бүтін сандардың санын табыңыз.', 2*a-1, [2*a+1, a-1, 2*a, a], rf'$-{a-1}$-ден ${a-1}$-ге дейін: $2\cdot {a-1}+1={2*a-1}$.', r'|x|<n\Leftrightarrow -n<x<n'
@T(5, 'A', 'Күрделі жүйе')
def f(r):
    x, y = R(r, -6, 8), R(r, -6, 8); need(x != y); s, p = x+y, x*y; need(s)
    return rf'$x+y={s}$, $xy={p}$ болса, $x^2+y^2$ мәнін табыңыз.', s*s-2*p, [s*s+2*p, s*s, s*s-p, s*s-4*p], rf'$x^2+y^2=(x+y)^2-2xy={s*s}-2\cdot({p})={s*s-2*p}$.', r'x^2+y^2=(x+y)^2-2xy'
@T(5, 'B', 'Модуль теңдеу')
def f(r):
    a, b = r.randint(1, 9), r.randint(1, 9); n = len({x for t in (a+b, a-b) if t >= 0 for x in (t, -t)})
    return rf'$||x|-{a}|={b}$ теңдеуінің неше түбірі бар?', n, [x for x in (1, 2, 3, 4) if x != n], rf'$|x|={a+b}$ немесе $|x|={a-b}$ ⇒ {n} түбір.', r'|u|=b\Rightarrow u=\pm b'
@T(5, 'B', 'Күрделі жүйе')
def f(r):
    x, y = R(r, -6, 8), R(r, -6, 8); s, k, p = x+y, x*x+y*y, x*y; need(s and x != y)
    return rf'Жүйеден $xy$ мәнін табыңыз: $\begin{{cases}}x+y={s}\\x^2+y^2={k}\end{{cases}}$', p, [2*p, -p, s*s-k+p, k-s], rf'$2xy=(x+y)^2-(x^2+y^2)={s*s}-{k}={2*p}$ ⇒ $xy={p}$.', r'2xy=(x+y)^2-(x^2+y^2)'
@T(5, 'B', 'Бөлшек рационал')
def f(r):
    p, q = R(r, -9, 9), R(r, -9, 9); need(p < q and p != -q)
    return rf'$x{"+" if p*q>0 else "-"}\dfrac{{{abs(p*q)}}}{{x}}={p+q}$ теңдеуінің үлкен түбірін табыңыз.', q, [p, -p if -p != q else p+q, p+q, p*q], rf'$x^2{S(-(p+q))}x{S(p*q)}=0$ ⇒ $x={p}$, $x={q}$; үлкені ${q}$.', r'x+\dfrac cx=b\Rightarrow x^2-bx+c=0'
@T(5, 'B', 'Модуль теңдеу')
def f(r):
    a, b = R(r, -8, 8), R(r, -8, 8); need(a != b and a+b)
    return rf'$|x{S(-a)}|\cdot(x{S(-b)})=0$ теңдеуінің түбірлерінің қосындысын табыңыз.', a+b, [a, b, a*b, -(a+b), a-b], rf'$x={a}$ немесе $x={b}$; қосындысы ${a+b}$.', r'|u|\cdot v=0\Rightarrow u=0,\ v=0'
# ---------- 6-апта
@T(6, 'A', 'Модуль теңсіздік')
def f(r):
    a = r.randint(2, 20); k = r.choice([0, 1])
    return (rf'Теңсіздікті шешіңіз: $|x|\geq {a}$', rf'(-\infty;\,-{a}]\cup[{a};\,+\infty)', [rf'[-{a};\,{a}]', rf'[{a};\,+\infty)', rf'(-\infty;\,-{a}]'], rf'Нөлден қашықтық ${a}$-ден кем емес: $x\leq -{a}$ немесе $x\geq {a}$.', r'|x|\geq a\Rightarrow x\leq-a,\ x\geq a')
@T(6, 'A', 'Модуль теңсіздік')
def f(r):
    a = R(r, -12, 12)
    return rf'Теңсіздікті шешіңіз: $|x{S(-a)}|\leq 0$', rf'x={a}', [ALL, NO, rf'(-\infty;\,{a}]'], rf'Модуль теріс болмайды, тек $x={a}$ болғанда нөлге тең.', r'|u|\leq0\Leftrightarrow u=0'
@T(6, 'A', 'Модуль теңсіздік')
def f(r):
    a, b = R(r, -9, 9), r.randint(1, 9)
    return rf'Теңсіздікті шешіңіз: $|x{S(-a)}|>-{b}$', ALL, [NO, I(a-b, a+b), out(a-b, a+b)], rf'Модуль $\geq 0$, ал $-{b}$ теріс: теңсіздік кез келген $x$ үшін орындалады.', r'|u|\geq0'
@T(6, 'A', 'Модуль теңсіздік')
def f(r):
    a, b = R(r, -9, 9), r.randint(2, 12)
    return rf'$|x{S(-a)}|\leq {b}$ теңсіздігінің шешімі болатын кесіндінің ұзындығын табыңыз.', 2*b, [b, 2*b+1, abs(2*a) if abs(a) != b else 4*b, 2*b-1], rf'$[{a-b};\,{a+b}]$, ұзындығы $2\cdot {b}={2*b}$.', r'|x-a|\leq b\Rightarrow[a-b;a+b]'
@T(6, 'A', 'Модуль теңсіздік')
def f(r):
    c, b = R(r, -8, 8), r.randint(2, 9)
    return rf'Шешімі $[{c-b};\,{c+b}]$ кесіндісі болатын теңсіздікті көрсетіңіз.', rf'|x{S(-c)}|\leq {b}', [rf'|x{S(c)}|\leq {b}', rf'|x{S(-c)}|\geq {b}', rf'|x{S(-c)}|\leq {2*b}'], rf'Ортасы ${c}$, жарты ұзындығы ${b}$ ⇒ $|x{S(-c)}|\leq {b}$.', r'|x-c|\leq r\Leftrightarrow[c-r;c+r]'
@T(6, 'A', 'Иррационал теңсіздік')
def f(r):
    a = r.randint(2, 12)
    return rf'Теңсіздікті шешіңіз: $\sqrt{{x}}>{a}$', rf'({a*a};\,+\infty)', [rf'({a};\,+\infty)', rf'[0;\,{a*a})', out(-a*a, a*a)], rf'Екі жағы теріс емес: $x>{a}^2={a*a}$.', r'\sqrt{x}>a\geq0\Rightarrow x>a^2'
@T(6, 'A', 'Иррационал теңсіздік')
def f(r):
    a = R(r, -9, 9); b = r.randint(1, 9)
    return rf'Теңсіздікті шешіңіз: $\sqrt{{x{S(-a)}}}\geq -{b}$', rf'[{a};\,+\infty)', [NO, ALL, rf'[{a+b*b};\,+\infty)'], rf'Түбір әрқашан $\geq 0>-{b}$; анықталу облысы $x\geq {a}$ қана қажет.', r'\sqrt{u}\geq0,\ u\geq0'
@T(6, 'A', 'Иррационал теңдеу')
def f(r):
    a = r.randint(2, 15)
    return rf'Теңдеуді шешіңіз: $\sqrt{{x^2}}={a}$', rf'\pm {a}', [a, a*a, rf'\pm {a*a}'], rf'$\sqrt{{x^2}}=|x|={a}$ ⇒ $x=\pm {a}$.', r'\sqrt{x^2}=|x|'
@T(6, 'A', 'Иррационал теңдеу')
def f(r):
    a, b = R(r, -9, 9), R(r, -5, 5); x = b**3+a
    return rf'Теңдеуді шешіңіз: $\sqrt[3]{{x{S(-a)}}}={b}$', x, [b**3-a, b*b+a, -x if x else 1, 3*b+a], rf'$x{S(-a)}=({b})^3={b**3}$ ⇒ $x={x}$.', r'\sqrt[3]{u}=b\Rightarrow u=b^3'
@T(6, 'A', 'Иррационал теңдеу')
def f(r):
    a = R(r, -4, 9); b = a-r.randint(1, 8); need(b and a+b)
    return rf'Теңдеуді шешіңіз: $(x{S(-b)})\sqrt{{x{S(-a)}}}=0$', a, [rf'{b};\ {a}', b, NO], rf'$x={b}$ анықталу облысына ($x\geq {a}$) кірмейді, түбірі тек $x={a}$.', r'u\sqrt v=0\Rightarrow v=0\ \text{не}\ u=0,\ v>0'
@T(6, 'A', 'Иррационал теңдеу')
def f(r):
    x, b = r.randint(2, 12), r.randint(1, 6); y = x-b; need(y > 0); a = y*y-x; need(a)
    w = 2*b+1-x; need(w != x and x+1 != w)
    return rf'Төмендегі сандардың қайсысы $\sqrt{{x{S(a)}}}=x-{b}$ теңдеуінің түбірі болады?', x, [w, b, x+1], rf'Тексеру: $\sqrt{{{x}{S(a)}}}=\sqrt{{{y*y}}}={y}$ және ${x}-{b}={y}$.', r'\sqrt u=v\Rightarrow u=v^2,\ v\geq0'
@T(6, 'A', 'Иррационал теңдеу')
def f(r):
    a, c = R(r, -8, 8), r.randint(2, 7); b = r.randint(2, 6)
    return rf'${b}\sqrt{{x{S(-a)}}}={b*c}$ теңдеуінің түбірін табыңыз.', c*c+a, [c*c-a, (b*c)**2+a, c+a if c+a != c*c+a else c, c*c], rf'$\sqrt{{x{S(-a)}}}={c}$ ⇒ $x={c*c}{S(a)}={c*c+a}$.', r'\sqrt u=c\Rightarrow u=c^2'
@T(6, 'B', 'Иррационал теңсіздік')
def f(r):
    a = R(r, -9, 3); b = a+r.randint(3, 12); need(b)
    return rf'$y=\sqrt{{x{S(-a)}}}+\sqrt{{{b}-x}}$ функциясының анықталу облысындағы бүтін сандар санын табыңыз.', b-a+1, [b-a, b-a-1, b-a+2, abs(a+b)], rf'${a}\leq x\leq {b}$; бүтін сандар саны ${b}-({a})+1={b-a+1}$.', r'\sqrt u:\ u\geq0'
@T(6, 'B', 'Модуль теңсіздік')
def f(r):
    a, b = R(r, -5, 6), r.randint(3, 8); c = r.randint(a-b+1, a+b-2); n = a+b-c
    return rf'$\begin{{cases}}|x{S(-a)}|\leq {b}\\x>{c}\end{{cases}}$ жүйесінің бүтін шешімдерінің санын табыңыз.', n, [n+1, 2*b+1, n-1, n+2], rf'$[{a-b};\,{a+b}]$ және $x>{c}$ ⇒ $({c};\,{a+b}]$: {n} бүтін сан.', r'|x-a|\leq b\Rightarrow a-b\leq x\leq a+b'
@T(6, 'B', 'Иррационал теңсіздік')
def f(r):
    k = r.randint(2, 5); a = r.randint(1, 5)*(k-1); lim = a//(k-1)
    return rf'Теңсіздікті шешіңіз: $\sqrt{{x+{a}}}\geq\sqrt{{{k}x}}$', rf'[0;\,{lim}]', [rf'(-\infty;\,{lim}]', rf'[-{a};\,{lim}]', rf'[{lim};\,+\infty)'], rf'$x\geq 0$ және $x+{a}\geq {k}x$ ⇒ $0\leq x\leq {lim}$.', r'\sqrt u\geq\sqrt v\Leftrightarrow u\geq v\geq0'
# ---------- 7-апта
@T(7, 'A', 'Логарифм')
def f(r):
    a = r.choice([2, 3, 4, 5, 6]); b = r.choice([2, 3, -1, -2]); v = Fr(a)**b
    return rf'$\log_{{{a}}}x={b}$ болса, $x$-ті табыңыз.', v, [a*b, Fr(1)/v, Fr(b)**a if b > 0 and Fr(b)**a != v else -a*abs(b)-1, a+b], rf'$x={a}^{{{b}}}={N(v)}$.', r'\log_a x=b\Leftrightarrow x=a^b'
@T(7, 'A', 'Логарифм')
def f(r):
    a, b = r.randint(2, 9), r.choice([2, 3]); need(a**b < 800)
    return rf'$\log_{{x}}{a**b}={b}$ теңдігінен $x$ негізін табыңыз.', a, [a**b//b if a**b % b == 0 else a+b, a**b-b, a*b, a+1], rf'$x^{b}={a**b}$, $x>0$ ⇒ $x={a}$.', r'\log_x c=b\Leftrightarrow x^b=c'
@T(7, 'A', 'Көрсеткіштік теңдеу')
def f(r):
    a, k, c = r.choice([2, 3, 5]), r.choice([1, 2, 3]), r.randint(3, 11); need(a**k < 100)
    return rf'${a}^x={c}$ болса, ${a}^{{x+{k}}}$ мәнін табыңыз.', c*a**k, [c+a**k, c+k, c*k*a if c*k*a != c*a**k else c*a+1, c**k if c**k != c*a**k else c], rf'${a}^{{x+{k}}}={a}^x\cdot {a}^{k}={c}\cdot {a**k}={c*a**k}$.', r'a^{x+k}=a^x\cdot a^k'
@T(7, 'A', 'Көрсеткіштік теңдеу')
def f(r):
    a, c = r.choice([2, 3, 5, 7]), r.randint(3, 13)
    return rf'${a}^x={c}$ болса, ${a*a}^x$ мәнін табыңыз.', c*c, [2*c, c*a, c+a, c*c+1], rf'${a*a}^x=({a}^x)^2={c}^2={c*c}$.', r'(a^2)^x=(a^x)^2'
@T(7, 'A', 'Логарифмнің қасиеттері')
def f(r):
    a = r.choice([2, 3, 5, 7]); c = r.choice([1.5, 2.5, 0.4, 3.2, 1.7])
    return rf'$\log_{{{a}}}b={N(c)}$ болса, $\log_{{{a}}}({a}b)$ мәнін табыңыз.', N(1+c), [N(c), N(round(a*c, 2)), N(round(a+c, 2)), N(round(c+2, 2))], rf'$\log_{{{a}}}{a}+\log_{{{a}}}b=1+{N(c)}={N(1+c)}$.', r'\log_a(ab)=1+\log_a b'
@T(7, 'A', 'Логарифм')
def f(r):
    a = r.choice([2, 3, 5]); n = r.randint(2, 5 if a == 2 else 3); c = r.randint(a**n+1, a**(n+1)-1)
    return rf'$\log_{{{a}}}{c}$ саны қай екі тізбектес бүтін санның арасында жатады?', rf'{n}\ \text{{және}}\ {n+1}', [rf'{n+1}\ \text{{және}}\ {n+2}', rf'{n-1}\ \text{{және}}\ {n}', rf'{n+2}\ \text{{және}}\ {n+3}'], rf'${a}^{n}={a**n}<{c}<{a**(n+1)}={a}^{n+1}$.', r'a^n<c<a^{n+1}\Rightarrow n<\log_a c<n+1'
@T(7, 'A', 'Көрсеткіштік теңсіздік')
def f(r):
    a, b, s = r.randint(2, 9), r.randint(1, 9), r.choice([0, 1])
    return rf'Теңсіздікті шешіңіз: ${a}^x{"<" if s else ">"}-{b}$', NO if s else ALL, [ALL if s else NO, r'(-\infty;\,0)', r'(0;\,+\infty)'], rf'${a}^x>0$ әрқашан, сондықтан теңсіздік '+('ешқашан орындалмайды.' if s else 'барлық $x$ үшін орындалады.'), r'a^x>0'
@T(7, 'A', 'Логарифмнің қасиеттері')
def f(r):
    a, k, m, c = r.choice([2, 3, 5]), r.randint(2, 6), r.randint(1, 4), r.randint(2, 5); need(a**m < 200 and k*m != a**m*k)
    return rf'Есептеңіз: ${k}\log_{{{a}}}{a**m}-{c}\log_{{{a}}}1$'.replace('{2}{', '{2}{'), k*m, [k*m-c, k*a**m-c, k+m if k+m != k*m else k*m+1, m], rf'${k}\cdot {m}-{c}\cdot 0={k*m}$.', r'\log_a a^m=m,\ \log_a1=0'
@T(7, 'A', 'Логарифмнің қасиеттері')
def f(r):
    c, n = r.choice([0.3, 0.6, 1.4, 1.2, 0.7]), r.choice([10, 100, 1000]); k = len(str(n))-1; v = round(k+c, 2)
    return rf'$\lg a={N(c)}$ болса, $\lg({n}a)$ мәнін табыңыз.', N(v), [N(round(k*c, 2)) if round(k*c, 2) != c else N(round(c+3, 2)), N(round(n*c, 1)), N(c), N(round(abs(k-c), 2))], rf'$\lg {n}+\lg a={k}+{N(c)}={N(v)}$.', r'\lg(xy)=\lg x+\lg y'
@T(7, 'B', 'Көрсеткіштік теңдеу')
def f(r):
    a, c = r.choice([2, 3, 5]), r.randint(3, 9)
    return rf'${a}^x+{a}^{{-x}}={c}$ болса, ${a*a}^x+{a*a}^{{-x}}$ мәнін табыңыз.', c*c-2, [c*c, c*c+2, 2*c, c*c-1], rf'$({a}^x+{a}^{{-x}})^2={a*a}^x+2+{a*a}^{{-x}}={c*c}$ ⇒ ${c*c}-2={c*c-2}$.', r'(u+u^{-1})^2=u^2+2+u^{-2}'
@T(7, 'B', 'Логарифмнің қасиеттері')
def f(r):
    c, k = r.randint(2, 7), r.randint(2, 9); v = Fr(k, c)
    return rf'$\log_a b={c}$ болса, $\log_b a^{k}$ мәнін табыңыз.', v, [k*c, Fr(c, k) if c != k else 2*c, Fr(1, k*c), k+c], rf'$\log_b a=\dfrac{{1}}{{{c}}}$, $\log_b a^{k}={k}\cdot\dfrac{{1}}{{{c}}}={N(v)}$.', r'\log_b a=\dfrac{1}{\log_a b}'
@T(7, 'B', 'Көрсеткіштік теңдеу')
def f(r):
    k, m = r.choice([(2, 5), (4, 25)]); n = r.randint(2, 5); e = 1 if k == 2 else 2; v = Fr(-n, e)
    return rf'Теңдеуді шешіңіз: ${k}^x\cdot {m}^x={N(float(Fr(1,10**n)))if n<5 else "0{,}00001"}$', v, [-v, -n-1, Fr(n, e)+1, v+1 if v+1 else 5], rf'${k}^x\cdot {m}^x={k*m}^x=10^{{-{n}}}$ ⇒ $x={N(v)}$.', r'a^x b^x=(ab)^x'
# ---------- 8-апта
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, b = r.randint(2, 12), r.choice([2, 3]); need(a**b < 1000)
    return rf'Теңдеуді шешіңіз: $\log_x {a**b}={b}$', a, [rf'\pm {a}', a**b//2, a*b if a*b != a else 1], rf'$x^{b}={a**b}$, $x>0$, $x\ne1$ ⇒ $x={a}$.', r'\log_x c=b\Rightarrow x^b=c,\ x>0,\ x\neq1'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, b, c = r.choice([2, 3, 5, 7]), r.randint(2, 9), r.randint(2, 9)
    return rf'Теңдеуді шешіңіз: $\log_{{{a}}}x=\log_{{{a}}}{b}+\log_{{{a}}}{c}$', b*c, [b+c if b+c != b*c else b*c+1, a**(b+c) if a**(b+c) < 9999 else a+b+c+1, b**c if b**c != b*c else b*c+3, a*b*c], rf'$\log_{{{a}}}x=\log_{{{a}}}({b}\cdot {c})$ ⇒ $x={b*c}$.', r'\log_a b+\log_a c=\log_a bc'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, b, c = r.choice([2, 3, 5, 7]), r.randint(2, 12), r.randint(2, 9); n = b*c
    return rf'Теңдеуді шешіңіз: $\log_{{{a}}}x=\log_{{{a}}}{n}-\log_{{{a}}}{c}$', b, [n-c if n-c != b else b+1, n*c, Fr(c, n) if c != n else 1, a**b if a**b != b else b+4], rf'$x=\dfrac{{{n}}}{{{c}}}={b}$.', r'\log_a b-\log_a c=\log_a\dfrac bc'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, b = r.choice([2, 3, 5, 7]), r.randint(2, 13)
    return rf'Теңдеуді шешіңіз: $2\log_{{{a}}}x=\log_{{{a}}}{b*b}$', b, [rf'\pm {b}', Fr(b*b, 2), b*b], rf'$x^2={b*b}$, анықталу облысы $x>0$ ⇒ $x={b}$.', r'2\log_a x=\log_a x^2,\ x>0'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, k = r.choice([2, 3, 5]), r.randint(1, 3)
    return rf'Теңдеуді шешіңіз: $\log_{{{a}}}x^2={2*k}$', rf'\pm {a**k}', [a**k, a**(2*k), rf'\pm {a**(2*k)}'], rf'$x^2={a}^{{{2*k}}}={a**(2*k)}$, $x\ne0$ ⇒ $x=\pm {a**k}$.', r'\log_a x^2=2k\Rightarrow x=\pm a^k'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, b = r.choice([2, 3, 4, 5, 6, 7]), r.randint(2, 12); need(a != b)
    return rf'Теңдеуді шешіңіз: $\log_{{{a}}}\left(\log_{{{b}}}x\right)=0$', b, [1, a, 0 if b != 1 else 2, a*b], rf'$\log_{{{b}}}x={a}^0=1$ ⇒ $x={b}$.', r'\log_a u=0\Rightarrow u=1'
@T(8, 'A', 'Логарифмдік теңсіздік')
def f(r):
    a = r.randint(2, 9); b = r.choice(['lg', *[f'log_{{{x}}}' for x in (3, 5, 7)]])
    return rf'$y=\{b}\left(x^2-{a*a}\right)$ функциясының анықталу облысын табыңыз.', out(-a, a), [rf'(-{a};\,{a})', rf'({a};\,+\infty)', out(-a*a, a*a)], rf'$x^2-{a*a}>0$ ⇒ $x<-{a}$ немесе $x>{a}$.', r'\log_a u:\ u>0'
@T(8, 'A', 'Логарифмдік теңсіздік')
def f(r):
    a, b = r.choice([2, 3, 4, 5]), r.choice([2, 3])
    return rf'$\log_{{{a}}}x\geq {b}$ теңсіздігінің ең кіші бүтін шешімін табыңыз.', a**b, [a**b+1, a*b if a*b != a**b else a**b-1, 1, b**a if b**a != a**b else a+b], rf'$x\geq {a}^{b}={a**b}$.', r'a>1:\ \log_a x\geq b\Rightarrow x\geq a^b'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, b, c = r.choice([2, 3, 5, 7]), R(r, -8, 8), r.randint(2, 15); x = c-b; need(x and x != c)
    return rf'Теңдеуді шешіңіз: ${a}^{{\log_{{{a}}}(x{S(b)})}}={c}$', x, [c, c+b, a**2+c, -x], rf'$x{S(b)}={c}$ ⇒ $x={x}$ (${x}{S(b)}>0$).', r'a^{\log_a u}=u,\ u>0'
@T(8, 'A', 'Логарифмдік теңдеу')
def f(r):
    a, k = r.choice([2, 3, 5]), r.choice([1, 2])
    return rf'$\log_{{{a}}}^2 x={k*k}$ теңдеуінің түбірлерінің көбейтіндісін табыңыз.', 1, [-k*k if k > 1 else 0, a**(2*k), Fr(1, a**(2*k)), 0 if k > 1 else a], rf'$\log_{{{a}}}x=\pm {k}$ ⇒ $x={a**k}$, $x=\dfrac{{1}}{{{a**k}}}$; көбейтіндісі $1$.', r'\log_a^2x=k^2\Rightarrow x=a^{\pm k}'
# ---------- 13-апта
@T(13, 'A', 'Арифметикалық прогрессия')
def f(r):
    a, d = R(r, -12, 15), R(r, 2, 11); b = a+2*d
    return rf'${a};\ x;\ {b}$ сандары арифметикалық прогрессия құрайды. $x$-ті табыңыз.', a+d, [d, a+b if a+b != a+d else 2*b, b-1 if b-1 != a+d else b, a+d+1], rf'$x=\dfrac{{{a}{S(b)}}}{{2}}={a+d}$.', r'a_n=\dfrac{a_{n-1}+a_{n+1}}{2}'
@T(13, 'A', 'Арифметикалық прогрессия')
def f(r):
    k, b = R(r, -9, 9), R(r, -12, 12); need(k != b and k+b != k)
    return rf'$a_n={X(k,"n")}{S(b)}$ арифметикалық прогрессиясының айырмасын табыңыз.', k, [b, k+b, -k, k-b], rf'$d=a_{{n+1}}-a_n={k}$, яғни $n$-нің коэффициенті.', r'a_n=dn+(a_1-d)'
@T(13, 'A', 'Арифметикалық прогрессия')
def f(r):
    n = r.randint(8, 40)
    return rf'Алғашқы ${n}$ тақ натурал санның қосындысын табыңыз.', n*n, [n*(n+1), n*(n+1)//2, n*(2*n-1), n*n-1], rf'$1+3+5+\ldots+{2*n-1}={n}^2={n*n}$.', r'1+3+\ldots+(2n-1)=n^2'
@T(13, 'A', 'Арифметикалық прогрессия')
def f(r):
    n, d, a = r.randint(4, 15), R(r, -6, 7), R(r, -12, 15); v = a+(n-1)*d
    return rf'Арифметикалық прогрессияда $a_{{{n}}}={v}$, $d={d}$. $a_1$-ді табыңыз.', a, [v-n*d, v+(n-1)*d, -a, a+2*d], rf'$a_1={v}-{n-1}\cdot({d})={a}$.', r'a_1=a_n-(n-1)d'
@T(13, 'A', 'Арифметикалық прогрессия')
def f(r):
    d, a = r.randint(2, 7), -r.randint(15, 60); n = math.floor(Fr(-a, d))+2; need(a+(n-1)*d > 0 >= a+(n-2)*d and a % d)
    return rf'Арифметикалық прогрессияда $a_1={a}$, $d={d}$. Алғашқы оң мүшесінің нөмірін табыңыз.', n, [n-1, n+1, n-2, n+2], rf'${a}+(n-1)\cdot {d}>0$ ⇒ $n>{N(Fr(-a,d)+1)}$ ⇒ $n={n}$.', r'a_1+(n-1)d>0'
@T(13, 'A', 'Арифметикалық прогрессия')
def f(r):
    d, a, n = r.randint(3, 9), r.randint(2, 20), r.randint(9, 30); b = a+(n-1)*d
    return rf'${a};\ {a+d};\ {a+2*d};\ \ldots;\ {b}$ арифметикалық прогрессиясында неше мүше бар?', n, [n-1, n+1, n+2, n-2], rf'$n=\dfrac{{{b}-{a}}}{{{d}}}+1={n}$.', r'n=\dfrac{a_n-a_1}{d}+1'
@T(13, 'A', 'Тізбек')
def f(r):
    a, b = r.randint(1, 6), r.randint(1, 7); L = [a, b]
    while len(L) < 8: L.append(L[-1]+L[-2])
    n = r.choice([6, 7]); need(a != b)
    return rf'Тізбек $a_1={a}$, $a_2={b}$, $a_{{n+2}}=a_{{n+1}}+a_n$ формуласымен берілген. $a_{n}$-ны табыңыз.', L[n-1], [L[n-2], L[n], L[n-1]+a, L[n-1]-1], r'Мүшелері: $'+r';\ '.join(map(str, L[:n]))+'$.', r'a_{n+2}=a_{n+1}+a_n'
@T(13, 'A', 'Тізбек')
def f(r):
    n, b = r.randint(4, 14), r.randint(1, 12); v = n*n+b*n
    return rf'$a_n=n^2+{b}n$ тізбегінің нешінші мүшесі ${v}$-ге тең?'.replace('+1n', '+n'), n, [n+b, n+1, n-1, n+2], rf'$n^2+{b}n={v}$ ⇒ $n={n}$ ($n>0$), екінші түбірі $-{n+b}$ жарамайды.', r'n^2+bn-c=0,\ n\in\mathbb N'
@T(13, 'B', 'Арифметикалық прогрессия')
def f(r):
    x, p, q, k = r.randint(1, 9), R(r, -5, 6), R(r, -5, 9), r.choice([3, 4]); m = 2*x*1; s = r.randint(1, 7)
    # x+p, 2x+s, kx+q : 2(2x+s)=x+p+kx+q -> x(4-1-k)=p+q-2s
    c = 3-k; need(c); p2 = c*x+2*s-q; need(p2)
    return rf'$x{S(p2)};\ 2x+{s};\ {k}x{S(q)}$ сандары арифметикалық прогрессия құрайды. $x$-ті табыңыз.', x, [-x, x+1, x+2, 2*x], rf'$2(2x+{s})=(x{S(p2)})+({k}x{S(q)})$ ⇒ $x={x}$.', r'2b=a+c'
@T(13, 'B', 'Арифметикалық прогрессия')
def f(r):
    a, d, k = R(r, -9, 12), r.randint(2, 7), r.randint(3, 8); b = a+(k+1)*d
    return rf'${a}$ және ${b}$ сандарының арасына ${k}$ сан қойып, арифметикалық прогрессия құрылды. Айырмасын табыңыз.', d, [Fr(b-a, k), Fr(b-a, k-1), d+1, k], rf'Барлығы ${k+2}$ мүше: $d=\dfrac{{{b}-({a})}}{{{k+1}}}={d}$.', r'd=\dfrac{b-a}{k+1}'
@T(13, 'B', 'Арифметикалық прогрессия')
def f(r):
    m, n = r.sample(range(3, 16), 2)
    return rf'Арифметикалық прогрессияда $a_{{{m}}}={n}$, $a_{{{n}}}={m}$. $a_{{{m+n}}}$-ді табыңыз.', 0, [m+n, 1, abs(m-n), -1], rf'$d=\dfrac{{{m}-{n}}}{{{n}-{m}}}=-1$; $a_{{{m+n}}}={n}+{n}\cdot(-1)=0$.', r'd=\dfrac{a_n-a_m}{n-m}'
@T(13, 'C', 'Арифметикалық прогрессия')
def f(r):
    m = r.randint(4, 12); n = m+2*r.randint(1, 5)
    return rf'Арифметикалық прогрессияда $a_1>0$ және $S_{{{m}}}=S_{{{n}}}$. $S_k$ қосындысы $k$-ның қандай мәнінде ең үлкен болады?', (m+n)//2, [m+n, (m+n)//2+1, n-m if n-m != (m+n)//2 else n, (m+n)//2-1], rf'$S_k$ — $k$-ға қатысты тармағы төмен парабола, төбесі ${m}$ мен ${n}$-нің ортасында: $\dfrac{{{m}+{n}}}{{2}}={(m+n)//2}$.', r'S_k=\dfrac d2k^2+\left(a_1-\dfrac d2\right)k'
@T(13, 'C', 'Арифметикалық прогрессия')
def f(r):
    p, q = r.choice([(2, 3), (3, 4), (3, 5), (4, 5), (4, 7), (5, 6)]); a, b, L = r.randint(1, 9), r.randint(1, 9), r.choice([100, 150, 200])
    A = set(range(a, L+1, p)); B = set(range(b, L+1, q)); n = len(A & B); need(n > 3 and a != b)
    t = min(A & B)
    return rf'${a};\ {a+p};\ {a+2*p};\ldots$ және ${b};\ {b+q};\ {b+2*q};\ldots$ прогрессияларының ${L}$-ден аспайтын неше ортақ мүшесі бар?', n, [n+1, n-1, len(A), n+3], rf'Ортақ мүшелері: бірінші мүшесі ${t}$, айырмасы ${p*q}$; ${t}+{p*q}(n-1)\leq {L}$ ⇒ $n={n}$.', r'd=\text{ЕКОЕ}(d_1;d_2)'
# ---------- 14-апта
@T(14, 'A', 'Геометриялық прогрессия')
def f(r):
    c, q = r.randint(2, 9), r.randint(2, 7); need(c != q)
    return rf'$b_n={c}\cdot {q}^{{n-1}}$ геометриялық прогрессиясының еселігін табыңыз.', q, [c, c*q, q-1 if q > 2 else q+1, c+q], rf'$q=\dfrac{{b_{{n+1}}}}{{b_n}}={q}$; ${c}$ — бірінші мүшесі.', r'b_n=b_1q^{n-1}'
@T(14, 'A', 'Геометриялық прогрессия')
def f(r):
    b, q, n = r.randint(1, 7), r.choice([2, 3, -2, 5]), r.choice([3, 4]); v = b*q**(n-1)
    return rf'Геометриялық прогрессияда $b_{n}={v}$, $q={q}$. $b_1$-ді табыңыз.', b, [Fr(v, q**n), v-(n-1)*q, -b, b*q], rf'$b_1=\dfrac{{{v}}}{{({q})^{n-1}}}={b}$.', r'b_1=\dfrac{b_n}{q^{n-1}}'
@T(14, 'A', 'Геометриялық прогрессия')
def f(r):
    v, k = r.randint(3, 12), r.randint(3, 8); j = r.choice([1, 2])
    return rf'Геометриялық прогрессияда $b_{{{k}}}={v}$. $b_{{{k-j}}}\cdot b_{{{k+j}}}$ көбейтіндісін табыңыз.', v*v, [2*v, v*k, v*v*v if v < 8 else v+k, v], rf'$b_{{{k-j}}}b_{{{k+j}}}=b_{{{k}}}^2={v}^2={v*v}$.', r'b_{n-k}b_{n+k}=b_n^2'
@T(14, 'A', 'Функция ұғымы')
def f(r):
    k, b, x = R(r, -7, 7), R(r, -9, 9), R(r, -8, 8); y = k*x+b; need(y != x)
    return rf'$f(x)={X(k)}{S(b)}$. $f(x)={y}$ болатын $x$ мәнін табыңыз.', x, [k*y+b, -x, Fr(y+b, k), y], rf'${X(k)}{S(b)}={y}$ ⇒ $x={x}$.', r'f(x)=c'
@T(14, 'A', 'Функция ұғымы')
def f(r):
    k, b, h = R(r, -8, 8), R(r, -9, 9), r.randint(2, 6); need(k*h != b)
    return rf'$f(x)={X(k)}{S(b)}$ болса, $f(x+{h})-f(x)$ айырмасын табыңыз.', k*h, [k*h+b, h, k, X(2*k)+S(2*b+k*h)], rf'${k}(x+{h}){S(b)}-({X(k)}{S(b)})={k*h}$.', r'f(x+h)-f(x)=kh'
@T(14, 'A', 'Анықталу облысы')
def f(r):
    a, k = r.randint(5, 40), r.choice([2, 3, 4, 5, 7]); v = a//k; need(a % k)
    return rf'$y=\sqrt{{{a}-{k}x}}$ функциясының анықталу облысындағы ең үлкен бүтін санды табыңыз.', v, [v+1, v-1, a, 0], rf'${a}-{k}x\geq 0$ ⇒ $x\leq {N(Fr(a,k))}$; ең үлкен бүтін — ${v}$.', r'\sqrt u:\ u\geq0'
@T(14, 'A', 'Анықталу облысы')
def f(r):
    a, c = r.randint(1, 12), r.randint(1, 9)
    return rf'$y=\dfrac{{{c}}}{{x^2+{a}}}$ функциясының анықталу облысын табыңыз.', ALL, [rf'x\ne -{a}', r'(0;\,+\infty)', rf'(-{a};\,+\infty)'], rf'$x^2+{a}\geq {a}>0$: бөлім ешқашан нөл болмайды.', r'\dfrac1u:\ u\neq0'
@T(14, 'B', 'Аралас прогрессия')
def f(r):
    q, m = r.choice([2, 3]), r.randint(1, 5); a, b, c = m, m*q, m*q*q; x = r.randint(1, 6); p, s, t = a-x, b-x, c-x; need(p and s and t)
    # (x+s)^2=(x+p)(x+t) has the only root
    need(2*s != p+t)
    return rf'$x{S(p)};\ x{S(s)};\ x{S(t)}$ сандары геометриялық прогрессия құрайды. $x$-ті табыңыз.', x, [-x, x+1, x+2, m if m != x else 2*x+3], rf'$(x{S(s)})^2=(x{S(p)})(x{S(t)})$ ⇒ $x={x}$; сандар: ${a};\ {b};\ {c}$.', r'b^2=ac'
@T(14, 'B', 'Геометриялық прогрессия')
def f(r):
    s, p = r.choice([100000, 200000, 500000, 400000]), r.choice([10, 20, 5]); v = Fr(s)*Fr(100+p, 100)**2; F = lambda z: f'{int(z):,}'.replace(',', r'\,')+r'\text{ тг}'
    return rf'Банкке ${F(s)[:-10]}$ теңге жылдық ${p}\%$ күрделі пайызбен салынды. $2$ жылдан кейінгі соманы табыңыз.', F(v), [F(s*(1+2*Fr(p, 100))), F(s*(1+Fr(p, 100))), F(v*Fr(100+p, 100))], rf'$S=s\left(1+\dfrac{{{p}}}{{100}}\right)^2$: пайыз екінші жылы өскен сомаға есептеледі.', r'S=s\left(1+\dfrac{p}{100}\right)^n'
@T(14, 'B', 'Геометриялық прогрессия')
def f(r):
    q, k = r.choice([2, 3, 4, 5]), r.choice([3, 4]); need(q**k < 700); v = q**k-q**(k-1)
    return rf'Геометриялық прогрессияның алғашқы $n$ мүшесінің қосындысы $S_n={q}^n-1$. $b_{k}$-ті табыңыз.', v, [q**k-1, q**k, q**(k-1), v-1], rf'$b_{k}=S_{k}-S_{k-1}={q**k-1}-{q**(k-1)-1}={v}$.', r'b_n=S_n-S_{n-1}'
@T(14, 'C', 'Геометриялық прогрессия')
def f(r):
    a, b = r.choice([(4, 3), (5, 4), (3, 2), (5, 3), (7, 5), (5, 2), (7, 4)]); v = Fr(a, b); x = 1-1/v
    return rf'$|x|<1$ және $1+x+x^2+x^3+\ldots={N(v)}$ болса, $x$-ті табыңыз.', x, [1/v, v-1, -x, x/2], rf'$\dfrac{{1}}{{1-x}}={N(v)}$ ⇒ $1-x={N(1/v)}$ ⇒ $x={N(x)}$.', r'S=\dfrac{b_1}{1-q}'
@T(14, 'C', 'Геометриялық прогрессия')
def f(r):
    q = r.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(1, 4), Fr(3, 4)]); b = r.randint(2, 9); s, t = b/(1-q), b*b/(1-q*q)
    return rf'Шексіз кемімелі геометриялық прогрессияда $b_1={b}$, $S={N(s)}$. Мүшелерінің квадраттарының қосындысын табыңыз.', t, [s*s, b*b/(1-q), b/(1-q*q), t+b], rf'$q=1-\dfrac{{b_1}}{{S}}={N(q)}$; квадраттар: $\dfrac{{{b*b}}}{{1-{N(q*q)}}}={N(t)}$.', r'\sum b_n^2=\dfrac{b_1^2}{1-q^2}'
@T(14, 'C', 'Анықталу облысы')
def f(r):
    a = R(r, -7, 1); b = a+r.randint(4, 9); c = r.randint(a+1, b-1); n = b-a-1; need(b and c)
    return rf'$y=\dfrac{{\sqrt{{{b}-x}}}}{{(x{S(-c)})\sqrt{{x{S(-a)}}}}}$ функциясының анықталу облысында неше бүтін сан бар?', n, [n+1, n-1, n+2, n+3], rf'$x\leq {b}$, $x>{a}$, $x\ne {c}$: ${b}-({a})-1={n}$ бүтін сан.', r'\sqrt u:\ u\geq0;\ \dfrac1v:\ v\neq0'
# ---------- 19-апта
@T(19, 'A', 'Алғашқы функция')
def f(r):
    a, b, c = r.randint(1, 5), R(r, -6, 6), R(r, -8, 8); q = lambda x, y, z=0: X(x, 'x^2')+(S(y)[0]+X(abs(y)) if y else '')+S(z)
    return rf'$F(x)={X(a,"x^3")}{S(b)[0]}{X(abs(b),"x^2")}{S(c)}$ функциясы қай функцияның алғашқы функциясы болады?', q(3*a, 2*b), [q(3*a, b), q(3*a, 2*b, c), q(a, 2*b)], rf'$f(x)=F\'(x)={q(3*a,2*b)}$.', r"F'(x)=f(x)"
@T(19, 'A', 'Анықталмаған интеграл')
def f(r):
    k, n, b = r.randint(2, 6), r.randint(2, 5), R(r, -9, 9); u = rf'({k}x{S(b)})'
    return rf'Интегралды табыңыз: $\displaystyle\int {u}^{n}\,dx$', rf'\dfrac{{{u}^{n+1}}}{{{k*(n+1)}}}+C', [rf'\dfrac{{{u}^{n+1}}}{{{n+1}}}+C', rf'{k*n}{u}^{n-1}+C', rf'\dfrac{{{k}{u}^{n+1}}}{{{n+1}}}+C'], rf'$x$-тің коэффициентіне (${k}$) және жаңа дәрежеге (${n+1}$) бөлеміз.', r'\int(kx+b)^ndx=\dfrac{(kx+b)^{n+1}}{k(n+1)}+C'
@T(19, 'A', 'Анықталмаған интеграл')
def f(r):
    k = r.randint(2, 9)
    return rf'Интегралды табыңыз: $\displaystyle\int \cos {k}x\,dx$', rf'\dfrac{{1}}{{{k}}}\sin {k}x+C', [rf'{k}\sin {k}x+C', rf'-\dfrac{{1}}{{{k}}}\sin {k}x+C', rf'\sin {k}x+C'], rf'Тексеру: $\left(\dfrac{{1}}{{{k}}}\sin {k}x\right)\'=\cos {k}x$.', r'\int\cos kx\,dx=\dfrac1k\sin kx+C'
@T(19, 'A', 'Алғашқы функция')
def f(r):
    a, b, c = r.randint(1, 6), R(r, -7, 7), r.randint(1, 9); m = r.choice([1, 2, 3]); v = a*m*m+b*m; need(v)
    return rf'$f(x)={X(2*a)}{S(b)}$ функциясының алғашқы функциясы $F(x)$ үшін $F({m})-F(0)$ айырмасын табыңыз.', v, [2*a*m+b if 2*a*m+b != v else v+1, 2*a*m, v+c, v-b if v-b != v else v+2], rf'$F(x)={X(a,"x^2")}{S(b)[0]}{X(abs(b))}+C$; $F({m})-F(0)={v}$.', r'F(b)-F(a)=\int_a^bf(x)dx'
@T(19, 'A', 'Алғашқы функция')
def f(r):
    a, b, s, t = r.randint(1, 5), r.randint(1, 9), r.randint(1, 9), r.choice([2, 3]); v = a*t*t+b*t+s
    return rf'Нүкте $v(t)={2*a}t+{b}$ м/с жылдамдықпен қозғалады, $x(0)={s}$ м. $x({t})$ координатасын табыңыз.', rf'{v}\text{{ м}}', [rf'{v-s}\text{{ м}}', rf'{2*a*t+b}\text{{ м}}', rf'{v+s}\text{{ м}}'], rf'$x(t)={X(a,"t^2")}+{X(b,"t")}+{s}$; $x({t})={v}$.', r"x(t)=\int v(t)dt,\ x(0)=x_0"

def make(fn, r):
    for _ in range(400):
        try: q, a, w, e, f = fn(r)
        except (Skip, ZeroDivisionError): continue
        A = N(a); W = []
        for z in w:
            z = N(z)
            if z != A and z not in W: W.append(z)
        if len(W) < 3: continue
        W = W[:3]; o = [A] + W; r.shuffle(o); q = re.sub(r'\+-', '-', q).replace("\\'", "'")
        e = re.sub(r'(-|=|\\cdot)\((\d+)\)(?!\^)', lambda m: m[1] + (' ' if m[1][-1] == 't' else '') + m[2], re.sub(r'\+-', '-', e)).replace("\\'", "'")
        return dict(q=q, o=o, a=o.index(A), e=e, f=f)
    raise RuntimeError(fn.__code__.co_firstlineno)
def main():
    r = random.Random(20261229 + len(G)); PER = 2
    B = {}
    for w in sorted({g[0] for g in G}):
        p = f'{D}/m{w:02}.js'; t = open(p, encoding='utf8').read(); m = re.search(r'QBANK\["\w+"\]=', t); o, e = json.JSONDecoder().raw_decode(t, m.end()); B[w] = (p, t[:m.end()], o, t[e:])
    tot = 0; show = []
    for w, (p, a, o, b) in B.items():
        it = o['items']; ts = list(dict.fromkeys(x['t'] for x in it)); seen = {x['q'] for x in it}; new = set()
        for ww, l, t, fn in G:
            if ww != w: continue
            tt = max(ts, key=lambda z: len(os.path.commonprefix([z.lower(), t.lower()]))); assert os.path.commonprefix([tt.lower(), t.lower()])[:5], (w, t, ts)
            got = 0; tries = 0
            while got < PER and tries < 60:
                tries += 1; x = make(fn, r)
                if x['q'] in seen: continue
                c = collections.Counter(y['g'] for y in it if y['l'] == l and y['id'] not in new)
                old = [y for y in it if y['l'] == l and y['id'] not in new and y['g'] == c.most_common(1)[0][0]]; y = old[-1]
                if len(old) <= 3: break
                i = it.index(y); it[i] = dict(id=y['id'], l=l, t=tt, **{k: x[k] for k in ('q', 'o', 'a', 'e', 'f')}, g=y['g']); it[i]['g'] = 'new'; new.add(y['id']); seen.add(x['q']); got += 1; tot += 1
            if got: show.append((w, l, x))
        if '-w' in sys.argv: open(p, 'w', encoding='utf8').write(a + json.dumps(o, ensure_ascii=False, separators=(',', ':')) + b)
        print('апта', w, 'ауысты', len(new))
    print(tot, 'сұрақ,', len(G), 'жаңа үлгі')
    if '-v' in sys.argv:
        for w, l, x in show: print(w, l, x['q'], '=>', x['o'][x['a']], '|', [z for i, z in enumerate(x['o']) if i != x['a']], '|', x['e'])
if __name__ == '__main__': main()
