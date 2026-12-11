#!/usr/bin/env python3
"""Биология аптасын жинау: python3 tools/bio/build.py N src_dir
src_dir ішінде a.txt (100 жол), b.txt (60), c.txt (40).
Жол форматы:  L|Тақырып|Сұрақ|Дұрыс жауап|Қате1~түсіндірме|Қате2~түсіндірме|Қате3~түсіндірме[|e:есептің шешуі]
Нәтиже: data/bio/bNN.js (дұрыс жауап орны әр деңгейде тең бөлінеді)."""
import json, random, sys, os
from collections import Counter
week = int(sys.argv[1]); src = sys.argv[2]
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
need = {'A': 100, 'B': 60, 'C': 40}
rng = random.Random(20260000 + week)
items, errs, warns = [], [], []
for lv, f in (('A', 'a.txt'), ('B', 'b.txt'), ('C', 'c.txt')):
    rows = [l.rstrip('\n') for l in open(os.path.join(src, f), encoding='utf8') if l.strip()]
    if len(rows) != need[lv]: errs.append(f'{f}: {len(rows)} жол, керегі {need[lv]}')
    pos = [i % 4 for i in range(len(rows))]; rng.shuffle(pos)
    for k, (r, p) in enumerate(zip(rows, pos)):
        parts = r.split('|')
        if len(parts) < 7: errs.append(f'{f}:{k+1}: бөлік жетіспейді'); continue
        l, t, q, cor = parts[:4]; rest = parts[4:]
        e = rest.pop()[2:] if rest and rest[-1].startswith('e:') else None
        if l != lv: errs.append(f'{f}:{k+1}: деңгей {l} != {lv}')
        if len(rest) != 3 or any(x.count('~') != 1 for x in rest):
            errs.append(f'{f}:{k+1}: 3 қате нұсқа «нұсқа~түсіндірме» түрінде болуы керек'); continue
        o = [x.split('~')[0].strip() for x in rest]; n = [x.split('~')[1].strip() for x in rest]
        if any(not x for x in o + n): errs.append(f'{f}:{k+1}: бос нұсқа/түсіндірме')
        o.insert(p, cor.strip()); n.insert(p, '')
        if len(set(o)) != 4: errs.append(f'{f}:{k+1}: нұсқалар қайталанады')
        iid = f'B{week:02d}-{lv}-{k+1:03d}'
        if len(cor) > max(len(x) for x in o if x != cor) + 2:
            warns.append(f'{iid} ({f}:{k+1}): дұрыс жауап ең ұзын – «{cor}»')
        it = {'id': iid, 'l': lv, 't': t.strip(), 'q': q.strip(), 'o': o, 'a': p, 'n': n}
        if e: it['e'] = e.strip()
        items.append(it)
qs = Counter(i['q'] for i in items)
for q, c in qs.items():
    if c > 1: warns.append(f'қайталанған сұрақ ×{c}: {q[:60]}')
for x in errs: print('ҚАТЕ:', x)
for x in warns: print('ЕСКЕРТУ:', x)
if errs: sys.exit(1)
out = os.path.join(root, 'data', 'bio', f'b{week:02d}.js')
s = f'window.QBANK=window.QBANK||{{}};QBANK["b{week}"]=' + json.dumps({'week': week, 'items': items}, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(out, 'w', encoding='utf8').write(s)
print(out, len(items), dict(Counter(i['l'] for i in items)), 'жауап орны:', dict(sorted(Counter(i['a'] for i in items).items())))
if warns: print('Ескертулерді түзетіп, қайта іске қос (дұрыс жауап ең ұзын болмауы керек).')
