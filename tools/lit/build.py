#!/usr/bin/env python3
"""Орыс әдебиеті аптасын жинау: python3 tools/lit/build.py N t01.txt   →  data/lit/tNN.js
Бастапқы .txt файл репода сақталмайды (ашық жауаптар бар).

  T Тақырып | Жанпейс 6 ч.2, с. 104–108              тақырып (tweeks.js-тегідей) және оқулық беті
  N слово = пояснение ; слово = пояснение             қате нұсқалардың түсіндірме сөздігі (апта бойы)
  A Сұрақ | дұрыс | қате~түсіндірме | қате | қате # неге      қолмен жазылған сұрақ (A, B, C)
      түсіндірме реті: өзінікі → сөздік (N) → «# неге»
  G A ответ = вопрос | ответ = вопрос && екінші сұрақ | +қосымша қате~түсіндірме     біртекті топ: әр жауапқа сұрақ, қателері — сол топтан
  M A Тақырыпша | a = 1 | b = 2 | …                 сәйкестік жиыны (≥4 жұп), әр жиыннан 1 сұрақ (M2 — 2 сұрақ)
  S C Верные утверждения о … | +шын | +шын | -жалған~неге | …      дұрыс тұжырымдар (≥4 тұжырым, дәл екеуі не үшеуі дұрыс)
  O C Порядок … | бірінші | екінші | үшінші | төртінші            оқиғалар реті
Дұрыс жауап ешқашан ең ұзын нұсқа болмауы керек.
"""
import sys, re, json, random, os
from collections import Counter
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
week = int(sys.argv[1]); rng = random.Random(9100 + week)
D, items, errs = {}, [], []; GR = []; topic = src = None; gi = 0
RL = 'АБВГДЕ'
def add(lv, q, cor, wrong, e=None, g=None, fixed=False):
    o = [w for w, _ in wrong]; n = [x for _, x in wrong]
    if len(wrong) != 3 or len(set(o + [cor])) != 4: errs.append(f'{ln}: нұсқалар — {q[:60]}'); return
    if any(not x for x in n): errs.append(f'{ln}: түсіндірме жоқ — {q[:50]} | {[w for w, x in wrong if not x]}'); return
    if len(cor) > max(map(len, o)) and all(w in D for w in o):      # ұзынырақ нұсқаны сол топтан аламыз
        for G in GR:
            if cor in G:
                L_ = [w for w in G if len(w) >= len(cor) and w != cor and w not in o and w not in q]
                j = [i for i, w in enumerate(o) if w in G]
                if L_ and j: i = min(j, key=lambda i: len(o[i])); o[i] = rng.choice(L_); n[i] = D[o[i]]; break
    if len(cor) > max(map(len, o)): errs.append(f'{ln}: дұрысы ең ұзын ({len(cor)}>{max(map(len, o))}) — {cor}'); return
    it = {'l': lv, 't': topic, 'q': q, 'o': [cor] + o, 'a': 0, 'n': [''] + n, 's': src}
    if e: it['e'] = e
    if g: it['g'] = g
    items.append(it)
def perm(n, cor, bad=3):
    out = []
    while len(out) < bad:
        p = cor[:]; rng.shuffle(p)
        if p != cor and p not in out: out.append(p)
    return out
for ln, L in enumerate(open(sys.argv[2], encoding='utf8'), 1):
    L = L.strip()
    if not L or L[0] == '#': continue
    k, r = L.split(' ', 1)
    if k == 'T': topic, src = [x.strip() for x in r.split('|')]
    elif k == 'N':
        GR.append([])
        for x in r.split(' ; '):
            a, b = x.split(' = ', 1); D[a.strip()] = b.strip(); GR[-1].append(a.strip())
    elif k in 'ABC':
        why = None
        if ' # ' in r: r, why = r.rsplit(' # ', 1)
        P = [x.strip() for x in r.split('|')]
        if len(P) != 5: errs.append(f'{ln}: {len(P)} бөлік — {r[:60]}'); continue
        W = []
        for x in P[2:]:
            a, _, b = x.partition('~'); a = a.strip(); W.append((a, b.strip() or D.get(a) or (why[0].upper() + why[1:] if why else '')))
        add(k, P[0], P[1], W, why[0].upper() + why[1:] if why else None)
    elif k == 'G':
        lv, r = r.split(' ', 1); P = [x.strip() for x in r.split('|')]; F, X = [], []
        for x in P:
            if x[0] == '+': a, _, b = x[1:].partition('~'); X.append((a.strip(), b.strip() or D.get(a.strip(), '')))
            else:
                if ' = ' not in x: errs.append(f'{ln}: = жоқ — {x[:40]}'); continue
                a, b = x.split(' = ', 1); F.append((a.strip(), [y.strip() for y in b.split('&&')]))
        pool = [(a, D.get(a) or b[0]) for a, b in F] + X; use = Counter()
        if len(pool) < 4 or len({a for a, _ in pool}) != len(pool): errs.append(f'{ln}: топ аз не қайталанады — {F[0][0]}'); continue
        for a, qq in F:
            for q in qq:
                c = [w for w in pool if w[0] != a and w[0].lower() not in q.lower()]; rng.shuffle(c); c.sort(key=lambda w: use[w[0]])
                L_ = [w for w in c if len(w[0]) >= len(a)]
                if len(c) < 3 or not L_: errs.append(f'{ln}: ұзынырақ қате керек ({len(a)}) — {a}'); continue
                w = c[:3]
                if not any(x in L_ for x in w): w = [L_[0]] + w[:2]
                for x in w: use[x[0]] += 1
                add(lv, q, a, w)
    elif k in ('M', 'M2'):
        lv, r = r.split(' ', 1); P = [x.strip() for x in r.split('|')]; pairs = [tuple(y.strip() for y in x.split(' = ', 1)) for x in P[1:]]; gi += 1
        if len(pairs) < 4: errs.append(f'{ln}: жұп аз'); continue
        rng.shuffle(pairs); used = 0
        for c in range(2 if k == 'M2' else 1):
            pk = (pairs[c * 3:] + pairs)[:3]; ex = [p for p in pairs if p not in pk][:1]
            R = [p[1] for p in pk + ex]
            if len(set(R)) != 4: errs.append(f'{ln}: оң жағы қайталанады'); break
            rng.shuffle(R); cor = [R.index(p[1]) for p in pk]
            fm = lambda c_: ', '.join(f'{i+1}-{RL[x]}' for i, x in enumerate(c_))
            bad = []
            while len(bad) < 3:
                x = rng.sample(range(4), 3)
                if x != cor and x not in bad: bad.append(x)
            q = f'{P[0]}: ' + ' '.join(f'{i+1}) {p[0]};' for i, p in enumerate(pk))[:-1] + '. ' + ' '.join(f'{RL[i]}) {x};' for i, x in enumerate(R))[:-1] + '.'
            nt = lambda x: 'Ошибка: ' + '; '.join(f'{pk[i][0]} — {pk[i][1]}' for i in range(3) if x[i] != cor[i])
            add(lv, q, fm(cor), [(fm(x), nt(x)) for x in bad], '; '.join(f'{a} — {b}' for a, b in pk), f'm{gi}')
    elif k == 'S':
        lv, r = r.split(' ', 1); P = [x.strip() for x in r.split('|')]; st = []
        for x in P[1:]:
            a, _, b = x[1:].partition('~'); st.append((x[0] == '+', a.strip(), b.strip()))
        rng.shuffle(st); T = [i + 1 for i, s in enumerate(st) if s[0]]; n = len(T); al = list(range(1, len(st) + 1))
        if n < 2 or n == len(st): errs.append(f'{ln}: дұрыс тұжырым саны'); continue
        bad = []
        import itertools
        cand = [list(c) for c in itertools.combinations(al, n) if list(c) != T]; rng.shuffle(cand)
        if len(cand) < 3: errs.append(f'{ln}: комбинация аз'); continue
        bad = cand[:3]
        def nt(x):
            f = [i for i in x if i not in T]; m = [i for i in T if i not in x]
            return '; '.join(f'{i}) неверно: {st[i-1][2]}' for i in f) + '; пропущено верное: ' + ', '.join(map(str, m))
        fm = lambda c_: ', '.join(map(str, c_))
        if any(not s[0] and not s[2] for s in st): errs.append(f'{ln}: жалғанға түсіндірме керек'); continue
        add(lv, f'{P[0]}: ' + ' '.join(f'{i+1}) {s[1]};' for i, s in enumerate(st))[:-1] + '.', fm(T), [(fm(x), nt(x)) for x in bad])
    elif k == 'O':
        lv, r = r.split(' ', 1); P = [x.strip() for x in r.split('|')]; ev = P[1:]; ix = list(range(len(ev)))
        while True:
            rng.shuffle(ix)
            if ix != sorted(ix): break
        cor = [ix.index(i) + 1 for i in range(len(ev))]; fm = lambda c_: ' → '.join(map(str, c_))
        cr = 'Верный порядок: ' + '; '.join(ev)
        add(lv, f'{P[0]}: ' + ' '.join(f'{i+1}) {ev[x]};' for i, x in enumerate(ix))[:-1] + '.', fm(cor), [(fm(x), cr) for x in perm(len(ev), cor)], cr)
    else: errs.append(f'{ln}: белгісіз жол — {L[:40]}')
qs = Counter((i['q'], i['o'][0]) for i in items)
errs += [f'қайталанған: {q[0][:60]}' for q, c in qs.items() if c > 1]
for x in errs: print('ҚАТЕ', x)
cc = Counter(i['l'] for i in items); print('барлығы', len(items), dict(cc), dict(Counter(i['t'] for i in items)))
if errs: sys.exit(1)
out = []
for lv in 'ABC':
    X = [i for i in items if i['l'] == lv]; pos = [j % 4 for j in range(len(X))]; rng.shuffle(pos)
    for j, (it, p) in enumerate(zip(X, pos)):
        ws = list(zip(it['o'][1:], it['n'][1:])); rng.shuffle(ws); ws.insert(p, (it['o'][0], ''))
        it['o'], it['n'], it['a'] = [w[0] for w in ws], [w[1] for w in ws], p
        out.append({'id': f'T{week:02d}-{lv}-{j+1:03d}', **it})
open(os.path.join(root, 'data', 'lit', f't{week:02d}.js'), 'w', encoding='utf8').write(f'window.QBANK=window.QBANK||{{}};QBANK["t{week}"]=' + json.dumps({'week': week, 'items': out}, ensure_ascii=False, separators=(',', ':')) + ';\n')
wp = os.path.join(root, 'data', 'lit', 'tweeks.js'); W = json.loads(open(wp, encoding='utf8').read().split('=', 1)[1].strip().rstrip(';'))
for w in W:
    if w['n'] == week: w['cnt'] = {k: cc[k] for k in 'ABC'}; w.pop('soon', None)
open(wp, 'w', encoding='utf8').write('window.TWEEKS=' + json.dumps(W, ensure_ascii=False) + ';\n')
