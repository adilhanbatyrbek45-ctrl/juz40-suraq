#!/usr/bin/env python3
"""Есеп үлгісінің белгісі (g): саны ғана бөлек есептер бір g алады, сайт бір жиынтыққа оларды қатар салмайды.
Қолдану (crypt.py unlock-тан кейін): python3 tools/typetag.py math ms geom"""
import re, json, glob, sys, hashlib, collections, os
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
    t = open(f, encoding='utf8').read(); m = re.search(r'QBANK\["\w+"\]=', t); o, e = json.JSONDecoder().raw_decode(t, m.end()); return t[:m.end()], o, t[e:]
def main():
    for d in sys.argv[1:]:
        fs = sorted(f for f in glob.glob(f'{D}/{d}/*.js') if re.search(r'\d\d\.js$', f)); B = [read(f) for f in fs]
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
