"""Python код-сұрақтарының генераторы (информатика, 3–8 апталар).

Әр «отбасы» (family) кездейсоқ параметрлермен құрылымы әртүрлі программа жасайды.
Дұрыс жауап — программаны нақты орындау нәтижесі; жалған жауаптар — оқушының
типтік қателерін бейнелейтін «мутант» программалардың нәтижесі (олар да орындалады).
Әр жалған нұсқаға қысқа түсіндірме (n), дұрыс жауапқа шешу логикасы (e) жазылады.
"""
import io, contextlib, signal, random

R = random.Random(0)

def run(code):
    buf = io.StringIO()
    def h(*a): raise TimeoutError
    signal.signal(signal.SIGALRM, h); signal.alarm(1)
    try:
        with contextlib.redirect_stdout(buf):
            exec(code, {'__name__': '__main__'})
    finally:
        signal.alarm(0)
    return ' '.join(buf.getvalue().split())

WORDS = ['информатика', 'бағдарлама', 'компьютер', 'алгоритм', 'мектеп', 'кітапхана', 'ақпарат', 'деректер',
         'python', 'программа', 'теңдеу', 'астана', 'қазақстан', 'абырой', 'балабақша', 'ананас', 'шахмат',
         'парақ', 'таразы', 'мамандық', 'кибершабуыл', 'жұлдыз', 'аспан', 'базар', 'sabaq', 'banana', 'level']
VOW = 'аәеиоөұүыіуэюяaeiou'

def ri(a, b): return R.randint(a, b)
def ch(xs): return R.choice(xs)
def lst(n, lo=1, hi=30): return [ri(lo, hi) for _ in range(n)]

def build(fam):
    """fam() -> (code, mutants[(code, note)], expl(out)) ; returns item parts or None"""
    try:
        code, muts, expl = fam()
        out = run(code)
    except Exception:
        return None
    if not out or len(out) > 40 or 'ERR' in out:
        return None
    opts, notes = [out], ['']
    for mc, note in muts:
        try:
            mo = run(mc)
        except Exception:
            continue
        if mo and mo not in opts and len(mo) <= 40:
            opts.append(mo); notes.append(note)
        if len(opts) == 4: break
    # numeric fallback
    if len(opts) < 4:
        try:
            v = int(out)
            for d, note in [(1, 'бір қадамға қате санау (±1)'), (-1, 'бір қадамға қате санау (±1)'), (2, 'есептеу қатесі'), (-2, 'есептеу қатесі'), (10, 'есептеу қатесі')]:
                s = str(v + d)
                if s not in opts: opts.append(s); notes.append(note)
                if len(opts) == 4: break
        except ValueError:
            pass
    if len(opts) < 4: return None
    return dict(code=code, o=opts, n=notes, e=expl(out))

# ======================= W3: Python-ға кіріспе, амалдар =======================
def f_arith():
    a, b, c = ri(7, 40), ri(2, 9), ri(2, 6)
    form = ch(['a // b + a % b', 'a % b * c', '(a + b) // c', 'a - b * c % b', 'a ** 2 // b', '-a // b', 'a // b * b + a % b', 'abs(b - a) % c', 'a % c ** 2', 'divmod(a, b)[0] + c'])
    code = f'a = {a}\nb = {b}\nc = {c}\nprint({form})'
    muts = [(code.replace('//', '/'), '// орнына жай бөлу / деп есептелді (бөлшек нәтиже)'),
            (code.replace('%', '//') if '%' in form else code.replace('//', '%'), '% (қалдық) пен // (бүтін бөлу) шатастырылды'),
            (f'a = {a}\nb = {b}\nc = {c}\nprint(({form.split(" ")[0]}) {" ".join(form.split(" ")[1:])})' if ' ' in form else code + '+1', 'амалдардың орындалу реті ескерілмеді'),
            (code.replace('**', '*'), '** (дәреже) көбейту деп қабылданды')]
    return code, muts, lambda o: f'Амалдар реті: жақша → ** → *, /, //, % (солдан оңға) → +, −. a={a}, b={b}, c={c} қойып есептесек: {o}.'

def f_types():
    k = ri(0, 6)
    a, b = ri(2, 20), ri(2, 9)
    variants = [
        (f'x = "{a}"\ny = "{b}"\nprint(x + y)', [(f'print({a} + {b})', 'жолдар қосылғанда сандар қосылмайды, жалғанады'), (f'print("{a}" * 2)', 'қате амал')], f'"{a}" + "{b}" — жолдардың конкатенациясы (жалғау).'),
        (f'x = "{a}"\nprint(x * {b % 4 + 2})', [(f'print({a} * {b % 4 + 2})', 'жол санға көбейтілгенде қайталанады, сан көбейтілмейді')], 'Жолды бүтін санға көбейту — жолды сонша рет қайталау.'),
        (f'x = int("{a}") + {b}\nprint(x)', [(f'print("{a}{b}")', 'int() жолды санға айналдырады, жалғау болмайды')], 'int() жолды бүтін санға түрлендіреді, содан кейін қосу.'),
        (f'x = {a} / {b}\nprint(int(x))', [(f'print(round({a} / {b}))', 'int() дөңгелектемейді, бөлшек бөлігін тастайды'), (f'print({a} / {b})', 'int() қолданылмады')], 'int() нақты санның бөлшек бөлігін жай ғана тастайды (дөңгелектемейді).'),
        (f'x = str({a}) * 2\nprint(len(x))', [(f'print({a} * 2)', 'str() нәтижесі — жол, оның ұзындығы сұралған')], f'str({a}) = "{a}", екі рет қайталанса ұзындығы {2 * len(str(a))}.'),
        (f'print(type({a} / {b}).__name__)', [(f'print(type({a} // {b}).__name__)', '/ нәтижесі әрқашан float'), ('print("str")', 'жол емес, сан')], '/ амалының нәтижесі әрқашан float.'),
        (f'print(round({a}.{b}5, 1))', [(f'print(round({a}.{b}5))', 'round(x, 1) — бір таңбаға дейін'), (f'print(int({a}.{b}5))', 'int() бөлшекті тастайды')], 'round(x, 1) — үтірден кейін бір таңбаға дейін дөңгелектейді.'),
    ][k]
    code, muts, e = variants
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_swap():
    a, b = ri(1, 20), ri(21, 40)
    form = ch(['a, b = b, a\nprint(a, b)', 'a = a + b\nb = a - b\na = a - b\nprint(a, b)', 'a, b = b, a + b\nprint(a, b)', 'a = b\nb = a\nprint(a, b)', 'a += b\nb = a - b\nprint(a, b)'])
    code = f'a = {a}\nb = {b}\n' + form
    muts = [(f'a = {a}\nb = {b}\nprint(a, b)', 'мәндер өзгермейді деп есептелді'), (f'print({b}, {a})', 'алмасу дұрыс жүрді деп болжанды'), (f'print({a}, {a})', 'меншіктеу ретін шатастыру'), (f'print({b}, {b})', 'меншіктеу ретін шатастыру')]
    return code, muts, lambda o: f'Әр жолды ретімен орындаймыз (оң жағы алдымен есептеледі). Соңғы мәндер: {o}.'

# ======================= W4: String, List =======================
def f_str():
    w = ch(WORDS)
    k = ri(0, 11)
    a, b = ri(0, 3), ri(4, len(w) - 1)
    ops = [
        (f'print(s[{a}:{b}])', [(f'print(s[{a}:{b + 1}])', 'кесіндіде соңғы индекс кірмейді'), (f'print(s[{a + 1}:{b + 1}])', 'индекс 0-ден басталады')], f's[{a}:{b}] — {a}-индекстен {b - 1}-индекске дейін ({b} кірмейді).'),
        ('print(s[::-1])', [('print(s[::2])', 'қадам −1 — кері ретпен'), ('print(s[-1])', 'тек соңғы символ емес, бүкіл жол керісінше')], 's[::-1] — жолды керісінше оқу.'),
        (f'print(s[::{ri(2, 3)}])', [('print(s[1::2])', 'бастау индексі 0'), ('print(s[::-2])', 'қадам оң')], 's[::k] — 0-индекстен бастап әр k-шы символ.'),
        (f'print(s.count("{ch(sorted(set(w)))}"))', [], 'count() — символдың жолда неше рет кездесетінін санайды.'),
        (f'print(s.find("{w[b - 1]}"))', [(f'print(s.find("{w[b - 1]}") + 1)', 'индекс 0-ден басталады'), (f'print(s.rfind("{w[b - 1]}"))', 'find() бірінші кездесуін іздейді')], 'find() — символдың БІРІНШІ кездесу индексі (0-ден), табылмаса −1.'),
        (f'print(s.upper()[{a}:{a + 3}])', [(f'print(s[{a}:{a + 3}])', 'upper() барлық әріптерді бас әріпке айналдырады'), (f'print(s.upper()[{a}:{a + 4}])', 'соңғы индекс кірмейді')], 'Алдымен upper(), сосын кесінді алынады.'),
        (f'print(len(s) - s.count("{w[0]}"))', [(f'print(len(s))', 'санау алынып тасталмады'), (f'print(s.count("{w[0]}"))', 'айырма емес')], 'len(s) — символдар саны, одан берілген символдың санын азайтамыз.'),
        (f'print(s.replace("{w[1]}", "*")[:{b}])', [(f'print(s[:{b}])', 'replace() барлық кездесуді ауыстырады'), (f'print(s.replace("{w[1]}", "*", 1)[:{b}])', 'replace() әдепкіде бәрін ауыстырады, біреуін емес')], 'replace() жолдағы БАРЛЫҚ кездесуді ауыстырады, сосын кесінді.'),
        (f'print(s[-{a + 1}] + s[{a}])', [(f'print(s[-{a}] + s[{a}])', 'теріс индекс −1-ден басталады'), (f'print(s[{a}] + s[-{a + 1}])', 'жалғау реті')], 'Теріс индекс жолдың соңынан саналады: s[−1] — соңғы символ.'),
        (f'print("-".join(s[:{min(b, 4)}]))', [(f'print(s[:{min(b, 4)}])', 'join() символдар арасына бөлгіш қояды'), (f'print("-".join(s[:{min(b, 4) + 1}]))', 'соңғы индекс кірмейді')], 'join() жолдың әр символын «-» арқылы біріктіреді.'),
        ('print(s.capitalize()[:4] + s[-2:])', [('print(s[:4] + s[-2:])', 'capitalize() бірінші әріпті үлкейтеді'), ('print(s.capitalize()[:4] + s[-3:])', 's[−2:] — соңғы 2 символ')], 'capitalize() + кесінділерді жалғау.'),
        (f'print(s.index("{w[a]}") + len(s))', [(f'print(len(s))', 'index() мәні қосылады'), (f'print(s.rindex("{w[a]}") + len(s))', 'index() бірінші кездесуді береді')], 'index() — бірінші кездесу индексі, оған жолдың ұзындығы қосылады.'),
    ][k]
    expr, muts, e = ops
    code = f's = "{w}"\n' + expr
    muts = [(f's = "{w}"\n' + m, n) for m, n in muts]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_list():
    a = lst(ri(4, 6), 1, 20)
    k = ri(0, 11)
    i, x = ri(0, len(a) - 2), ri(21, 40)
    ops = [
        (f'a.append({x})\na.pop({i})\nprint(a)', [(f'a.append({x})\nprint(a)', 'pop(i) элементті өшіреді'), (f'a.append({x})\na.pop({i + 1})\nprint(a)', 'индекс 0-ден басталады')], f'append() соңына қосады, pop({i}) {i}-индекстегі элементті өшіреді.'),
        (f'a.insert({i}, {x})\nprint(a[{i}] + a[-1])', [(f'a.insert({i}, {x})\nprint(a[{i + 1}] + a[-1])', 'insert() элементті дәл сол индекске қояды'), (f'print(a[{i}] + a[-1])', 'insert() орындалмады деп саналды')], f'insert({i}, {x}) элементті {i}-орынға қояды, қалғаны оңға жылжиды.'),
        ('a.sort()\nprint(a[1] + a[-2])', [('print(a[1] + a[-2])', 'sort() тізімді өсу ретімен сұрыптайды'), ('a.sort(reverse=True)\nprint(a[1] + a[-2])', 'әдепкіде өсу реті')], 'sort() — өсу ретімен; a[1] — екінші ең кіші, a[−2] — екінші ең үлкен.'),
        (f'a.remove(a[{i}])\nprint(len(a), sum(a))', [(f'print(len(a), sum(a))', 'remove() бір элементті өшіреді'), (f'a.pop()\nprint(len(a), sum(a))', 'remove() берілген мәнді өшіреді, соңғысын емес')], 'remove(x) — x мәнінің бірінші кездесуін өшіреді.'),
        (f'print(a[{i}:{i + 3}])', [(f'print(a[{i}:{i + 4}])', 'кесіндіде соңғы индекс кірмейді'), (f'print(a[{i + 1}:{i + 4}])', 'индекс 0-ден басталады')], f'a[{i}:{i + 3}] — 3 элемент.'),
        ('print(max(a) - min(a))', [('print(max(a))', 'айырма сұралған'), ('print(a[-1] - a[0])', 'max/min — ең үлкен/кіші мән, шеткі элементтер емес')], 'max() және min() — тізімдегі ең үлкен және ең кіші мәндер.'),
        (f'b = a\nb.append({x})\nprint(len(a))', [(f'print(len(a))', 'b = a — сол бір тізімге сілтеме, a да өзгереді'), (f'print(len(a) + 2)', 'есептеу қатесі')], 'b = a көшірме жасамайды: екеуі бір тізімді көрсетеді.'),
        ('b = a[:]\nb.append(0)\nprint(len(a))', [('b = a\nb.append(0)\nprint(len(a))', 'a[:] — көшірме, a өзгермейді')], 'a[:] — жаңа көшірме, сондықтан a өзгермейді.'),
        ('print(a.index(max(a)))', [('print(a.index(max(a)) + 1)', 'индекс 0-ден басталады'), ('print(max(a))', 'мәні емес, индексі сұралған')], 'index() — мәннің бірінші кездесу индексі (0-ден).'),
        ('print(sum(a[::2]))', [('print(sum(a[1::2]))', 'a[::2] — 0,2,4-индекстер'), ('print(sum(a))', 'тек жұп индекстегілер')], 'a[::2] — жұп индекстегі элементтер (0, 2, 4, …).'),
        (f'a.extend([{x}, {x + 1}])\nprint(len(a), a[-1])', [(f'a.append([{x}, {x + 1}])\nprint(len(a), a[-1])', 'extend() элементтерді жеке қосады, append() — тізімді бір элемент ретінде')], 'extend() әр элементті жеке қосады.'),
        ('print(a.count(a[0]) + len(a))', [('print(len(a))', 'count() қосылады'), ('print(a.count(a[0]))', 'қосынды сұралған')], 'count() — мәннің неше рет кездесетіні, оған тізім ұзындығы қосылады.'),
    ][k]
    expr, muts, e = ops
    code = f'a = {a}\n' + expr
    muts = [(f'a = {a}\n' + m, n) for m, n in muts]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

# ======================= W5: if, for =======================
CONDS = [('i % {k} == 0', 'i % {k} != 0', '{k}-ке бөлінетін'), ('i % 2 == 1', 'i % 2 == 0', 'тақ'), ('i > {t}', 'i >= {t}', '{t}-тен үлкен'),
         ('i % {k} == {r}', 'i % {k} == 0', '{k}-ке бөлгенде қалдығы {r}'), ('i * i < {lim}', 'i * i <= {lim}', 'квадраты {lim}-ден кіші'), ('i % 10 == {d}', 'i // 10 == {d}', 'соңғы цифры {d}')]
UPD = [('s += i', 's'), ('s += i * i', 's'), ('c += 1', 'c'), ('s += i % 10', 's'), ('p *= i', 'p'), ('s -= i', 's'), ('m = max(m, i)', 'm')]
INIT = {'s': 's = 0', 'c': 'c = 0', 'p': 'p = 1', 'm': 'm = 0'}

def f_for():
    a, b = ri(0, 6), ri(8, 18); st = ch([1, 1, 1, 2, 3])
    cond_t, cond_wrong, desc = ch(CONDS)
    k, r, t, lim, d = ri(2, 5), 1, ri(4, 10), ri(20, 90), ri(0, 9)
    fmt = dict(k=k, r=min(r, k - 1), t=t, lim=lim, d=d)
    cond = cond_t.format(**fmt); cw = cond_wrong.format(**fmt)
    upd, var = ch(UPD)
    if var == 'p': a = max(a, 1); b = min(b, 10)
    hdr = f'range({a}, {b}, {st})' if st > 1 else (f'range({a}, {b})' if a else f'range({b})')
    use_if = R.random() < .8
    body = f'    if {cond}:\n        {upd}\n' if use_if else f'    {upd}\n'
    code = f'{INIT[var]}\nfor i in {hdr}:\n{body}print({var})'
    hdr2 = f'range({a}, {b + 1}, {st})' if st > 1 else (f'range({a}, {b + 1})' if a else f'range({b + 1})')
    muts = [(code.replace(hdr, hdr2), f'range соңғы мәні ({b}) кірмейді — оны қосып санау қатесі'),
            (code.replace(cond, cw) if use_if else code.replace(hdr, f'range({a + 1}, {b + 1})'), 'шарт дәл оқылмады (≤ / <, = / ≠ шатастыру)' if use_if else 'range бастауы шатастырылды'),
            (code.replace(INIT[var], INIT[var].replace('0', '1') if var != 'p' else 'p = 0'), 'бастапқы мәні қате алынды'),
            (code.replace(hdr, f'range({a + 1}, {b}, {st})' if st > 1 else f'range({a + 1}, {b})'), f'range {a}-ден басталады ({a} кіреді)')]
    vals = [i for i in range(a, b, st) if (eval(cond) if use_if else True)]
    return code, muts, lambda o: f'i мәндері: range → {a}…{b - 1}' + (f' (қадам {st})' if st > 1 else '') + (f'; шартқа ({desc.format(**fmt)}) сәйкес келетіндері: {", ".join(map(str, vals[:12]))}{"…" if len(vals) > 12 else ""}' if use_if else '') + f'. Нәтиже {var} = {o}.'

def f_for_str():
    w = ch(WORDS)
    kind = ri(0, 5)
    if kind == 0:
        code = f'c = 0\nfor ch in "{w}":\n    if ch in "{VOW}":\n        c += 1\nprint(c)'
        muts = [(code.replace('if ch in', 'if ch not in'), 'дауысты емес, дауыссыздар саналды'), (code.replace('c = 0', 'c = 1'), 'бастапқы мән 0')]
        e = f'«{w}» сөзіндегі дауысты дыбыстарды санаймыз.'
    elif kind == 1:
        code = f'r = ""\nfor ch in "{w}":\n    r = ch + r\nprint(r)'
        muts = [(code.replace('r = ch + r', 'r = r + ch'), 'ch + r — символ алдыңғы жақтан қосылады (кері ретпен)'), (f'print("{w[1:]}")', 'қате')]
        e = 'Әр символ жолдың АЛДЫНА қосылады, сондықтан сөз керісінше шығады.'
    elif kind == 2:
        code = f'r = ""\nfor i in range(len("{w}")):\n    if i % 2 == 0:\n        r += "{w}"[i]\nprint(r)'
        muts = [(code.replace('i % 2 == 0', 'i % 2 == 1'), 'жұп индекстер алынады (0, 2, 4…)'), (code.replace('r += "', 'r = "'), '+= жинақтайды')]
        e = 'Жұп индекстегі (0, 2, 4, …) символдарды жинаймыз.'
    elif kind == 3:
        x = ch(sorted(set(w)))
        code = f'c = 0\nfor ch in "{w}":\n    if ch != "{x}":\n        c += 1\nprint(c)'
        muts = [(code.replace('!=', '=='), '≠ мен = шатастырылды'), (f'print(len("{w}"))', 'шарт ескерілмеді')]
        e = f'«{x}»-ден басқа символдар саналады: len − count.'
    elif kind == 4:
        code = f'r = ""\nfor ch in "{w}":\n    if ch not in r:\n        r += ch\nprint(len(r))'
        muts = [(f'print(len("{w}"))', 'қайталанатын символдар бір рет қана қосылады'), (code.replace('not in', 'in'), 'шарт керісінше оқылды')]
        e = 'Тек әлі кездеспеген символдар қосылады — әртүрлі символдар саны.'
    else:
        code = f'c = 0\nfor i in range(1, len("{w}")):\n    if "{w}"[i] == "{w}"[i - 1]:\n        c += 1\nprint(c)'
        muts = [(code.replace('==', '!='), 'көрші символдардың тең болуы тексеріледі')]
        e = 'Көрші символдар тең болған жағдайларды санаймыз.'
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_nested():
    n, m = ri(2, 5), ri(2, 5)
    cond = ch(['', 'j < i', 'i != j', '(i + j) % 2 == 0', 'j <= i', 'i * j % 2 == 1'])
    upd = ch(['c += 1', 'c += i * j', 'c += j'])
    body = f'        if {cond}:\n            {upd}\n' if cond else f'        {upd}\n'
    code = f'c = 0\nfor i in range({n}):\n    for j in range({m}):\n{body}print(c)'
    muts = [(code.replace(f'range({n})', f'range({n + 1})').replace(f'range({m})', f'range({m + 1})'), 'range(n) — 0…n−1 (n кірмейді)'),
            (code.replace(cond, 'True') if cond else code.replace('c += 1', 'c += 2'), 'шарт ескерілмеді' if cond else 'есептеу қатесі'),
            (code.replace(f'range({n}):\n    for j in range({m})', f'range(1, {n}):\n    for j in range(1, {m})'), 'i, j мәндері 0-ден басталады')]
    return code, muts, lambda o: f'Сыртқы цикл {n} рет, ішкі цикл әр қадамда {m} рет: барлығы {n * m} жұп (i, j)' + (f', олардың ішінен «{cond}» шартына сәйкестері ғана есептеледі' if cond else '') + f'. Нәтиже: {o}.'

def f_if():
    x, y = ri(-15, 30), ri(-10, 20)
    k = ri(0, 5)
    if k == 0:
        t1, t2 = sorted(R.sample(range(-5, 25), 2))
        code = f'x = {x}\nif x < {t1}:\n    print("A")\nelif x < {t2}:\n    print("B")\nelse:\n    print("C")'
        muts = [(code.replace('<', '<='), 'шекаралық мән: < пен ≤ шатастырылды'), (code.replace('elif', 'if'), 'elif — алдыңғы шарт жалған болғанда ғана тексеріледі')]
        e = f'x = {x}: шарттар жоғарыдан төмен тексеріледі, бірінші ақиқат тармақ орындалады.'
    elif k == 1:
        code = f'x = {x}\ny = {y}\nif x > y and x % 2 == 0:\n    print(x - y)\nelif x > y or y % 3 == 0:\n    print(x + y)\nelse:\n    print(x * y)'
        muts = [(code.replace(' and ', ' or ', 1), 'and — екі шарт та ақиқат болуы керек'), (code.replace(' or ', ' and '), 'or — бір шарт жеткілікті')]
        e = f'x = {x}, y = {y}: and/or шарттарын ретімен тексереміз.'
    elif k == 2:
        code = f'x = {x}\nif x % 3 == 0:\n    x += 5\nif x % 2 == 0:\n    x //= 2\nprint(x)'
        muts = [(code.replace('if x % 2', 'elif x % 2'), 'екінші if тәуелсіз — ол да тексеріледі'), (f'print({x})', 'x өзгереді')]
        e = 'Екі бөлек if — екеуі де тексеріледі, бірінші if x-ті өзгертсе, екіншісі жаңа мәнмен тексеріледі.'
    elif k == 3:
        code = f'x = {x}\nprint("оң" if x > 0 else "нөл" if x == 0 else "теріс")'
        muts = [(f'print("оң")', 'шартты өрнек'), (f'print("нөл")', 'шартты өрнек'), (f'print("теріс")', 'шартты өрнек')]
        e = f'Шартты өрнек: x = {x}.'
    elif k == 4:
        a, b, c = ri(1, 20), ri(1, 20), ri(1, 20)
        code = f'a, b, c = {a}, {b}, {c}\nm = a\nif b > m:\n    m = b\nif c > m:\n    m = c\nprint(m)'
        muts = [(code.replace('>', '<'), 'ең кіші емес, ең үлкен ізделеді'), (code.replace('if c > m:\n    m = c\n', ''), 'үшінші шарт ескерілмеді')]
        e = 'Ең үлкен мәнді табу: m әр санмен салыстырылып жаңартылады.'
    else:
        yr = ch([1900, 2000, 2024, 2023, 2100, 1996, 2400, 2025])
        code = f'y = {yr}\nif y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):\n    print("кібісе")\nelse:\n    print("жай")'
        muts = [(f'print("{"жай" if run(code) == "кібісе" else "кібісе"}")', '4-ке бөлінсе де, 100-ге бөлініп 400-ге бөлінбесе — жай жыл'), ('print("қате")', 'синтаксис дұрыс'), ('print("кібісе жай")', 'тек бір тармақ орындалады')]
        e = f'Кібісе жыл: 400-ге бөлінеді, НЕМЕСЕ 4-ке бөлініп 100-ге бөлінбейді. y = {yr}.'
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_divisors():
    n = ri(12, 60)
    k = ri(0, 3)
    if k == 0: code = f'n = {n}\nc = 0\nfor d in range(1, n + 1):\n    if n % d == 0:\n        c += 1\nprint(c)'; e = f'{n} санының бөлгіштерін санаймыз (1 және {n} қоса).'
    elif k == 1: code = f'n = {n}\ns = 0\nfor d in range(1, n):\n    if n % d == 0:\n        s += d\nprint(s)'; e = f'{n}-нің өзінен басқа бөлгіштерінің қосындысы.'
    elif k == 2: code = f'n = {n}\nfor d in range(2, n):\n    if n % d == 0:\n        print(d)\n        break'; e = f'{n}-нің 1-ден үлкен ең кіші бөлгіші (break циклді тоқтатады).'
    else: code = f'n = {n}\nd = n - 1\nwhile n % d != 0:\n    d -= 1\nprint(d)'; e = f'{n}-нің өзінен кіші ең үлкен бөлгіші.'
    muts = [(code.replace('n + 1', 'n').replace('range(1, n)', 'range(1, n + 1)'), 'range шекарасы (n кіре ме?) шатастырылды'), (code.replace('% d == 0', '% d != 0'), 'бөлінетін емес — бөлінбейтіндер саналды'), (code.replace('break', 'pass'), 'break — цикл тоқтайды')]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_breakcont():
    a, b = ri(1, 4), ri(9, 16); k = ri(2, 5); t = ri(a + 2, b - 1)
    kind = ch(['break', 'continue'])
    code = f's = 0\nfor i in range({a}, {b}):\n    if i % {k} == 0:\n        {kind}\n    s += i\nprint(s)' if R.random() < .5 else f's = 0\nfor i in range({a}, {b}):\n    if i == {t}:\n        {kind}\n    s += i\nprint(s)'
    other = 'continue' if kind == 'break' else 'break'
    muts = [(code.replace(kind, other), f'{kind} пен {other} шатастырылды: break — циклден шығу, continue — келесі қадамға өту'), (code.replace(f'        {kind}\n', '        pass\n'), f'{kind} ескерілмеді')]
    return code, muts, lambda o: f'{"break циклді толық тоқтатады" if kind == "break" else "continue тек ағымдағы қадамды өткізіп жібереді"}. Нәтиже: {o}.'

def f_digits():
    n = ri(1000, 99999)
    k = ri(0, 4)
    if k == 0: code = f'n = {n}\ns = 0\nfor d in str(n):\n    if int(d) % 2 == 1:\n        s += int(d)\nprint(s)'; e = 'Тақ цифрлардың қосындысы.'
    elif k == 1: code = f'n = {n}\np = 1\nfor d in str(n):\n    if d != "0":\n        p *= int(d)\nprint(p)'; e = 'Нөлден өзге цифрлардың көбейтіндісі.'
    elif k == 2: code = f'n = {n}\nm = 0\nfor d in str(n):\n    m = max(m, int(d))\nprint(m)'; e = 'Ең үлкен цифр.'
    elif k == 3: code = f'n = {n}\nc = 0\nfor d in str(n):\n    if int(d) > 4:\n        c += 1\nprint(c)'; e = '4-тен үлкен цифрлар саны.'
    else: code = f'n = {n}\nprint(int(str(n)[::-1]) - n)'; e = 'Санды керісінше оқып, айырмасын табамыз.'
    muts = [(code.replace('% 2 == 1', '% 2 == 0').replace('> 4', '>= 4').replace('!= "0"', '== "0"').replace('max', 'min'), 'шарт керісінше / шекара қате алынды'), (code.replace('p = 1', 'p = 0'), 'көбейтінді үшін бастапқы мән 1')]
    return code, muts, lambda o: f'{n} санының цифрлары: {", ".join(str(n))}. ' + e + f' Нәтиже: {o}.'

# ======================= W6: while, трассировка =======================
def f_while():
    k = ri(0, 9)
    n = ri(20, 300)
    if k == 0: code = f'n = {n}\nc = 0\nwhile n > 0:\n    n //= 10\n    c += 1\nprint(c)'; e = 'Цифрлар санын табу: әр қадамда соңғы цифр алынып тасталады.'
    elif k == 1: code = f'n = {n}\ns = 0\nwhile n > 0:\n    s += n % 10\n    n //= 10\nprint(s)'; e = 'Цифрлар қосындысы: n % 10 — соңғы цифр.'
    elif k == 2: code = f'n = {n}\nr = 0\nwhile n > 0:\n    r = r * 10 + n % 10\n    n //= 10\nprint(r)'; e = 'Санды керісінше жазу.'
    elif k == 3:
        a, b = ri(12, 90), ri(8, 60)
        code = f'a, b = {a}, {b}\nwhile b != 0:\n    a, b = b, a % b\nprint(a)'; e = f'Евклид алгоритмі: ЕҮОБ({a}, {b}).'
    elif k == 4: code = f'x = 1\nc = 0\nwhile x < {n}:\n    x *= 2\n    c += 1\nprint(c)'; e = f'x екі еселеніп, {n}-ге жеткенше неше қадам: 2^c ≥ {n}.'
    elif k == 5:
        m = ri(6, 30); code = f'n = {m}\nc = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n //= 2\n    else:\n        n = 3 * n + 1\n    c += 1\nprint(c)'; e = f'Коллатц тізбегі: n = {m}-ден 1-ге дейінгі қадамдар саны.'
    elif k == 6: code = f'a, b = 0, 1\nwhile b < {n}:\n    a, b = b, a + b\nprint(b)'; e = f'Фибоначчи сандары: {n}-ден кіші емес бірінші мүше.'
    elif k == 7: code = f'n = {n}\nr = ""\nwhile n > 0:\n    r = str(n % 2) + r\n    n //= 2\nprint(r)'; e = 'Санды екілік жүйеге аудару (қалдықтар кері ретпен).'
    elif k == 8:
        s0 = ri(3, 9); code = f's = 0\ni = 1\nwhile s < {n}:\n    s += i * i\n    i += 1\nprint(i - 1)'; e = f'Квадраттарды қосып, қосынды {n}-ге жеткенде тоқтаймыз.'
    else: code = f'n = {n}\ni = 2\nwhile n % i != 0:\n    i += 1\nprint(i)'; e = f'{n}-нің ең кіші жай бөлгіші.'
    muts = [(code.replace('while n > 0', 'while n > 1').replace('while x < ', 'while x <= ').replace('while b < ', 'while b <= ').replace('while s < ', 'while s <= '), 'цикл шарты шекарада қате тексерілді (< / ≤)'),
            (code.replace('c = 0', 'c = 1').replace('i = 1\n', 'i = 0\n').replace('i = 2\n', 'i = 1\n'), 'бастапқы мән қате алынды'),
            (code.replace('n //= 10', 'n //= 100').replace('x *= 2', 'x += 2').replace('n //= 2\n    else', 'n -= 2\n    else').replace('print(i - 1)', 'print(i)'), 'қадамдағы амал / нәтиже айнымалысы шатастырылды')]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_trace():
    a, b = ri(1, 12), ri(1, 12); n = ri(3, 5)
    form = ch(['a, b = b, a + b', 'a = a + b\n    b = a - b', 'a += 2\n    b -= 1', 'a, b = a + b, a - b', 'a = a * 2 - b\n    b += 1', 'b = a + b\n    a = b - a'])
    code = f'a, b = {a}, {b}\nfor _ in range({n}):\n    {form}\nprint(a, b)'
    muts = [(code.replace(f'range({n})', f'range({n - 1})'), 'цикл бір қадам кем орындалды деп есептелді'), (code.replace(f'range({n})', f'range({n + 1})'), 'range(n) — дәл n рет'),
            (f'a, b = {a}, {b}\nfor _ in range({n}):\n    ' + form.replace('a, b = b, a + b', 'a = b\n    b = a + b').replace('a, b = a + b, a - b', 'a = a + b\n    b = a - b') + '\nprint(a, b)', 'қатар меншіктеу (a, b = …) бір мезгілде орындалады, бөлек емес')]
    def ex(o):
        x, y = a, b; rows = [f'бастапқы: a={x}, b={y}']
        g = {'a': a, 'b': b}
        for i in range(n):
            exec(form.replace('\n    ', '\n'), {}, g); rows.append(f'{i + 1}-қадам: a={g["a"]}, b={g["b"]}')
        return 'Трассировка кестесі: ' + '; '.join(rows) + f'. Нәтиже: {o}.'
    return code, muts, ex

# ======================= W7: екіөлшемді массив, тізім генераторы =======================
def f_2d():
    r, c = ri(2, 4), ri(3, 4)
    M = [lst(c, 0, 9) for _ in range(r)]
    k = ri(0, 7)
    exprs = [('print(sum(M[{i}]))', 'жолдың қосындысы', 'M[i] — i-жол'),
             ('print(sum(row[{j}] for row in M))', 'бағанның қосындысы', 'row[j] — әр жолдың j-элементі (баған)'),
             ('print(M[{i}][{j}] + M[-1][-1])', 'элементтерге қол жеткізу', 'M[i][j] — i-жол, j-баған'),
             ('print(max(max(row) for row in M))', 'ең үлкен элемент', 'әр жолдың максимумының максимумы'),
             ('print(len(M) * len(M[0]))', 'элементтер саны', 'жолдар × бағандар'),
             ('print([row[{j}] for row in M])', 'бағанды алу', 'әр жолдан j-элемент'),
             ('c = 0\nfor row in M:\n    for x in row:\n        if x > {t}:\n            c += 1\nprint(c)', 'шарт бойынша санау', 'барлық элементтерді аралап шығамыз'),
             ('print(sum(M[i][i] for i in range(min(len(M), len(M[0])))))', 'бас диагональ қосындысы', 'M[i][i] — бас диагональ')]
    expr, title, hint = exprs[k]
    i, j, t = ri(0, r - 1), ri(0, c - 1), ri(3, 6)
    expr = expr.format(i=i, j=j, t=t)
    code = f'M = {M}\n' + expr
    muts = [(code.replace(f'M[{i}]', f'M[{min(i + 1, r - 1) if i + 1 < r else i - 1}]').replace(f'row[{j}]', f'row[{j - 1 if j else j + 1}]').replace(f'[{i}][{j}]', f'[{j if j < r else 0}][{i}]'), 'жол мен баған индекстері шатастырылды'),
            (code.replace(f'> {t}', f'>= {t}').replace('max(max', 'min(min').replace('M[i][i]', 'M[i][-1 - i]'), 'шарт/диагональ шатастырылды'),
            (code.replace('len(M) * len(M[0])', 'len(M) + len(M[0])'), 'жолдар мен бағандар саны көбейтіледі')]
    return code, muts, lambda o: f'{title.capitalize()}: {hint}. M матрицасы {r}×{c}. Нәтиже: {o}.'

def f_comp():
    a, b = ri(0, 4), ri(8, 15)
    expr = ch(['x * x', 'x % 3', 'x * 2 + 1', 'x // 2', '-x', 'str(x)'])
    cond = ch(['', ' if x % 2 == 0', ' if x % 3 != 0', ' if x > 5', ' if x * x < 50'])
    agg = ch(['print(L)', 'print(len(L))', 'print(sum(L))' if expr != 'str(x)' else 'print("".join(L))', 'print(L[-1])', 'print(L[:3])'])
    code = f'L = [{expr} for x in range({a}, {b}){cond}]\n{agg}'
    muts = [(code.replace(f'range({a}, {b})', f'range({a}, {b + 1})'), f'range соңғы мәні {b} кірмейді'), (code.replace(cond, '') if cond else code.replace(f'range({a}, {b})', f'range({a + 1}, {b})'), 'if-сүзгі ескерілмеді' if cond else 'бастапқы мән кіреді'),
            (code.replace(f'[{expr} for', '[x for'), f'әр элемент {expr} өрнегі бойынша түрлендіріледі')]
    vals = [x for x in range(a, b) if (eval(cond[4:]) if cond else True)]
    return code, muts, lambda o: f'x мәндері: {", ".join(map(str, vals))}; әрқайсысына «{expr}» қолданылады. Нәтиже: {o}.'

# ======================= W8: функциялар =======================
def f_func():
    k = ri(0, 7)
    a, b = ri(2, 9), ri(2, 9)
    if k == 0: code = f'def f(x, y=2):\n    return x ** y\nprint(f({a}) + f({b}, 1))'; e = 'y=2 — әдепкі мән; f(b, 1) кезінде y=1.'
    elif k == 1: code = f'def f(n):\n    if n <= 1:\n        return 1\n    return n * f(n - 1)\nprint(f({ri(3, 6)}))'; e = 'Рекурсия: факториал.'
    elif k == 2: code = f'def f(n):\n    if n < 10:\n        return n\n    return f(n // 10) + n % 10\nprint(f({ri(100, 9999)}))'; e = 'Рекурсия: цифрлар қосындысы.'
    elif k == 3: code = f'def g(x):\n    x += {a}\n    return x\nx = {b}\ng(x)\nprint(x)'; e = 'Функция ішіндегі x — жергілікті айнымалы; сыртқы x өзгермейді (нәтиже қайтарылып сақталмады).'
    elif k == 4: code = f'def g(L):\n    L.append({a})\nL = [{b}]\ng(L)\ng(L)\nprint(len(L), sum(L))'; e = 'Тізім функцияға сілтеме арқылы беріледі, append() сыртқы тізімді өзгертеді.'
    elif k == 5: code = f'def f(n):\n    if n == 0:\n        return 0\n    return f(n - 1) + n\nprint(f({ri(4, 9)}))'; e = 'Рекурсия: 1+2+…+n.'
    elif k == 6: code = f'def f(a, b):\n    return a - b\nprint(f(b={a}, a={b}))'; e = 'Атаулы аргументтер: орны емес, аты маңызды.'
    else: code = f'def f(x):\n    print(x * 2, end=" ")\nr = f({a})\nprint(r)'; e = 'return жоқ функция None қайтарады; print нәтижесі бөлек шығады.'
    muts = [(code.replace('n <= 1', 'n <= 0').replace('n < 10', 'n < 100').replace('f({b}, 1)', f'f({b})').replace('g(L)\ng(L)', 'g(L)').replace('b={a}, a={b}', f'{a}, {b}'), 'аргумент/базалық шарт қате оқылды'),
            (code.replace('return n * f', 'return n + f').replace('+ n % 10', '* (n % 10)').replace('g(x)\n', 'x = g(x)\n').replace('return f(n - 1) + n', 'return f(n - 1) + 1').replace('r = f', 'r = 0\nf'), 'функцияның қайтаратын мәні/әсері қате түсінілді')]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

FAMILIES = {
    'Математикалық амалдар': [f_arith, f_arith, f_types, f_swap],
    'Алғашқы код': [f_types, f_swap, f_arith],
    'Python-ға кіріспе': [f_types, f_swap],
    'String': [f_str],
    'List': [f_list],
    'For циклі': [f_for, f_for, f_for_str, f_nested, f_divisors, f_breakcont, f_digits],
    'Шартты операторлар': [f_if, f_if, f_digits],
    'While циклі': [f_while, f_while, f_divisors],
    'Трассировка': [f_trace, f_trace, f_while],
    'Екіөлшемді массивтер': [f_2d],
    'Тізім генераторы': [f_comp],
    'Функция және процедура': [f_func],
}

def make(topic):
    fams = FAMILIES.get(topic)
    if not fams: return None
    for _ in range(50):
        r = build(ch(fams))
        if r: return r
    return None

# ======================= қосымша отбасылар (көбірек әртүрлілік) =======================
def f_while2():
    k = ri(0, 11)
    n = ri(30, 400)
    if k == 0: code = f'n = {n}\nc = 0\nwhile n % 2 == 0:\n    n //= 2\n    c += 1\nprint(c, n)'; e = 'n 2-ге бөлінгенше бөлеміз: c — 2-нің дәрежесі, n — қалған тақ бөлік.'
    elif k == 1: code = f'n = {n}\nwhile n >= 10:\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    n = s\nprint(n)'; e = 'Цифрлық түбір: бір таңбалы болғанша цифрлар қосындысын аламыз.'
    elif k == 2: code = f'n = {n}\nc = 0\nwhile n > 0:\n    if n % 10 % 2 == 0:\n        c += 1\n    n //= 10\nprint(c)'; e = 'Жұп цифрлар саны (0 да жұп).'
    elif k == 3:
        st = ri(2, 7); code = f'n = {ri(15, 40)}\nwhile n > 0:\n    print(n, end=" ")\n    n -= {st}'; e = f'n-ді {st}-ке азайтып, оң болғанша шығарамыз.'
    elif k == 4:
        a = lst(7, 1, 30); t = ri(10, 25)
        code = f'a = {a}\ni = 0\nwhile i < len(a) and a[i] <= {t}:\n    i += 1\nprint(i)'; e = f'{t}-тен үлкен бірінші элементтің индексі (табылмаса — len(a)).'
    elif k == 5:
        code = f'n = {n}\nwhile True:\n    n -= 7\n    if n % 5 == 0:\n        break\nprint(n)'; e = 'while True — break кездескенше қайталанады.'
    elif k == 6:
        p, r = ri(5, 20) * 1000, ch([10, 20, 25, 50])
        code = f'm = {p}\ny = 0\nwhile m < {p * 2}:\n    m += m * {r} // 100\n    y += 1\nprint(y)'; e = f'Сома жыл сайын {r}%-ға өседі; екі есе болғанша жылдар саны.'
    elif k == 7:
        code = f'lo, hi = 1, {n}\nc = 0\nx = {ri(1, n)}\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    c += 1\n    if mid == x:\n        break\n    elif mid < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(c)'; e = 'Екілік іздеу: әр қадамда аралық екіге бөлінеді; қадамдар саны.'
    elif k == 8:
        code = f'n = {n}\nc = 0\nwhile n > 1:\n    n //= 3\n    c += 1\nprint(c)'; e = 'n 3-ке бүтін бөлініп, 1-ге жеткенше қадамдар саны.'
    elif k == 9:
        code = f's = 0\nk = 1\nwhile s + k <= {n}:\n    s += k\n    k += 2\nprint(s)'; e = f'Тақ сандарды (1, 3, 5, …) қосамыз, қосынды {n}-нен аспайтындай.'
    elif k == 10:
        code = f'a = {lst(6, 1, 20)}\ni = len(a) - 1\ns = 0\nwhile i >= 0:\n    s += a[i]\n    i -= 2\nprint(s)'; e = 'Соңғы элементтен бастап бір элемент аттап қосамыз.'
    else:
        code = f'n = {n}\np = 1\nwhile n > 0:\n    d = n % 10\n    if d > 0:\n        p *= d\n    n //= 10\nprint(p)'; e = 'Нөлден өзге цифрлардың көбейтіндісі.'
    muts = [(code.replace('while n % 2 == 0', 'while n % 2 == 1').replace('n >= 10', 'n > 10').replace('<= len', '< len').replace('a[i] <= ', 'a[i] < ').replace('n -= 7', 'n -= 5').replace('m < ', 'm <= ').replace('lo <= hi', 'lo < hi').replace('n > 1:', 'n > 0:').replace('s + k <=', 's + k <').replace('i -= 2', 'i -= 1').replace('d > 0', 'd >= 0'), 'цикл шарты / шекара қате оқылды'),
            (code.replace('c = 0', 'c = 1').replace('y = 0', 'y = 1').replace('i = 0\n', 'i = 1\n').replace('k = 1\n', 'k = 0\n').replace('p = 1', 'p = 0').replace('s = 0\nk', 's = 1\nk'), 'бастапқы мән қате алынды'),
            (code.replace('n //= 10\nprint(c)', 'n //= 100\nprint(c)').replace('print(c, n)', 'print(n, c)').replace('print(i)', 'print(i + 1)').replace('print(y)', 'print(y + 1)').replace('print(s)', 'print(s + k)'), 'нәтиже айнымалысы / қадам саны шатастырылды')]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

UPS = ['a += b', 'b += a', 'a -= 1', 'b *= 2', 'a = a * 2', 'b = b - a', 'a, b = b, a', 'a = a + b - 1', 'b += 3', 'a //= 2', 'b = a + 1', 'a %= 7']
def f_trace2():
    a, b = ri(1, 9), ri(1, 9); n = ri(2, 4)
    u1, u2 = R.sample(UPS, 2)
    code = f'a, b = {a}, {b}\nfor _ in range({n}):\n    {u1}\n    {u2}\nprint(a, b)'
    muts = [(code.replace(f'range({n})', f'range({n - 1})'), 'цикл бір қадам кем саналды'), (code.replace(f'range({n})', f'range({n + 1})'), 'range(n) — дәл n рет'),
            (f'a, b = {a}, {b}\nfor _ in range({n}):\n    {u2}\n    {u1}\nprint(a, b)', 'жолдардың орындалу реті ауыстырылды'), (code.replace('print(a, b)', 'print(b, a)'), 'шығару реті a, b')]
    def ex(o):
        g = {'a': a, 'b': b}; rows = [f'басында a={a}, b={b}']
        for i in range(n):
            exec(u1, {}, g); exec(u2, {}, g); rows.append(f'{i + 1}) a={g["a"]}, b={g["b"]}')
        return 'Трассировка: ' + '; '.join(rows) + f'. Нәтиже: {o}.'
    return code, muts, ex

SOPS = [('.upper()', 'upper() — бас әріптер'), ('.lower()', 'lower() — кіші әріптер'), ('[::-1]', '[::-1] — керісінше'), ('[1:]', '[1:] — бірінші символсыз'), ('[:-1]', '[:-1] — соңғы символсыз'),
        ('[::2]', '[::2] — әр екінші символ'), ('.replace("а", "")', 'replace — «а» әріптерін өшіру'), ('.replace("a", "")', 'replace — «a» әріптерін өшіру'), ('*2', '*2 — екі рет қайталау'), ('[2:6]', '[2:6] — 2…5 индекстер'), ('.strip("ал")', 'strip — шеттегі «а», «л» символдарын алу'), ('.title()', 'title() — бірінші әріп бас')]
SAGG = [('len({})', 'ұзындығы'), ('{}.count("{c}")', '«{c}» саны'), ('{}.find("{c}")', '«{c}» бірінші индексі'), ('{}', 'жолдың өзі'), ('{}[{i}]', '{i}-индекстегі символ'), ('{}[-2:]', 'соңғы екі символ')]
def f_str2():
    w = ch(WORDS)
    (o1, d1), (o2, d2) = R.sample(SOPS, 2)
    agg, ad = ch(SAGG)
    c = ch(sorted(set(w))); i = ri(0, 3)
    expr = agg.format('s' + o1 + o2, c=c, i=i) if '{}' in agg else agg
    code = f's = "{w}"\nprint({expr})'
    muts = [(f's = "{w}"\nprint({agg.format("s" + o2 + o1, c=c, i=i)})', 'әдістердің қолданылу реті ауыстырылды'), (f's = "{w}"\nprint({agg.format("s" + o2, c=c, i=i)})', f'бірінші амал ({d1}) ескерілмеді'),
            (f's = "{w}"\nprint({agg.format("s" + o1, c=c, i=i)})', f'екінші амал ({d2}) ескерілмеді'), (f's = "{w}"\nprint({agg.format("s", c=c, i=i)})', 'түрлендірулер жолды өзгертпейді деп саналды')]
    return code, muts, lambda o: f'Солдан оңға: {d1}, сосын {d2}; соңында — {ad.format(c=c, i=i)}. Нәтиже: {o}.'

def f_func2():
    k = ri(0, 9); a, b = ri(2, 9), ri(2, 9)
    if k == 0: code = f'def sq(x):\n    return x * x\ndef f(x):\n    return sq(x) + sq(x + 1)\nprint(f({a}))'; e = 'Функция ішінде басқа функция шақырылады.'
    elif k == 1: code = f'def p(b, n):\n    if n == 0:\n        return 1\n    return b * p(b, n - 1)\nprint(p({ri(2, 3)}, {ri(3, 6)}))'; e = 'Рекурсиямен дәреже есептеу.'
    elif k == 2: code = f'def fib(n):\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)\nprint(fib({ri(5, 11)}))'; e = 'Фибоначчи рекурсиясы: fib(0)=0, fib(1)=1.'
    elif k == 3: code = f'f = lambda x: x % {a} + x // {a}\nprint(f({ri(20, 90)}))'; e = 'lambda — бір өрнекті қысқа функция.'
    elif k == 4: code = f'L = {lst(5, 1, 20)}\nprint(list(map(lambda x: x * {a} % 10, L)))'; e = 'map() функцияны тізімнің әр элементіне қолданады.'
    elif k == 5: code = f'W = {R.sample(WORDS, 4)}\nprint(sorted(W, key=len)[0])'; e = 'sorted(key=len) — ұзындығы бойынша сұрыптау (тең болса бастапқы реті сақталады).'
    elif k == 6: code = f'x = {a}\ndef f():\n    global x\n    x += {b}\nf()\nf()\nprint(x)'; e = 'global — функция сыртқы айнымалыны өзгертеді.'
    elif k == 7: code = f'def f(*args):\n    return sum(args) - max(args)\nprint(f({a}, {b}, {ri(1, 9)}, {ri(1, 9)}))'; e = '*args — кез келген санды аргументтер кортежі.'
    elif k == 8: code = f'def rev(s):\n    if len(s) <= 1:\n        return s\n    return rev(s[1:]) + s[0]\nprint(rev("{ch(WORDS)[:6]}"))'; e = 'Рекурсиямен жолды керісінше жазу.'
    else: code = f'def f(n):\n    return [i for i in range(1, n + 1) if n % i == 0]\nprint(len(f({ri(12, 60)})))'; e = 'Функция бөлгіштер тізімін қайтарады; оның ұзындығы.'
    muts = [(code.replace('sq(x + 1)', 'sq(x) + 1').replace('n == 0', 'n == 1').replace('n < 2', 'n < 1').replace('x // ', 'x / ').replace('% 10', '').replace('key=len)[0]', 'key=len)[-1]').replace('f()\nf()', 'f()').replace('- max(args)', '').replace('+ s[0]', '').replace('n + 1)', 'n)'), 'базалық шарт / өрнек қате оқылды'),
            (code.replace('return x * x', 'return x * 2').replace('return b * p', 'return b + p').replace('fib(n - 2)', '1').replace('lambda x: x % ', 'lambda x: x // ').replace('sorted(W, key=len)', 'sorted(W)').replace('x += ', 'x = ').replace('sum(args)', 'max(args)').replace('rev(s[1:]) + s[0]', 's[0] + rev(s[1:])').replace('n % i == 0', 'i % 2 == 0'), 'функцияның әрекеті қате түсінілді')]
    return code, muts, lambda o: e + f' Нәтиже: {o}.'

def f_sortq():
    a = R.sample(range(1, 40), ri(5, 6))
    k = ri(0, 9)
    kk = ri(1, 2)
    def bubble(x, passes):
        x = x[:]; sw = 0
        for p in range(passes):
            for j in range(len(x) - 1 - p):
                if x[j] > x[j + 1]: x[j], x[j + 1] = x[j + 1], x[j]; sw += 1
        return x, sw
    def select(x, steps):
        x = x[:]
        for i in range(steps):
            m = min(range(i, len(x)), key=lambda t: x[t]); x[i], x[m] = x[m], x[i]
        return x
    def insert(x, steps):
        x = x[:]
        for i in range(1, steps + 1):
            v = x[i]; j = i - 1
            while j >= 0 and x[j] > v: x[j + 1] = x[j]; j -= 1
            x[j + 1] = v
        return x
    if k == 0:
        r = bubble(a, kk)[0]; q = f'{a} тізіміне көпіршікті сұрыптаудың (өсу реті) {kk}-өтуі орындалды. Тізім қандай болады?'
        w = [(bubble(a, kk + 1)[0], 'бір өту артық орындалды'), (sorted(a), 'толық сұрыпталды деп саналды'), (select(a, kk), 'таңдау әдісімен шатастырылды')]; e = 'Көпіршікті сұрыптау: көрші элементтер салыстырылып, үлкені оңға жылжиды; әр өтуде ең үлкені соңына «қалқып» шығады.'
    elif k == 1:
        r = select(a, kk); q = f'{a} тізіміне таңдау әдісімен (өсу реті) {kk} қадам орындалды. Тізім қандай болады?'
        w = [(select(a, kk + 1), 'бір қадам артық'), (bubble(a, kk)[0], 'көпіршікті сұрыптаумен шатастырылды'), (insert(a, kk), 'кірістіру әдісімен шатастырылды')]; e = 'Таңдау әдісі: әр қадамда қалған бөліктің ең кішісі табылып, i-орындағы элементпен алмастырылады.'
    elif k == 2:
        r = insert(a, kk); q = f'{a} тізіміне кірістіру әдісімен (өсу реті) {kk} қадам орындалды. Тізім қандай болады?'
        w = [(insert(a, kk + 1), 'бір қадам артық'), (select(a, kk), 'таңдау әдісімен шатастырылды'), (bubble(a, kk)[0], 'көпіршікті сұрыптаумен шатастырылды')]; e = 'Кірістіру әдісі: келесі элемент сол жақтағы сұрыпталған бөліктегі өз орнына кірістіріледі.'
    elif k == 3:
        r = bubble(a, len(a))[1]; q = f'{a} тізімін көпіршікті сұрыптаумен толық сұрыптағанда неше алмастыру (swap) жасалады?'
        w = [(r + 1, 'бір алмастыру артық саналды'), (r - 1 if r > 1 else r + 2, 'бір алмастыру кем саналды'), (len(a) * (len(a) - 1) // 2, 'салыстырулар саны алынды')]; e = 'Алмастырулар саны = инверсиялар саны (сол жақтағы үлкен элементтер жұбы).'
    elif k == 4:
        n = len(a); r = n * (n - 1) // 2; q = f'{n} элементтен тұратын тізімді көпіршікті сұрыптаудың (жақсартусыз) толық орындалуында неше салыстыру жасалады?'
        w = [(n * n, 'n² деп алынды'), (n - 1, 'бір өтудің салыстырулары ғана'), (n * (n - 1), 'екіге бөлінбеді')]; e = f'Салыстырулар: (n−1)+(n−2)+…+1 = n(n−1)/2 = {r}.'
    elif k == 5:
        i = ri(1, len(a) - 2); r = sorted(a)[i]; q = f'{a} тізімі өсу ретімен сұрыпталды. a[{i}] мәні неге тең?'
        w = [(sorted(a)[i + 1], 'индекс 0-ден басталады'), (a[i], 'сұрыптауға дейінгі мән'), (sorted(a, reverse=True)[i], 'кему реті алынды')]; e = 'Сұрыпталған тізімде индекс 0-ден басталады.'
    elif k == 6:
        r = sorted(a, reverse=True)[:3]; q = f'sorted({a}, reverse=True)[:3] нәтижесі қандай?'
        w = [(sorted(a)[:3], 'reverse=True — кему реті'), (sorted(a)[-3:], 'кему ретімен бірінші үшеуі'), (a[:3], 'сұрыпталмаған тізімнің кесіндісі')]; e = 'reverse=True — кему ретімен сұрыптау, сосын алғашқы үшеуі.'
    elif k == 7:
        r = bubble(a, len(a))[0]; p = 0
        x = a[:]
        while x != sorted(a):
            x = bubble(x, 1)[0]; p += 1
        r = p; q = f'{a} тізімі көпіршікті сұрыптаумен өсу ретіне келтірілді. Кем дегенде неше өту қажет болды (тізім сұрыпталған кезде тоқтаймыз)?'
        w = [(len(a) - 1, 'ең нашар жағдай алынды'), (p + 1, 'тексеру өтуі де саналды'), (max(1, p - 1), 'бір өту кем')]; e = 'Әр өтуден кейін тізімді тексереміз: сұрыпталса — тоқтаймыз.'
    elif k == 8:
        W = R.sample(WORDS, 4); r = sorted(W, key=len); q = f'sorted({W}, key=len) нәтижесі қандай?'
        w = [(sorted(W), 'алфавит бойынша сұрыпталды'), (sorted(W, key=len, reverse=True), 'кему реті емес'), (W, 'тізім өзгереді')]; e = 'key=len — сөз ұзындығы бойынша өсу реті; ұзындықтары тең болса, бастапқы реті сақталады (тұрақты сұрыптау).'
    else:
        r = sorted(a)[len(a) // 2]; q = f'{a} тізімін өсу ретімен сұрыптағанда ортаңғы (индексі {len(a) // 2}) элемент қандай?'
        w = [(a[len(a) // 2], 'сұрыптауға дейінгі ортаңғы элемент'), (sorted(a)[len(a) // 2 - 1], 'индекс шатастырылды'), (sum(a) // len(a), 'арифметикалық орта алынды')]; e = 'Алдымен сұрыптаймыз, сосын көрсетілген индекстегі элементті аламыз.'
    o = [str(r)] ; n = ['']
    for v, note in w:
        if str(v) not in o: o.append(str(v)); n.append(note)
    if len(o) < 4: return None
    return dict(q=q, o=o[:4], n=n[:4], e=e)

def f_graph():
    n = ri(4, 6)
    nodes = 'ABCDEF'[:n]
    edges = set()
    while len(edges) < ri(n, n + 3):
        u, v = R.sample(nodes, 2); edges.add(tuple(sorted((u, v))))
    E = sorted(edges)
    es = ', '.join(u + v for u, v in E)
    adj = {x: set() for x in nodes}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    k = ri(0, 5)
    def bfs(s):
        d = {s: 0}; qq = [s]
        while qq:
            x = qq.pop(0)
            for y in sorted(adj[x]):
                if y not in d: d[y] = d[x] + 1; qq.append(y)
        return d
    if k == 0:
        x = ch(nodes); r = len(adj[x]); q = f'Бағытталмаған граф қабырғалары: {es}. {x} төбесінің дәрежесі нешеге тең?'
        w = [(r + 1, 'бір қабырға артық саналды'), (len(E), 'барлық қабырғалар саны'), (max(0, r - 1), 'бір қабырға кем саналды')]; e = f'Дәреже — төбеге жанасатын қабырғалар саны: {x} — {", ".join(sorted(adj[x]))}.'
    elif k == 1:
        r = 2 * len(E); q = f'Бағытталмаған граф қабырғалары: {es}. Барлық төбелер дәрежелерінің қосындысы нешеге тең?'
        w = [(len(E), 'қабырғалар санының өзі'), (len(E) + n, 'төбелер саны қосылды'), (2 * len(E) - 1, 'есептеу қатесі')]; e = 'Дәрежелер қосындысы = 2 × қабырғалар саны (әр қабырға екі төбеге жанасады).'
    elif k == 2:
        s, t = R.sample(nodes, 2); d = bfs(s)
        if t not in d: return None
        r = d[t]; q = f'Бағытталмаған граф қабырғалары: {es}. {s} төбесінен {t} төбесіне ең қысқа жол неше қабырғадан тұрады?'
        w = [(r + 1, 'төбелер саны есептелді'), (max(1, r - 1), 'бір қабырға кем'), (len(E), 'барлық қабырғалар')]; e = f'Ені бойынша іздеу (BFS): {s}-тен қашықтықтар — ' + ', '.join(f'{x}:{d[x]}' for x in sorted(d)) + '.'
    elif k == 3:
        r = sum(1 for x in nodes if len(adj[x]) % 2 == 1); q = f'Бағытталмаған граф қабырғалары: {es}. Дәрежесі тақ төбелер неше?'
        w = [(r + 1, 'бір төбе артық'), (n - r, 'жұп дәрежелілер саналды'), (r + 2, 'есептеу қатесі')]; e = 'Әр төбенің дәрежесін санаймыз: ' + ', '.join(f'{x}:{len(adj[x])}' for x in nodes) + '. Тақ дәрежелі төбелер саны әрқашан жұп.'
    elif k == 4:
        r = n * (n - 1) // 2 - len(E); q = f'{n} төбелі бағытталмаған графта {len(E)} қабырға бар. Толық граф болуы үшін тағы неше қабырға қосу керек?'
        w = [(n * (n - 1) - len(E), 'бағытталған граф формуласы'), (n * (n - 1) // 2, 'толық графтың барлық қабырғалары'), (r + 1, 'есептеу қатесі')]; e = f'Толық графта n(n−1)/2 = {n * (n - 1) // 2} қабырға; {n * (n - 1) // 2} − {len(E)} = {r}.'
    else:
        x = ch(nodes); r = ''.join(sorted(adj[x])) or '—'; q = f'Бағытталмаған граф қабырғалары: {es}. {x} төбесінің көршілері қайсы?'
        others = [''.join(sorted(adj[y])) for y in nodes if y != x and adj[y] != adj[x] and adj[y]]
        w = [(o_, 'басқа төбенің көршілері') for o_ in others[:3]]; e = f'{x} төбесіне қабырғамен тікелей қосылған төбелер.'
    o = [str(r)]; nn = ['']
    for v, note in w:
        if str(v) not in o: o.append(str(v)); nn.append(note)
    if len(o) < 4: return None
    return dict(q=q, o=o[:4], n=nn[:4], e=e)

FAMILIES['While циклі'] = [f_while, f_while2, f_while2, f_divisors]
FAMILIES['Трассировка'] = [f_trace, f_trace2, f_trace2, f_while2]
FAMILIES['String'] = [f_str, f_str2, f_str2]
FAMILIES['Функция және процедура'] = [f_func, f_func2, f_func2]
QFAM = {'Сұрыптау алгоритмдері': f_sortq, 'Графтар': f_graph}

_make_old = make
def make(topic):
    if topic in QFAM:
        for _ in range(50):
            r = QFAM[topic]()
            if r: return dict(r, qtext=True)
        return None
    return _make_old(topic)

def iter_count(code):
    """while/for бірінші цикл денесінің орындалу санын есептеу"""
    lines = code.split('\n'); out = ['_it = 0']; done = False
    for ln in lines:
        out.append(ln)
        if not done and (ln.lstrip().startswith('while ') or ln.lstrip().startswith('for ')) and ln.endswith(':'):
            ind = len(ln) - len(ln.lstrip()) + 4
            out.append(' ' * ind + 'global _it\n' + ' ' * ind + '_it += 1' if False else ' ' * ind + '_it += 1')
            done = True
    out = [l for l in out if not l.strip().startswith('print(')]
    out.append('print(_it)')
    return run('\n'.join(out))

def f_iters():
    for _ in range(20):
        code, muts, expl = ch([f_while, f_while2, f_while2])()
        try:
            out = run(code); its = int(iter_count(code))
        except Exception:
            continue
        if its < 1 or its > 60: continue
        opts = [str(its)]; notes = ['']
        for v, note in [(its + 1, 'шарт тағы бір рет тексеріледі, бірақ дене орындалмайды — артық санау'), (its - 1, 'бірінші қадам есептелмеді'), (out if out != str(its) else its + 2, 'программаның шығаратын мәні, ал сұрақ — қайталану саны'), (its + 2, 'есептеу қатесі')]:
            if str(v) not in opts and str(v) and len(str(v)) < 30: opts.append(str(v)); notes.append(note)
            if len(opts) == 4: break
        if len(opts) < 4: continue
        return dict(q='Цикл денесі неше рет орындалады?', code=code, o=opts, n=notes, e=expl(out).replace('Нәтиже:', 'Программа соңында шығаратын мән:') + f' Цикл денесі {its} рет орындалады.', qtext=True)
    return None


_make2 = make
def make(topic):
    if topic == 'While циклі' and R.random() < .5:
        r = f_iters()
        if r: return r
    if topic == 'While циклі':
        return _make_old(topic)
    return _make2(topic)
