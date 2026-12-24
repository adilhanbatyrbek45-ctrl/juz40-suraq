#!/usr/bin/env python3
"""Құқық аптасын жинау: python3 tools/law/build.py N файл.txt
Файл форматы (реподан тыс сақталады):
  ##A / ##B / ##C           – деңгей
  #3                        – тақырып нөмірі (lweeks.js ішіндегі реті)
  Сұрақ|Дұрыс|Қате1~түсіндірме|Қате2~түсіндірме|Қате3~түсіндірме[|e:қосымша түсіндірме]
Нәтиже: data/law/lNN.js + lweeks.js ішіндегі сандар. Қате не ескерту болса, файл жазылмайды."""
import json, random, sys, os, re
from collections import Counter
week = int(sys.argv[1]); src = sys.argv[2]
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
wp = os.path.join(root, 'data', 'law', 'lweeks.js')
W = json.loads(open(wp, encoding='utf8').read().split('=', 1)[1].rstrip().rstrip(';'))
info = next(w for w in W if w['n'] == week); need = {'A': 100, 'B': 60, 'C': 40}
rng = random.Random(20300000 + week); rows = {'A': [], 'B': [], 'C': []}; errs = []; lv = top = None
for ln, r in enumerate(open(src, encoding='utf8'), 1):
    r = r.strip()
    if not r: continue
    if r.startswith('##'): lv = r[2:].strip(); continue
    if re.fullmatch(r'#\d+', r): top = info['topics'][int(r[1:]) - 1]; continue
    p = [x.strip() for x in r.split('|')]; e = p.pop()[2:].strip() if p[-1].startswith('e:') else None
    if len(p) != 5 or any(x.count('~') != 1 for x in p[2:]) or '~' in p[0] + p[1]: errs.append(f'{ln}: формат: {r[:70]}'); continue
    q, cor = p[:2]; o = [x.split('~')[0].strip() for x in p[2:]]; n = [x.split('~')[1].strip() for x in p[2:]]
    if not all([q, cor] + o + n): errs.append(f'{ln}: бос өріс')
    if len({x.lower() for x in o + [cor]}) != 4: errs.append(f'{ln}: нұсқалар қайталанады: {q[:50]}')
    if len(cor) > max(map(len, o)): errs.append(f'{ln}: дұрыс жауап ең ұзын: {q[:50]} → {cor}')
    if re.search('[a-z]', q + cor + ''.join(o + n)): errs.append(f'{ln}: латын әрпі: {q[:50]}')
    rows[lv].append((top, q, cor, o, n, e))
items = []
for L in 'ABC':
    if len(rows[L]) < need[L]: errs.append(f'{L}: {len(rows[L])}, кемі {need[L]} керек')
    pos = [i % 4 for i in range(len(rows[L]))]; rng.shuffle(pos)
    for k, ((t, q, cor, o, n, e), a) in enumerate(zip(rows[L], pos), 1):
        z = list(zip(o, n)); rng.shuffle(z); o = [x[0] for x in z]; n = [x[1] for x in z]
        o.insert(a, cor); n.insert(a, '')
        it = {'id': f'L{week:02d}-{L}-{k:03d}', 'l': L, 't': t, 'q': q, 'o': o, 'a': a, 'n': n}
        if e: it['e'] = e
        items.append(it)
tc = Counter(i['t'] for i in items)
for t in info['topics']:
    if t not in tc and t != 'Кіріспе': errs.append('сұрақ жоқ тақырып: ' + t)
for x in errs: print('ҚАТЕ', x)
print({L: len(rows[L]) for L in rows})
if errs: sys.exit(1)
open(os.path.join(root, 'data', 'law', f'l{week:02d}.js'), 'w', encoding='utf8').write(
    f'window.QBANK=window.QBANK||{{}};QBANK["l{week}"]=' + json.dumps({'week': week, 'items': items}, ensure_ascii=False, separators=(',', ':')) + ';\n')
info['cnt'] = {L: len(rows[L]) for L in 'ABC'}; info.pop('soon', None)
open(wp, 'w', encoding='utf8').write('window.LWEEKS=' + json.dumps(W, ensure_ascii=False) + ';\n')
