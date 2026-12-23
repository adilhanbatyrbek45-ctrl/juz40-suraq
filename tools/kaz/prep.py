#!/usr/bin/env python3
"""Қолмен жазылған *.raw файлдардан build.py форматын дайындау: prep.py /папка

# Тақырып            — келесі жолдардың тақырыбы (kweeks.js-тегі атау)
@нұсқа=түсіндірме    — осы файлда нұсқа түсіндірмесіз (~ жоқ) келсе қолданылатын ортақ түсіндірме
a.raw, b.raw:  Сұрақ|Дұрыс|Қате1~түс.|Қате2~түс.|Қате3~түс.
c.raw:  M|Нені немен|зат=сипат;зат=сипат;зат=сипат      (сәйкестендіру)
        S|Сұрақ|+дұрыс;-қате~себебі;…  (4 тұжырым, 2–3-і дұрыс)"""
import sys, os, random, itertools
d = sys.argv[1]; NOTE = {}
def lines(f):
    t = None
    for n, l in enumerate(open(f'{d}/{f}.raw', encoding='utf8'), 1):
        l = l.strip()
        if not l: continue
        if l[0] == '#': t = l[1:].strip(); continue
        if l[0] == '@': k, v = l[1:].split('=', 1); NOTE[k] = v; continue
        yield n, t, l
bad = 0
for lv in 'ab':
    out = []
    for n, t, l in lines(lv):
        p = l.split('|')
        if len(p) != 5: print(f'{lv}.raw:{n}: {len(p)} бөлік: {l[:70]}'); bad = 1; continue
        w = []
        for x in p[2:]:
            if '~' not in x:
                if x not in NOTE: print(f'{lv}.raw:{n}: түсіндірме жоқ: {x}'); bad = 1; continue
                x += '~' + NOTE[x]
            w.append(x)
        out.append('|'.join([lv.upper(), t] + p[:2] + w))
    open(f'{d}/{lv}.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n')
out, R = [], random.Random(os.path.basename(d.rstrip('/')))
for n, t, l in lines('c'):
    try:
        k, q, body = l.split('|'); parts = body.split(';')
        if k == 'M':
            pr = [p.split('=', 1) for p in parts]; assert len(pr) == 3, '3 жұп керек'
            cats = [c for _, c in pr]; assert len(set(cats)) == 3, 'сипаттар қайталанады'
            while [c for _, c in pr] == cats: R.shuffle(cats)
            key = 'аәб'; f = lambda p: ', '.join(f'{i+1}-{x}' for i, x in enumerate(p))
            right = tuple(key[cats.index(c)] for _, c in pr)
            q = f'{q} сәйкестендір: ' + '; '.join(f'{i+1}) {a}' for i, (a, _) in enumerate(pr)) + '. ' + '; '.join(f'{x}) {c}' for x, c in zip(key, cats))
            wr = []
            for p in R.sample([p for p in itertools.permutations(key) if p != right], 3):
                i = next(i for i in range(3) if p[i] != right[i]); wr.append(f'{f(p)}~«{pr[i][0]}» – {pr[i][1]}')
            out.append('|'.join(['C', t, q, f(right)] + wr))
        else:
            assert len(parts) == 4, '4 тұжырым керек'
            ok = [i for i, p in enumerate(parts) if p[0] == '+']; assert len(ok) in (2, 3), 'дұрысы 2–3 болуы керек'
            txt = [p[1:].split('~')[0] for p in parts]; why = [p.split('~')[1] if '~' in p else '' for p in parts]
            assert all(why[i] for i in range(4) if i not in ok), 'себебі жоқ'
            f = lambda c: ', '.join(str(i + 1) for i in c)
            q = f'{q}: ' + '; '.join(f'{i+1}) {x}' for i, x in enumerate(txt))
            if len(ok) == 3: cs = [c for c in itertools.combinations(range(4), 3) if list(c) != ok]
            else: cs = R.sample([c for c in itertools.combinations(range(4), 2) if list(c) != ok], 2) + R.sample(list(itertools.combinations(range(4), 3)), 1)
            R.shuffle(cs); wr = []
            for c in cs:
                i = next(i for i in c if i not in ok); wr.append(f'{f(c)}~{i+1}-тұжырым қате: {why[i]}')
            out.append('|'.join(['C', t, q, f(ok)] + wr))
    except (AssertionError, ValueError) as e: print(f'c.raw:{n}: {e}: {l[:70]}'); bad = 1
open(f'{d}/c.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n')
sys.exit(bad)
