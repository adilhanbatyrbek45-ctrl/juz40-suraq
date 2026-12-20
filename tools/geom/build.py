#!/usr/bin/env python3
"""Геометрия аптасын жинау:  python3 tools/geom/build.py N
tools/geom/gNN.py ішіндегі шаблондардан 300 сұрақ (150 A · 90 B · 60 C) жасайды → data/geom/gNN.js
Шаблон: @T('A') def f(r): return mk(...)  — дұрыс жауап o[0]-де, орны мұнда араластырылады.
THEORY = [ txt(...), … ] — қолмен жазылған теориялық сұрақтар (алдымен кіреді)."""
import json, os, sys, random, importlib, math
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from gbase import Skip
ROOT = os.path.dirname(os.path.dirname(HERE))
NEED = {'A': 150, 'B': 90, 'C': 60}

def build(week):
    mod = importlib.import_module(f'g{week:02d}')
    r = random.Random(20261220 + week * 101)
    items, keys = [], set()
    def key(it): return it['q'] + '|' + '|'.join(sorted(it['o']))
    by = defaultdict(list)
    for th in getattr(mod, 'THEORY', []):
        if key(th) in keys: sys.exit('қайталанған теория: ' + th['q'])
        keys.add(key(th)); by[th['l']].append(th)
    for L, need in NEED.items():
        T = [f for f in mod.TEMPLATES if f.level == L]
        left = need - len(by[L])
        if left < 0: sys.exit(f'{L}: теория тым көп')
        if not T and left: sys.exit(f'{L}: шаблон жоқ')
        # әр шаблонға тең үлес (салмағымен), бірақ әр шаблон кемінде 1
        tw = sum(f.w for f in T)
        quota = {f: max(1, math.floor(left * f.w / tw)) for f in T}
        while sum(quota.values()) < left:
            f = r.choice(T); quota[f] += 1
        while sum(quota.values()) > left:
            f = max(quota, key=lambda g: quota[g]); quota[f] -= 1
        got = Counter()
        for f in T:
            tries = 0; dup = 0
            while got[f] < quota[f] and tries < 4000 and dup < 150:
                tries += 1
                try: it = f(r)
                except Skip: continue
                assert it['l'] == L, (f.__name__, it['l'])
                k = key(it)
                if k in keys: dup += 1; continue
                keys.add(k); it['_src'] = f.__name__; by[L].append(it); got[f] += 1
            if got[f] < quota[f]:   # жетпесе, қалғанын басқа шаблондарға береміз
                print(f'  ескерту: {f.__name__} {got[f]}/{quota[f]}')
                extra = quota[f] - got[f]; others = [g for g in T if g is not f]
                for _ in range(extra):
                    for _t in range(4000):
                        g = r.choice(others)
                        try: it = g(r)
                        except Skip: continue
                        if key(it) in keys: continue
                        keys.add(key(it)); it['_src'] = g.__name__; by[L].append(it); break
        lst = by[L]
        if len(lst) != need: sys.exit(f'{L}: {len(lst)} != {need}')
        # ретін араластырмаймыз: тақырып бойынша топтап, ішінде араластырамыз
        r.shuffle(lst)
        order = {t: i for i, t in enumerate(mod.TOPICS)}
        lst.sort(key=lambda it: order.get(it['t'], 99))
        pos = [i % 4 for i in range(need)]; r.shuffle(pos)
        for k, (it, p) in enumerate(zip(lst, pos)):
            o, n = it['o'], it['n']
            o.insert(p, o.pop(0)); n.insert(p, n.pop(0))
            it['a'] = p
            it['id'] = f'G{week:02d}-{L}-{k + 1:03d}'
            items.append(it)
    out = []
    for it in items:
        d = {'id': it['id'], 'l': it['l'], 't': it['t'], 'q': it['q'], 'o': it['o'], 'a': it['a']}
        if any(it['n']): d['n'] = it['n']
        for k in ('e', 'f', 'img', 'tbl'):
            if it.get(k): d[k] = it[k]
        out.append(d)
    p = os.path.join(ROOT, 'data', 'geom', f'g{week:02d}.js')
    s = f'window.QBANK=window.QBANK||{{}};QBANK["g{week}"]=' + json.dumps({'week': week, 'items': out}, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(p, 'w', encoding='utf8').write(s)
    src = Counter(it.get('_src', 'THEORY') for it in items)
    print(p, len(out), dict(Counter(i['l'] for i in out)), 'тақырып:', dict(Counter(i['t'] for i in out)))
    print('  сурет:', sum(1 for i in out if i.get('img')), ' көлемі:', round(len(s) / 1024), 'KB')
    print('  шаблондар:', len(src), ' ең көбі:', src.most_common(4))

if __name__ == '__main__':
    build(int(sys.argv[1]))
