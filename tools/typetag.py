#!/usr/bin/env python3
"""Үлгі белгісі (g). Бір g алған сұрақтарды сайт бір жиынтыққа қатар салмайды (алдымен әр g-ден бір-бірден алады).
  math, geom, ms : саны ғана бөлек есептер
  phys           : бір құбылыстың («Идеал газ: …») есептері + бұрынғы g
  eng, rus       : бір ереженің әр түрлі сұралуы (бірін тап, артығын тап, қатарын тап…)
  қалғандары     : бір фактіні басқа сөзбен сұраған сұрақтар (апта ішінде де, апталар арасында да)
Базаға сұрақ қосқан соң қайта іске қосу керек (crypt.py unlock-тан кейін):
  python3 tools/typetag.py math ms geom phys eng rus adeb bio chem geo hist inf kaz law lit wh"""
import re, json, glob, sys, hashlib, collections, os, math
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
def coarse(q):
    s = re.sub(r'<[^>]+>', ' ', q)
    s = re.sub(r'\\(left|right|displaystyle|,|;|!|quad)|\\ ', '', s)
    s = re.sub(r'\\d?frac\{[^{}]*\}\{[^{}]*\}|\\d?frac\s*\d\s*\d', '#', s)
    s = re.sub(r'\d+([.,]\d+)?|[⁰¹²³⁴⁵⁶⁷⁸⁹]+', '#', s); s = re.sub(r'[-+−]\s*', '+', s); s = re.sub(r'#\s*([a-z])', r'\1', s); s = re.sub(r'\+#(?![\w^])', '', s)
    s = re.sub(r'[<>≤≥]|\\(le|ge|lt|gt)q?\b', '<', s)
    return re.sub(r'[\s${}()\[\]=+#.,:;]+', ' ', s).strip().lower()
W = lambda s: frozenset(w[:6] for w in re.findall(r'[^\W\d_]{3,}', s))
def read(f):
    t = open(f, encoding='utf8').read(); m = re.search(r'QBANK\["?\w+"?\]\s*=\s*', t); o, e = json.JSONDecoder().raw_decode(t, m.end()); return t[:m.end()], o, t[e:]
T = lambda k: 't' + hashlib.md5(k.encode()).hexdigest()[:6]
W5 = lambda s: set(w[:5] for w in re.findall(r'[^\W\d_]{4,}|\d{3,}', re.sub('<[^>]+>', ' ', s.lower())))
ans = lambda x: re.sub(r'\W+', ' ', str(x['o'][x['a']]).lower()).strip()
def facts(its):
    """бір фактіні сұрайтын сұрақтар тобы: сирек сөздері ортақ (idf бойынша Жаккар) және жауабы бірдей, не мәтіні тым жақын"""
    S = [W5(str(x['q']) + ' ' + str(x.get('code') or '')) for x in its]; df = collections.Counter(t for s in S for t in s); N = len(its); idf = lambda t: math.log(N / df[t])
    A = [ans(x) for x in its]; inv = collections.defaultdict(list); par = list(range(N))
    def fd(i):
        while par[i] != i: i = par[i]
        return i
    for i, s in enumerate(S):
        for t in s: inv[t].append(i)
    for i, s in enumerate(S):
        c = collections.Counter()
        for t in s:
            if len(inv[t]) < 400:
                for j in inv[t]:
                    if j > i: c[j] += idf(t)
        wi = sum(map(idf, s))
        for j, v in c.items():
            sim = v / (wi + sum(map(idf, S[j])) - v or 1); a, b = A[i], A[j]
            same = a == b or len(a) > 4 and a in b or len(b) > 4 and b in a
            triv = not re.search(r'[^\W\d_]{4,}', a)                    # «1-А, 2-Б», «5», «12 г» сияқты жауап ештеңе дәлелдемейді
            if sim >= .8 or same and sim >= (.55 if triv else .3): par[fd(j)] = fd(i)
    return [fd(i) for i in range(N)]
def tag_other(d, B):
    its = [x for _, o, _ in B for x in o['items']]
    if d in ('eng', 'rus'):
        for _, o, _ in B:
            for x in o['items']:
                m = re.match(r's?\d+', str(x.get('g') or ''))
                if m: x['g'] = T(f"{d}{o['week']}:{m[0]}")
    elif d == 'phys':
        for _, o, _ in B:
            for x in o['items']:
                m = re.match(r'([^:$?]{6,70}): ', str(x['q']))
                if m: x['g'] = T(m[1])
    else:
        f = facts(its); c = collections.Counter(f)
        for x, k in zip(its, f):
            if c[k] > 1: x['g'] = T(d + its[k]['id'])
            else: x.pop('g', None)
    c = collections.Counter(x['g'] for x in its if 'g' in x); return len(its), sum(v > 1 for v in c.values()), sum(v - 1 for v in c.values()), sorted(c.values())[-5:]
def main():
    for d in sys.argv[1:]:
        fs = sorted(f for f in glob.glob(f'{D}/w*.js' if d == 'inf' else f'{D}/{d}/*.js') if re.search(r'\d\d\.js$', f)); B = [read(f) for f in fs]
        if d not in ('math', 'ms', 'geom'):
            print(d, *tag_other(d, B))
            for f, (a, o, b) in zip(fs, B): open(f, 'w', encoding='utf8').write(a + json.dumps(o, ensure_ascii=False, separators=(',', ':')) + b)
            continue
        ks = {}                                         # үлгі кілті -> өкілі
        for _, o, _ in B:
            for x in o['items']: ks.setdefault(coarse(x['q']), None)
        L = list(ks); par = list(range(len(L)))
        def fd(i):
            while par[i] != i: i = par[i]
            return i
        S = [W(k) for k in L]
        if d == 'ms':                                   # аты-заты ғана ауысқан мәтін есептер
            inv = collections.defaultdict(list)
            for i, s in enumerate(S):
                for w in s: inv[w].append(i)
            for i, s in enumerate(S):
                if len(s) < 6: continue
                c = collections.Counter(j for w in s for j in inv[w] if j > i)
                for j, n in c.items():
                    if n / len(s | S[j]) >= .75: par[fd(j)] = fd(i)
        tot = collections.Counter()
        for f, (a, o, b) in zip(fs, B):
            c = collections.Counter()
            for x in o['items']: x['g'] = 't' + hashlib.md5(L[fd(L.index(coarse(x['q'])))].encode()).hexdigest()[:6]; c[x['g'], x['l']] += 1
            open(f, 'w', encoding='utf8').write(a + json.dumps(o, ensure_ascii=False, separators=(',', ':')) + b)
            print(d, f[-6:-3], len(o['items']), {l: len({g for g, k in c if k == l}) for l in 'ABC'})
main()
