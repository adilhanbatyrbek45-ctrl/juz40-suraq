#!/usr/bin/env python3
"""Қолмен жазылған *.raw файлдардан build.py форматын дайындау: prep.py /папка
a.raw, b.raw:  Тақырып|Сұрақ|Дұрыс|Қате1~түс.|Қате2~түс.|Қате3~түс.
c.raw:  M|Тақырып|Нені немен|зат=сипат;зат=сипат;зат=сипат      (сәйкестендіру)
        S|Тақырып|Сұрақ|+дұрыс;-қате~себебі;…  (4 тұжырым, 2–3-і дұрыс)"""
import sys, os, random, itertools
d = sys.argv[1]
for lv in 'ab':
    rows = [l.strip() for l in open(f'{d}/{lv}.raw', encoding='utf8') if l.strip()]
    open(f'{d}/{lv}.txt', 'w', encoding='utf8').write('\n'.join(f'{lv.upper()}|{r}' for r in rows) + '\n')
out, R = [], random.Random(os.path.basename(d.rstrip('/')))
for l in open(f'{d}/c.raw', encoding='utf8'):
    if not l.strip(): continue
    k, t, q, body = l.rstrip('\n').split('|'); parts = body.split(';')
    if k == 'M':
        pr = [p.split('=', 1) for p in parts]; assert len(pr) == 3, l
        cats = [c for _, c in pr]; assert len(set(cats)) == 3, l
        while [c for _, c in pr] == cats: R.shuffle(cats)
        key = 'аәб'; f = lambda p: ', '.join(f'{i+1}-{x}' for i, x in enumerate(p))
        right = tuple(key[cats.index(c)] for _, c in pr)
        q = f'{q} сәйкестендір: ' + '; '.join(f'{i+1}) {a}' for i, (a, _) in enumerate(pr)) + '. ' + '; '.join(f'{x}) {c}' for x, c in zip(key, cats))
        wr = []
        for p in R.sample([p for p in itertools.permutations(key) if p != right], 3):
            i = next(i for i in range(3) if p[i] != right[i]); wr.append(f'{f(p)}~«{pr[i][0]}» – {pr[i][1]}')
        out.append('|'.join(['C', t, q, f(right)] + wr))
    else:
        assert len(parts) == 4, l
        ok = [i for i, p in enumerate(parts) if p[0] == '+']; assert len(ok) in (2, 3), l
        txt = [p[1:].split('~')[0] for p in parts]; why = [p.split('~')[1] if '~' in p else '' for p in parts]
        assert all(why[i] for i in range(4) if i not in ok), l
        f = lambda c: ', '.join(str(i + 1) for i in c)
        q = f'{q}: ' + '; '.join(f'{i+1}) {x}' for i, x in enumerate(txt))
        if len(ok) == 3: cs = [c for c in itertools.combinations(range(4), 3) if list(c) != ok]
        else: cs = R.sample([c for c in itertools.combinations(range(4), 2) if list(c) != ok], 2) + R.sample(list(itertools.combinations(range(4), 3)), 1)
        R.shuffle(cs); wr = []
        for c in cs:
            i = next(i for i in c if i not in ok); wr.append(f'{f(c)}~{i+1}-тұжырым қате: {why[i]}')
        out.append('|'.join(['C', t, q, f(ok)] + wr))
open(f'{d}/c.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n')
