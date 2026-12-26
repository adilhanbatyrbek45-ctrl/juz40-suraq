#!/usr/bin/env python3
"""Орыс тілі аптасын жинау: python3 tools/rus/build.py N r01.txt   →  data/rus/rNN.js
Бастапқы .txt файл репода сақталмайды (ашық жауаптар бар).

  T Тақырып | Жанпейс 5 ч.1, с. 147          тақырып (rweeks.js-тегідей) және оқулық беті
  @key | белгі | түсіндірме = сөз; сөз~жеке түсіндірме; …      бір белгісі бар сөздер/сөйлемдер тобы
  G формалар | Атауы (сын.: Вид глагола) | key=«Бір сөзге» формула/ көпше р.п.; key=…     топтан сұрақ жинау
  A Сұрақ | дұрыс | қате~түсіндірме | қате~… | қате~… [| e:түсіндірме]     қолмен жазылған сұрақ
Бір топ × бір форма = бір үлгі (g), аптада ең көбі 2 рет.
"""
import sys, re, json, random, os
from collections import Counter, defaultdict
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LV = {'pick': 'A', 'same': 'A', 'neg': 'A', 'name': 'A', 'two': 'B', 'row': 'B', 'rowneg': 'B', 'order': 'B', 'pair': 'B', 'count': 'C', 'match': 'C'}
week = int(sys.argv[1]); rng = random.Random(777000 + week)
P, items, errs = {}, [], []
used = Counter(); corr = Counter(); topic = src = None; gi = 0
SH = lambda a: rng.sample(a, len(a))
def low(s): return s[0].lower() + s[1:] if len(s) > 1 and not s[1].isupper() else s
def q_(s): return s if s[-1] in '.!?…' and ' ' in s or s[0] == '«' else f'«{s}»'
def desc(k, w): return f'{q_(w)} — {P[k]["own"].get(w) or P[k]["desc"]}'
def take(k, n, bad=()):
    """ең аз қолданылған сөздерден n сөз"""
    pool = [w for w in SH(P[k]['w']) if w not in bad]
    if len(pool) < n: raise IndexError(f'{k}: сөз аз ({len(pool)}<{n})')
    pool.sort(key=lambda w: used[w]); top = pool[:max(n, min(len(pool), n + 3))]
    r = rng.sample(top, n)
    return r
def add(lv, q, cor, wrong, g=None, e=None, force=False):
    o = [w for w, _ in wrong]; n = [x for _, x in wrong]
    if len(wrong) != 3 or len(set(o + [cor])) != 4: raise ValueError('нұсқалар')
    if not force and len(cor) > max(map(len, o)): raise OverflowError
    if any(i['q'] == q and i['o'][i['a']] == cor for i in items): raise ValueError('қайталау')
    it = {'l': lv, 't': topic, 'q': q, 'o': [cor] + o, 'a': 0, 'n': [''] + n, 's': src}
    if e: it['e'] = e
    if g: it['g'] = g
    items.append(it)
def agr(g):
    c = g.split()[0][-1]
    return 0 if c in 'оеё' else 1 if c in 'аяь' else 2 if c in 'ыи' else 3
def J(ws, num=False):
    """сөздерді/сөйлемдерді біріктіру: сөйлемдер — бос орынмен, ұзын тіркестер — нүктелі үтірмен"""
    if MODE == 'sent': return ' '.join(f'{i}) {w}' if num else w for i, w in enumerate(ws, 1))
    if MODE == 'semi': return '; '.join(w[:-1] if w[-1] == '.' else w for w in ws)
    return ', '.join(ws)
MODE = ''
def mode(G):
    """топтағы барлық сөзге ортақ бөлгіш — нұсқалар бірдей көрінуі керек"""
    al = [w for k in G for w in P[k]['w']]; first = lambda w: next((c for c in w if c.isalpha()), 'а')
    if all(w[-1] in '.!?»)' and first(w).isupper() for w in al) and any(w[-1] in '.!?' for w in al): return 'sent'
    return 'semi' if any(',' in w or w.count(' ') > 1 or w[-1] in '.!?' for w in al) else ''
NOUN = set('Вид Разряд Способ Падеж Лицо Время Значение Стиль Форма Степень Род Склонение Спряжение Окончание Залог Наклонение Суффикс Тип Признак Часть Роль Функция Число Переходность Возвратность Строение Задача Схема Состав Группа Жанр Морфема Дополнение Глагол-связка Направление Место Соотношение Вопрос Знак Союз Подлежащее Определение'.split())
def form(f, gname, G, tgt, gid):
    keys = [k for k in G]; oth = [k for k in keys if k != tgt]; one, many = G[tgt]
    lab = lambda k: P[k]['lab']
    global MODE; MODE = mode(G)
    mark = lambda ws: [used.update([w]) for w in ws]
    if f == 'pick':
        c = min(take(tgt, min(3, len(P[tgt]['w']))), key=lambda w: corr[w, gname])
        ks = [oth[i % len(oth)] for i in range(3)]; ws = []
        for k in SH(ks): ws.append((take(k, 1, [w for w, _ in ws])[0], k))
        add('A', one, c, [(w, desc(k, w)) for w, k in ws], gid); corr[c, gname] += 1; mark([c] + [w for w, _ in ws])
    elif f == 'same':
        x, c = take(tgt, 2); ws = []
        for i in range(3): ws.append((take(oth[i % len(oth)], 1, [w for w, _ in ws])[0], oth[i % len(oth)]))
        t = [('такое же', ''), ('такая же', ''), ('такие же', ''), ('такой же', '')][agr(gname)][0]
        add('A', f'{gname}{" " + t + ", как" if gname.split()[0] in NOUN else ": то же, что"} в примере {x if x[-1] in ".!?" or x[0] == "«" else "«" + x + "»"}', c, [(w, desc(k, w)) for w, k in ws], gid, e=desc(tgt, x)); mark([x, c] + [w for w, _ in ws])
    elif f == 'neg':
        k = rng.choice(oth); c = take(k, 1)[0]; ws = take(tgt, 3)
        add('A', f'Лишнее среди {many}', c, [(w, desc(tgt, w)) for w in ws], gid, e=desc(k, c)); mark([c] + ws)
    elif f == 'name':
        c = take(tgt, 1)[0]; ks = [lab(k) for k in SH(oth)] + SH(X)
        ks = ks[:3]
        if len(ks) < 3: raise ValueError(f'{gname}: name үшін 4 белгі керек')
        add('A', f'{gname}: {c if c[-1] in ".!?" or c[0] == "«" else "«" + c + "»"}', lab(tgt), [(k, f'{q_(c)} — {P[tgt]["own"].get(c) or P[tgt]["desc"]}') for k in ks], gid); mark([c])
    elif f in ('row', 'two'):
        n = 3 if f == 'row' else 2; c = take(tgt, n); wr = []; seen = list(c)
        for i in range(3):
            k = oth[i % len(oth)]; x = take(k, 1, seen)[0]; seen.append(x)
            y = take(tgt, n - 1, c); r = SH(y + [x]); wr.append((J(r), desc(k, x)))
            mark(y + [x])
        add('B', ('Ряд ' if f == 'row' else 'Пара ') + many, J(c), wr, gid); mark(c)
    elif f == 'rowneg':
        k = rng.choice(oth); x = take(k, 1)[0]; y = take(tgt, 2); wr = []; seen = list(y)
        for i in range(3):
            r = take(tgt, 3); seen += r
            wr.append((J(r), f'лишнего слова нет: все слова — {P[tgt]["desc"]}'))
        add('B', f'Лишнее есть в ряду {many}', J(SH(y + [x])), wr, gid, e='Лишнее: ' + desc(k, x)); mark(y + [x])
    elif f == 'order':
        ks = SH(keys)[:3]
        if len(ks) < 3: ks = SH([keys[0]] * 2 + [keys[1]] * 2)
        ws = []
        for k in ks: ws.append(take(k, 1, ws)[0])
        cor = [lab(k) for k in ks]; al = []
        import itertools
        for p in SH(list(set(itertools.permutations(cor)))):
            if list(p) != cor: al.append(p)
        wr = []
        for p in al[:3]:
            i = next(i for i in range(len(p)) if p[i] != cor[i]); wr.append((', '.join(p), desc(ks[i], ws[i])))
        add('B', f'{gname} (по порядку): {J(ws, True)}', ', '.join(cor), wr, gid); mark(ws)
    elif f == 'pair':
        c = take(tgt, 1)[0]; wr = []; seen = [c]
        for i in range(3):
            k = SH(keys)[0]; w = take(k, 1, seen)[0]; seen.append(w); b = rng.choice([z for z in keys if z != k])
            wr.append((f'{w} — {lab(b)}', desc(k, w)))
        add('B', (f'{gname} указан{["о", "а", "ы", ""][agr(gname)]} верно' if gname.split()[0] in NOUN else f'Верно указано, {low(gname)}' if gname.startswith('Чем') else f'{gname}: верное соответствие'), f'{c} — {lab(tgt)}', wr, gid); mark(seen)
    elif f == 'count':
        n = rng.choice([2, 3] if MODE == 'sent' else [2, 3, 4]); t = take(tgt, n); m = (5 if MODE == 'sent' else 7) - n; o = []
        for i in range(m): o.append(take(oth[i % len(oth)], 1, o)[0])
        nums = SH([x for x in (n - 2, n - 1, n + 1, n + 2, n + 3) if 0 < x <= n + m])[:3]
        add('C', f'Количество {many}: {J(SH(t + o), True)}', str(n), [(str(x), f'подходят только {n}: {J(t)}') for x in nums], gid, e='Подходят: ' + J(t)); mark(t + o)
    elif f == 'match':
        ks = SH(keys)[:3]
        if len(ks) < 3: raise ValueError(f'{gname}: match үшін 3 топ керек')
        ws = [take(k, 1)[0] for k in ks]; L = SH(ks); ab = 'АБВ'
        c = tuple(ab[L.index(k)] for k in ks); import itertools
        al = [p for p in SH(list(itertools.permutations(ab))) if p != c][:3]
        fm = lambda p: ', '.join(f'{i+1}-{x}' for i, x in enumerate(p)); wr = []
        for p in al:
            i = next(i for i in range(3) if p[i] != c[i]); wr.append((fm(p), desc(ks[i], ws[i])))
        add('C', f'{gname}: установите соответствие. ' + ' '.join(f'{i+1}) {w}' + ('' if w[-1] in '.!?' else ';') for i, w in enumerate(ws)).rstrip(';') + ('' if ws[-1][-1] in '.!?' else '.') + ' ' + ' '.join(f'{ab[i]}) {lab(k)};' for i, k in enumerate(L)).rstrip(';'), fm(c), wr, gid); mark(ws)
for ln, l in enumerate(open(sys.argv[2], encoding='utf8'), 1):
    l = l.strip()
    if not l or l[0] == '#': continue
    try:
        if l.startswith('T '): topic, src = [x.strip() for x in l[2:].split('|')]
        elif l[0] == '@':
            h, b = l[1:].split('=', 1); k, lab, d = [x.strip() for x in h.split('|')]; ws, own = [], {}
            for x in b.split(';'):
                x = x.strip()
                if not x: continue
                w, _, n = x.partition('~'); w = w.strip().replace('¦', ';'); ws.append(w)
                if n: own[w] = n.strip()
            if len(set(ws)) != len(ws): errs.append(f'{ln}: қайталанған сөз {[w for w, c in Counter(ws).items() if c > 1]}')
            P[k] = {'lab': lab, 'desc': d, 'w': ws, 'own': own}
        elif l.startswith('G '):
            fs, gname, ks = [x.strip() for x in l[2:].split('|')]; gi += 1; G = {}; X = []
            for x in ks.split(';'):
                if x.strip().startswith('+='): X = [y.strip() for y in x.strip()[2:].split(',')]; continue      # name: тек қате белгілер
                k, v = x.strip().split('=', 1); a, _, b = v.partition('/'); G[k.strip()] = (a.strip(), b.strip())
            allw = Counter(w for k in G for w in P[k]['w'])
            for w, c in allw.items():
                if c > 1: errs.append(f'{ln}: «{w}» екі топта')
            asked = [k for k in G if G[k][0]]          # формуласы бар топтар ғана сұралады
            for fi, f in enumerate(fs.split(',')):
                f = f.strip(); cnt = 2
                if f[-1].isdigit(): cnt = int(f[-1]); f = f[:-1]
                if cnt > 2: errs.append(f'{ln}: {f} > 2')
                st = SH(asked); done = 0; tries = 0
                while done < cnt and tries < 400:
                    tgt = st[(done + fi + tries // 40) % len(st)]; tries += 1
                    try: form(f, gname, G, tgt, f'{gi}{f}'); done += 1
                    except (OverflowError, ValueError) as e:
                        last = e
                        if 'керек' in str(e): break
                if done < cnt: errs.append(f'{ln}: {gname}/{f}: {done}/{cnt} {last!r}')
        elif l[0] in 'ABC' and l[1] == ' ':
            p = [x.strip() for x in l[2:].split('|')]; e = None
            if p[-1].startswith('e:'): e = p.pop()[2:].strip()
            if len(p) != 5: raise ValueError(f'бөлік саны {len(p)}')
            wr = [tuple(y.strip() for y in x.split('~', 1)) for x in p[2:]]
            if any(len(x) != 2 or not x[1] for x in wr): raise ValueError('түсіндірме жоқ')
            if len(p[1]) > max(len(x[0]) for x in wr): errs.append(f'{ln}: дұрыс жауап ең ұзын — {p[1]}')
            add(l[0], p[0], p[1], wr, e=e, force=True)
        else: errs.append(f'{ln}: танылмаған жол {l[:50]}')
    except Exception as e: errs.append(f'{ln}: {e!r} — {l[:70]}')
# жауап орындарын тең бөлу, id
out = []
for lv in 'ABC':
    L = [i for i in items if i['l'] == lv]; pos = [i % 4 for i in range(len(L))]; rng.shuffle(pos)
    for k, (it, p) in enumerate(zip(L, pos), 1):
        o, n = it['o'][1:], it['n'][1:]; z = list(zip(o, n)); rng.shuffle(z)
        if all(re.fullmatch(r'\d+', x) for x in it['o']):       # сандар өсу ретімен
            z = sorted(zip(it['o'], it['n']), key=lambda x: int(x[0])); it['a'] = [x[1] for x in z].index('')
        else: z.insert(p, (it['o'][0], '')); it['a'] = p
        it['o'] = [x[0] for x in z]; it['n'] = [x[1] for x in z]
        out.append({'id': f'R{week:02d}-{lv}-{k:03d}', **it})
c = Counter(i['l'] for i in out)
for x in errs: print('ҚАТЕ:', x)
print(week, len(out), dict(c), 'жауап орны', dict(sorted(Counter(i['a'] for i in out).items())), 'қолмен:', sum('g' not in i for i in out))
if '-v' in sys.argv:
    for i in out: print(i['id'], i['q'], '||', ' | '.join(('*' if j == i['a'] else '') + o for j, o in enumerate(i['o'])), '##', ' | '.join(x for x in i['n'] if x), i.get('e', ''))
if errs: sys.exit(1)
f = os.path.join(root, 'data', 'rus', f'r{week:02d}.js')
open(f, 'w', encoding='utf8').write(f'window.QBANK=window.QBANK||{{}};QBANK["r{week}"]=' + json.dumps({'week': week, 'items': out}, ensure_ascii=False, separators=(',', ':')) + ';\n')
wp = os.path.join(root, 'data', 'rus', 'rweeks.js'); W = json.loads(open(wp, encoding='utf8').read().split('=', 1)[1].rstrip().rstrip(';'))
for w in W:
    if w['n'] == week: w['cnt'] = {k: c[k] for k in 'ABC'}; w.pop('soon', None)
open(wp, 'w', encoding='utf8').write('window.RWEEKS=' + json.dumps(W, ensure_ascii=False) + ';\n')
