#!/usr/bin/env python3
"""Ағылшын тілі аптасын жинау: python3 tools/eng/build.py N n01.txt [-v]  →  data/eng/nNN.js
Бастапқы .txt файл репода сақталмайды (ашық жауаптар бар). «___» — бос орын.

  T Topic | Action 10, 141-бет                    тақырып (nweeks.js-тегідей) және оқулық беті
  N сөз = түсіндірме ; сөз = …                    қате нұсқалардың түсіндірме сөздігі
  @key | Label | қазақша белгісі = элемент; элемент~жеке түсіндірме; …
  G формалар | Title | key=One/many; key=…; +=қосымша қате белгі, …
       формалар: pick neg name | row pair | count match duo   (соңындағы сан — неше рет, ең көбі 2)
  S A | Title | нұсқа~түсіндірме; нұсқа~…          жабық жиыннан таңдау
  - Сөйлем ___ … = жауап ! жарамайтын нұсқалар # неге   (деңгейі: -A=, -B=, -C= деп те жазылады)
  A Сұрақ | дұрыс | қате~түсіндірме | қате | қате # неге      қолмен (түсіндірме болмаса — N, шақ атауы не «# неге»)
  M err2,ok1,pair2,num1                           алдыңғы бос орынды сөйлемдерден туынды сұрақ (сөйлем бір рет қана қолданылады)
Дұрыс жауап қатеден 3 таңбадан артық ұзын болса, сұрақ алынып тасталады (a / an / the сияқты қысқа формалар үшін 3 таңба рұқсат).
Бір үлгі (g) аптада ең көбі 3 рет.
"""
import sys, re, json, random, os, itertools
from collections import Counter
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
week = int(sys.argv[1]); rng = random.Random(4100 + week)
P, items, errs, D = {}, [], [], {}
used = Counter(); gcap = Counter(); topic = src = None; gi = si = 0; S = None
SH = lambda a: rng.sample(list(a), len(a))
IRR = '''be was/were been|become became become|begin began begun|break broke broken|bring brought brought|build built built|buy bought bought|catch caught caught|choose chose chosen|come came come|cost cost cost|cut cut cut|do did done|draw drew drawn|drink drank drunk|drive drove driven|eat ate eaten|fall fell fallen|feel felt felt|find found found|fly flew flown|forget forgot forgotten|get got got|give gave given|go went gone|grow grew grown|have had had|hear heard heard|hide hid hidden|hit hit hit|hold held held|hurt hurt hurt|keep kept kept|know knew known|leave left left|lend lent lent|let let let|lie lay lain|lose lost lost|make made made|mean meant meant|meet met met|pay paid paid|put put put|read read read|ride rode ridden|ring rang rung|rise rose risen|run ran run|say said said|see saw seen|sell sold sold|send sent sent|set set set|shine shone shone|show showed shown|sing sang sung|sit sat sat|sleep slept slept|speak spoke spoken|spend spent spent|stand stood stood|steal stole stolen|swim swam swum|take took taken|teach taught taught|tell told told|think thought thought|throw threw thrown|understand understood understood|wake woke woken|wear wore worn|win won won|write wrote written|overcook overcooked overcooked|dig dug dug|feed fed fed|freeze froze frozen|bite bit bitten|shoot shot shot|hang hung hung|lead led led|lay laid laid|shut shut shut|bake baked baked'''
V2, V3, V1 = set(), set(), set()
for x in IRR.split('|'):
    a, b, c = x.split(); V1.add(a); V2.update(b.split('/')); V3.add(c)
W = r"(?:[a-z-]+)"
def v3(w): return w in V3 or w.endswith('ed')
TN = {
 'prs': 'Present Simple: тұрақты әдет, факт, кесте', 'prc': 'Present Continuous: дәл қазір не уақытша болып жатқан іс', 'prp': 'Present Perfect: нәтижесі қазірге байланысты іс', 'prpc': 'Present Perfect Continuous: басталып, әлі жалғасып келе жатқан іс',
 'ps': 'Past Simple: өткен шақта аяқталған іс', 'pc': 'Past Continuous: өткен шақтағы созылыңқы іс', 'pp': 'Past Perfect: өткендегі басқа істен бұрын болған іс', 'ppc': 'Past Perfect Continuous: өткендегі іске дейін созылған іс',
 'fs': 'Future Simple: will + V1', 'fc': 'Future Continuous: will be + V-ing', 'fp': 'Future Perfect: will have + V3', 'fpc': 'Future Perfect Continuous: will have been + V-ing', 'gt': 'be going to: жоспар, ниет',
 'w': 'would + V1: шартты райдың негізгі бөлігі не өткендегі әдет', 'wh': 'would have + V3: 3-типтегі шарттың негізгі бөлігі', 'prsP': 'Present Simple Passive: am/is/are + V3', 'prcP': 'Present Continuous Passive: am/is/are being + V3', 'prpP': 'Present Perfect Passive: has/have been + V3',
 'psP': 'Past Simple Passive: was/were + V3', 'pcP': 'Past Continuous Passive: was/were being + V3', 'ppP': 'Past Perfect Passive: had been + V3', 'fsP': 'Future Simple Passive: will be + V3', 'fpP': 'Future Perfect Passive: will have been + V3', 'whP': 'would have been + V3: ырықсыз етіс, 3-тип',
 'ti': 'to-infinitive: to + V1', 'ing': '-ing формасы (gerund / present participle)', 'v1': 'бастапқы түбір (bare infinitive)', 'v3': 'V3 (past participle), көмекші етістіксіз тұр', 'hv': 'having + V3 (perfect participle)', 'thv': 'to have + V3 (perfect infinitive)', 'tb': 'to be + V3 (passive infinitive)', 'tbi': 'to be + V-ing (continuous infinitive)', 'bv': 'being + V3 (passive -ing form)', 'thb': 'to have been + V3 (perfect passive infinitive)', 'thbi':'to have been + V-ing (perfect continuous infinitive)','hbv':'having been + V3 (perfect passive participle)'}
def tense(o):
    t = o.lower().replace('’', "'").replace("won't", 'will not').replace("can't", 'can not').replace("n't", ' not').replace("'ll", ' will').rstrip('.?!')
    t = re.sub(r'\b(i|you|he|she|it|we|they|not|already|just|never|ever|also|still|always|often|usually)\b', ' ', t); t = re.sub(r'\s+', ' ', t).strip()
    be = r'(?:am|is|are)'; ws = r'(?:was|were)'
    R = [(rf'{be} going to\b.*', 'gt'), (rf'{be} being ({W}).*', 'prcP'), (rf'{ws} being ({W}).*', 'pcP'), (rf'will have been ({W})ing\b.*', 'fpc'), (r'will have been .*', 'fpP'), (r'will have .*', 'fp'), (rf'will be ({W})ing\b.*', 'fc'), (r'will be .+', None), (r'will\b.*', 'fs'),
         (r'would have been .*', 'whP'), (r'would have .*', 'wh'), (r'would\b.*', 'w'), (rf'(?:has|have) been ({W})ing\b.*', 'prpc'), (rf'(?:has|have) been .+', None), (rf'had been ({W})ing\b.*', 'ppc'), (r'had been .+', None),
         (rf'(?:has|have) .+', None), (r'had .+', None), (rf'{be} ({W})ing\b.*', 'prc'), (rf'{ws} ({W})ing\b.*', 'pc'), (rf'{be} .+', None), (rf'{ws} .+', None),
         (rf'to have been ({W})ing\b.*', 'thbi'), (r'to have been .+', 'thb'), (r'to have .+', None), (rf'to be ({W})ing\b.*', 'tbi'), (r'to be .+', None), (r'to .+', 'ti'), (r'having been .+', 'hbv'), (r'having .+', 'hv'), (r'being .+', 'bv'),
         (r'do(es)? .+', 'prs'), (r'did .+', 'ps')]
    for r, k in R:
        if re.fullmatch(r, t):
            if k: return TN[k]
            w = t.split(); x = w[-1]
            for a, n, y, z in ((r'will be', 2, 'fsP', 'fs'), (r'(has|have) been', 2, 'prpP', 'prp'), (r'had been', 2, 'ppP', 'pp'), (r'(has|have)', 1, 'prp', 'prs'), (r'had', 1, 'pp', 'ps'), (be, 1, 'prsP', 'prs'), (ws, 1, 'psP', 'ps'), (r'to have', 2, 'thv', 'ti'), (r'to be', 2, 'tb', 'ti')):
                if re.match(a + r'\b', t): return TN[y if len(w) > n and v3(w[n]) else z]
    w = t.split()
    if not w or len(w) > 3: return None
    x = w[0]
    if x in ('is', 'are', 'am', 'has'): return TN['prs']
    if x in ('was', 'were', 'did'): return TN['ps']
    if x in V2: return TN['ps']
    if x in V3: return TN['v3']
    if x.endswith('ing') and x not in ('bring', 'ring', 'sing', 'thing'): return TN['ing']
    if x.endswith('ed') and x not in ('need', 'speed'): return TN['ps']
    if x in V1: return TN['v1']
    return None
DEF = {'prs': 'x prc ing pc fc', 'prc': 'prs ps ing x fc', 'ps': 'prs prp prc ing fs', 'pc': 'prs prc prp ing fc', 'prp': 'prs prc ing fc pc x', 'prpc': 'prs prc fpc fs fc', 'pp': 'prs prp prc fs fc', 'ppc': 'prs prpc prc fc fpc', 'fs': 'prp ps pp ing pc', 'fc': 'prp ps pc prs prpc',
       'fp': 'ps pp prp prs prpc ppc', 'fpc': 'ps ppc prs pc prpc fpP', 'gt': 'ps prp pc ing prpc ppc', 'w': 'fs prs prp prc fc', 'wh': 'fs prs fc prp fpc', 'prsP': 'prs prc ing prp prpc', 'psP': 'ps pc prs prp prpc', 'prpP': 'prp prs prc prpc fpc', 'fsP': 'fs fc fp prs prpc', 'prcP': 'prc prs prpc ps fpc', 'pcP': 'pc ps prs prc prpc', 'ppP': 'pp ppc prs prp fpc',
       'ti': 'ing v1 v3 prs hv', 'ing': 'ti v1 v3 prs thv', 'v1': 'ti ing v3 ps hv prc', 'v3': 'v1 ing ti prs hv', 'mP': 'prs ing v3 ti hv', 'cP': 'prs ing v3 ti hv'}
FORMS = {}
for x in IRR.split('|'):
    a, b, c = x.split(); FORMS[a] = (b.split('/')[0], c)
DBL = set('stop plan travel run swim sit get put cut win begin rob prefer hit set shut drop shop chat jog forget dig regret admit rub let step slip'.split())
def ing(v):
    h, _, r = v.partition(' '); r = ' ' + r if r else ''
    if h == 'be': return 'being' + r
    if h.endswith('ie'): return h[:-2] + 'ying' + r
    if h.endswith('e') and not h.endswith(('ee', 'oe', 'ye')): return h[:-1] + 'ing' + r
    return h + (h[-1] if h in DBL else '') + 'ing' + r
def past(v, i):
    h, _, r = v.partition(' '); r = ' ' + r if r else ''
    if h in FORMS: return FORMS[h][i] + r
    if h.endswith('e'): return h + 'd' + r
    if re.search(r'[^aeiou]y$', h): return h[:-1] + 'ied' + r
    return h + (h[-1] if h in DBL else '') + 'ed' + r
def s3(v):
    h, _, r = v.partition(' '); r = ' ' + r if r else ''
    if h == 'have': return 'has' + r
    if h == 'be': return 'is' + r
    if re.search(r'(s|sh|ch|x|o|z)$', h): return h + 'es' + r
    if re.search(r'[^aeiou]y$', h): return h[:-1] + 'ies' + r
    return h + 's' + r
def conj(v, p, c):
    be = {'1': 'am', '3': 'is'}.get(p, 'are'); ws = 'was' if p in '13' else 'were'; hv = 'has' if p == '3' else 'have'; g, v2, vv = ing(v), past(v, 0), past(v, 1)
    if v == 'be' or v.startswith('be '): v2 = ws + v[2:]
    r = {'prs': s3(v) if p == '3' else v, 'x': v if p == '3' else s3(v), 'prc': f'{be} {g}', 'prp': f'{hv} {vv}', 'prpc': f'{hv} been {g}', 'ps': v2, 'pc': f'{ws} {g}', 'pp': f'had {vv}', 'ppc': f'had been {g}',
         'fs': f'will {v}', 'fc': f'will be {g}', 'fp': f'will have {vv}', 'fpc': f'will have been {g}', 'gt': f'{be} going to {v}', 'w': f'would {v}', 'wh': f'would have {vv}',
         'prsP': f'{be} {vv}', 'prcP': f'{be} being {vv}', 'prpP': f'{hv} been {vv}', 'psP': f'{ws} {vv}', 'pcP': f'{ws} being {vv}', 'ppP': f'had been {vv}', 'fsP': f'will be {vv}', 'fpP': f'will have been {vv}', 'whP': f'would have been {vv}',
         'ti': f'to {v}', 'ing': g, 'v1': v, 'v3': vv, 'hv': f'having {vv}', 'thv': f'to have {vv}', 'tb': f'to be {vv}', 'tbi': f'to be {g}', 'bv': f'being {vv}', 'thb': f'to have been {vv}', 'thbi': f'to have been {g}', 'hbv': f'having been {vv}',
         'nprs': f"{'doesn' if p == '3' else 'don'}'t {v}", 'nps': f"didn't {v}", 'nprp': f"{hv}n't {vv}", 'npc': f"{ws}n't {g}", 'nprc': f"{be}n't {g}" if p != '1' else f'am not {g}', 'npp': f"hadn't {vv}", 'nfs': f"won't {v}", 'mP': f'must be {vv}', 'cP': f'can be {vv}'}
    n = {'x': 'бастауышпен жекеше / көпше түрде қиыспайды', 'mP': 'must be + V3: міндет, ырықсыз етіс', 'cP': 'can be + V3: мүмкіндік, ырықсыз етіс'}.get(c) or TN[c[1:] if c in ('nprs', 'nps', 'nprp', 'npc', 'nprc', 'npp', 'nfs') else c]
    return r[c], n
def note(o, inline=None, why=None):
    if inline: return f'{o} — {inline}'
    n = D.get(o) or D.get(o.lower()) or tense(o)
    if not n:
        z = o.lower()
        if re.fullmatch(r"[a-z]+(e?s)", z) and VERB: n = TN['prs']
        elif re.fullmatch(r'[a-z]+', z) and VERB: n = TN['v1']
    if not n and why: n = 'келмейді: ' + why
    if not n: raise ValueError(f'түсіндірме жоқ: «{o}»')
    return f'{o} — {n}'
VERB = False
def q_(s): return s
def desc(k, w): return f'{w} — {P[k]["own"].get(w) or P[k]["desc"]}'
def take(k, n, bad=()):
    pool = [w for w in SH(P[k]['w']) if w not in bad]
    if len(pool) < n: raise IndexError(f'{k}: элемент аз ({len(pool)}<{n})')
    pool.sort(key=lambda w: used[w]); return rng.sample(pool[:max(n, min(len(pool), n + 3))], n)
def add(lv, q, cor, wr, g=None, e=None, strict=True):
    o = [w for w, _ in wr]
    if len(wr) != 3 or len(set(o + [cor])) != 4: raise ValueError('нұсқалар')
    if strict and len(cor) > max(map(len, o)): raise OverflowError('ұзын')
    if any(i['q'] == q and i['o'][0] == cor for i in items): raise ValueError('қайталау')
    if g and gcap[g] >= 3: raise RuntimeError(f'үлгі > 3: {g}')
    it = {'l': lv, 't': topic, 'q': q, 'o': [cor] + o, 'a': 0, 'n': [''] + [x for _, x in wr], 's': src}
    if e: it['e'] = e
    if g: it['g'] = g; gcap[g] += 1
    items.append(it)
def low(s):
    w = s.split(); return s if s[:2].isupper() or len(w) > 1 and w[1][:1].isupper() or w[0].startswith('Type') or w[0][:1] in '“' else s[0].lower() + s[1:]
def sent(G): return any(w.count(' ') > 2 and w[-1] in '.!?' for k in G for w in P[k]['w'])
def form(f, title, G, tgt, gid, X):
    keys = list(G); oth = [k for k in keys if k != tgt]; one, many = G[tgt]; lab = lambda k: P[k]['lab']; SN = sent(G)
    mark = lambda ws: used.update(ws)
    if f == 'pick':
        c = take(tgt, 1)[0]; ks = SH([oth[i % len(oth)] for i in range(3)]); ws = []
        for k in ks: ws.append((take(k, 1, [w for w, _ in ws])[0], k))
        add('A', one, c, [(w, desc(k, w)) for w, k in ws], gid, desc(tgt, c)); mark([c] + [w for w, _ in ws])
    elif f == 'neg':
        k = rng.choice(oth); c = take(k, 1)[0]; ws = take(tgt, 3)
        add('A', f'NOT {low(many)}', c, [(w, desc(tgt, w)) for w in ws], gid, desc(k, c)); mark([c] + ws)
    elif f == 'name':
        c = take(tgt, 1)[0]; ks = (SH([lab(k) for k in oth]) + SH(X))[:3]
        if len(ks) < 3: raise ValueError('name үшін 4 белгі керек')
        nk = {lab(k): P[k]['desc'] for k in oth}
        add('A', f'{title}: {c}', lab(tgt), [(k, f'{k} — {nk[k]}' if k in nk else note(k)) for k in ks], gid, desc(tgt, c)); mark([c])
    elif f == 'row':
        if SN: raise ValueError('row: сөйлемге болмайды')
        c = take(tgt, 3); wr = []; seen = list(c)
        for i in range(3):
            k = oth[i % len(oth)]; x = take(k, 1, seen)[0]; seen.append(x); y = take(tgt, 2, c); wr.append((', '.join(SH(y + [x])), desc(k, x))); mark(y + [x])
        add('B', f'Only {low(many)}', ', '.join(c), wr, gid, '; '.join(desc(tgt, w) for w in c[:1])); mark(c)
    elif f == 'pair':
        c = take(tgt, 1)[0]; wr = []; seen = [c]
        for i in range(3):
            k = SH(keys)[0]; w = take(k, 1, seen)[0]; seen.append(w); b = rng.choice([z for z in keys if z != k]); wr.append((f'{w} — {lab(b)}', desc(k, w)))
        add('B', f'{title}: the correct pair', f'{c} — {lab(tgt)}', wr, gid, desc(tgt, c)); mark(seen)
    elif f == 'count':
        if SN: raise ValueError('count: сөйлемге болмайды')
        n = rng.choice([2, 3, 4]); t = take(tgt, n); o = []
        for i in range(7 - n): o.append(take(oth[i % len(oth)], 1, o)[0])
        nums = SH([x for x in (n - 1, n + 1, n + 2, n - 2, n + 3) if 0 < x < 7])[:3]
        add('C', f'The number of {low(many)}: {", ".join(SH(t + o))}', str(n), [(str(x), f'{x} — дұрысы {n}: {", ".join(t)}') for x in nums], gid, f'{", ".join(t)} — {P[tgt]["desc"]}'); mark(t + o)
    elif f == 'duo':
        t = take(tgt, 2); o = []
        for i in range(2): o.append(take(oth[i % len(oth)], 1, o)[0])
        al = SH(t + o); c = tuple(sorted(al.index(x) + 1 for x in t)); W4 = [p for p in SH(list(itertools.combinations(range(1, 5), 2))) if p != c][:3]; wr = []
        inv = {al.index(x) + 1: x for x in o}; ok = {w: oth[i % len(oth)] for i, w in enumerate(o)}
        for p in W4:
            b = next(i for i in p if i in inv); wr.append((', '.join(map(str, p)), f'{b}-нөмір сай емес: {desc(ok[inv[b]], inv[b])}'))
        add('C', f'{many[0].upper() + many[1:]}: ' + ' '.join(f'{i}) {w}' + ('' if w[-1] in '.!?' else ';') for i, w in enumerate(al, 1)).rstrip(';'), ', '.join(map(str, c)), wr, gid, desc(tgt, t[0])); mark(t + o)
    elif f == 'match':
        ks = SH(keys)[:3]
        if len(ks) < 3: raise ValueError('match үшін 3 топ керек')
        ws = [take(k, 1)[0] for k in ks]; L = SH(ks); ab = 'ABC'; c = tuple(ab[L.index(k)] for k in ks)
        fm = lambda p: ', '.join(f'{i+1}{x}' for i, x in enumerate(p)); wr = []
        for p in [p for p in SH(list(itertools.permutations(ab))) if p != c][:3]:
            i = next(i for i in range(3) if p[i] != c[i]); wr.append((fm(p), desc(ks[i], ws[i])))
        add('C', f'{title}. Match: ' + ' '.join(f'{i+1}) {w}' + ('' if w[-1] in '.!?' else ';') for i, w in enumerate(ws)).rstrip(';') + ('' if ws[-1][-1] in '.!?' else '.') + ' ' + '; '.join(f'{ab[i]}) {lab(k)}' for i, k in enumerate(L)), fm(c), wr, gid, '; '.join(f'{i+1}{c[i]}' for i in range(3))); mark(ws)
    else: raise ValueError('форма: ' + f)
BASE = []; mi = 0
def pool_(q, c, wr, why, ttl=False):
    if q.count('___') == 1 and not re.search(r'[“”]', q):
        s = q.split(': ', 1)[1] if ttl and ': ' in q.split('___')[0] else q
        s = re.sub(r'\s*\([^)]*\)', '', s).strip()
        if s[0].isupper() or s.startswith('___'): BASE.append((s, c, wr, why))
def fill(s, w):
    x = s.replace(' ___', '___').replace('___', w if w in '—' else ' ' + w, 1) if w == '—' else s.replace('___', w)
    x = x.replace('—', '') if w == '—' else x
    x = re.sub(r' +([.,?!;:])', r'\1', re.sub(r'\s+', ' ', x)).strip(); return x[0].upper() + x[1:]
def auto():
    global mi
    mi += 1; n = 0
    while len(BASE) >= 2 and n < 12:
        f = ('pair', 'err', 'num', 'ok')[n % 4]; n += 1
        if len(BASE) >= (2 if f == 'pair' else 4): derive(f + '1')
    BASE.clear()
def derive(spec):
    B = SH(BASE); k = 0
    for f in spec.split(','):
        f = f.strip(); cnt = int(f[-1]); f = f[:-1]; need = {'err': 4, 'ok': 4, 'pair': 2, 'num': 4}[f]
        for _ in range(cnt):
            if k + need > len(B): break
            z = B[k:k + need]; k += need
            for x in z: BASE.remove(x)
            g = f'm{mi}{f}'; r = lambda w: (w + ': ') if w else ''
            if f == 'err':
                z.sort(key=lambda x: len(x[0])); m = z.pop(rng.choice([0, 1, 2])); w, n = rng.choice(m[2])
                add('B', 'Sentence with a mistake', fill(m[0], w), [(fill(s, c), f'дұрыс: {c}' + (f' — {y}' if y else '')) for s, c, _, y in z], g, f'{m[1]} керек. {n}', strict=False)
            elif f == 'ok':
                z.sort(key=lambda x: len(x[0])); m = z.pop(rng.choice([0, 1, 2])); wr = []
                for s, c, W_, y in z: w, n = rng.choice(W_); wr.append((fill(s, w), f'{c} керек. {n}'))
                add('B', 'Correct sentence', fill(m[0], m[1]), wr, g, m[3] or None, strict=False)
            elif f == 'pair':
                (s1, c1, w1, y1), (s2, c2, w2, y2) = z; (a, na), (b, nb) = max(SH(w1), key=lambda x: len(x[0])), max(SH(w2), key=lambda x: len(x[0]))
                add('C', f'Fill in both gaps: 1) {s1} 2) {s2}', f'{c1} / {c2}', [(f'{a} / {c2}', na), (f'{c1} / {b}', nb), (f'{a} / {b}', na)], g, '; '.join(x for x in (y1, y2) if x) or None, strict=False)
            else:
                n = rng.choice([1, 2, 3]); L = []; bad = []
                for i, (s, c, W_, y) in enumerate(z):
                    if i < n: L.append((fill(s, c), None))
                    else: w, nn = rng.choice(W_); L.append((fill(s, w), f'{c} керек ({nn})'))
                L = SH(L); ex = '; '.join(f'{i}-сөйлемде {y}' for i, (_, y) in enumerate(L, 1) if y)
                add('C', 'The number of correct sentences: ' + ' '.join(f'{i}) {s}' for i, (s, _) in enumerate(L, 1)), str(n), [(str(x), f'{x} — дұрыс сөйлем саны {n}: {ex}') for x in (1, 2, 3, 4) if x != n], g, ex)
for ln, l in enumerate(open(sys.argv[2], encoding='utf8'), 1):
    l = l.strip()
    if not l or l[0] == '%': continue
    try:
        if l.startswith('T '): auto(); topic, src = [x.strip() for x in l[2:].split('|')]; VERB = False
        elif l == 'VERBS': VERB = True
        elif l.startswith('N '):
            for x in l[2:].split(' ; '):
                if x.strip(): k, v = x.split('=', 1); D[k.strip()] = v.strip()
        elif l[0] == '@':
            h, b = l[1:].rsplit(' = ', 1); k, lab, d = [x.strip() for x in h.split('|')]; ws, own = [], {}
            for x in b.split(';'):
                w, _, n = x.strip().partition('~'); w = w.strip()
                if not w: continue
                ws.append(w)
                if n: own[w] = n.strip()
            if len(set(ws)) != len(ws): errs.append(f'{ln}: қайталанған элемент')
            P[k] = {'lab': lab, 'desc': d, 'w': ws, 'own': own}; D.setdefault(lab, d)
        elif l.startswith('G '):
            fs, title, ks = [x.strip() for x in l[2:].split('|')]; gi += 1; G = {}; X = []
            for x in ks.split(';'):
                x = x.strip()
                if x.startswith('+='): X = [y.strip() for y in x[2:].split(',')]; continue
                k, v = x.split('=', 1); a, _, b = v.partition('/'); G[k.strip()] = (a.strip(), b.strip())
            for w, c in Counter(w for k in G for w in P[k]['w']).items():
                if c > 1: errs.append(f'{ln}: «{w}» екі топта')
            ask = [k for k in G if G[k][0]]
            for fi, f in enumerate(fs.split(',')):
                f = f.strip(); cnt = 2
                if f[-1].isdigit(): cnt = int(f[-1]); f = f[:-1]
                st = SH(ask); done = tr = 0; last = None
                while done < cnt and tr < 300:
                    tgt = st[(done + fi + tr // 40) % len(st)]; tr += 1
                    try: form(f, title, G, tgt, f'{gi}{f}', X); done += 1
                    except (OverflowError, ValueError, IndexError) as e:
                        last = e
                        if 'керек' in str(e) or 'болмайды' in str(e) or 'жоқ' in str(e): break
                if done < cnt: errs.append(f'{ln}: {title}/{f}: {done}/{cnt} {last!r}')
        elif re.match(r'V[ABC]', l):
            b, _, why = l[2:].partition(' # '); p_, v, q, cs = [x.strip() for x in b.split('|')]; cs = cs.split()
            if len(cs) == 1: cs += DEF[cs[0]].split()
            F0 = conj(v, p_, cs[0]); alt = SH(list(itertools.combinations(cs[1:], 3))); alt.sort(key=lambda z: gcap[f'v{cs[0]}-' + '-'.join(sorted(z))]); F_ = None
            alt.sort(key=lambda z: (gcap[f'v{cs[0]}-' + '-'.join(sorted(z))] >= 3, max(len(conj(v, p_, c)[0]) for c in z) < len(F0[0]) - 3, max(len(conj(v, p_, c)[0]) for c in z) < len(F0[0])))
            for z in alt:
                x = [F0] + [conj(v, p_, c) for c in z]
                if len({y[0] for y in x}) == 4: F_ = x; cs = [cs[0], *z]; break
            if not F_: raise ValueError('V: формалар қайталанады')
            why = why.strip(); c, cn = F_[0]; wr = [(o, f'{o} — {n}') for o, n in F_[1:]]
            add(l[1], f'Correct form of “{v}”: {q}', c, wr, f'v{cs[0]}-' + '-'.join(sorted(cs[1:])), f'{c} — {cn}' + (f'. {why}' if why else ''), strict=False); pool_(q, c, wr, why or cn)
        elif l.startswith('S '):
            lv, title, os_ = [x.strip() for x in l[2:].split('|')]; si += 1; S = (lv, title, {}, si)
            for x in os_.split(';'):
                if x.strip():
                    a, _, n = x.strip().partition('~'); a = a.strip(); n = n.strip() or D.get(a) or tense(a)
                    if not n: raise ValueError(f'жиында түсіндірме жоқ: {a}')
                    S[2][a] = n
        elif re.match(r'-[ABC]? ', l):
            lv = l[1] if l[1] in 'ABC' else S[0]; b = l.split(' ', 1)[1]; b, _, why = b.partition(' # '); q, c = [x.strip() for x in b.rsplit(' = ', 1)]; c, _, ex = c.partition(' ! '); c = c.strip()
            ex = {x.strip() for x in ex.split(',')} if ex else set()
            if c not in S[2]:
                m_ = {o.lower(): o for o in S[2]}; c = m_.get(c.lower(), c)
            if c not in S[2]: raise ValueError(f'жауап жиында жоқ: {c}')
            pool = [o for o in S[2] if o != c and o not in ex]
            if len(pool) < 3: raise ValueError('3 қате нұсқа жетпейді')
            z = SH(pool)[:3]
            if len(c) > max(map(len, z)):      # мүмкіндігінше ұзындығын теңестіру
                lg = max(pool, key=len)
                if lg not in z: z[0] = lg
            add(lv, (S[1] + ': ' if S[1] else '') + q, c, [(o, f'{o} — {S[2][o] or D.get(o) or tense(o)}') for o in z], f's{S[3]}{c}', why or f'{c} — {S[2][c] or D.get(c) or tense(c)}', strict=False); pool_(q, c, items[-1]['n'][1:] and [(o, items[-1]['n'][i + 1]) for i, o in enumerate(items[-1]['o'][1:])], why or f'{c} — {S[2][c]}')
        elif l.startswith('M '):
            mi += 1; derive(l[2:])
        elif l[0] in 'ABC' and l[1] == ' ':
            b, _, why = l[2:].partition(' # '); p = [x.strip() for x in b.split(' | ')]
            if len(p) != 5: raise ValueError(f'бөлік саны {len(p)}')
            wr = [(x.split('~', 1)[0].strip(), note(x.split('~', 1)[0].strip(), x.split('~', 1)[1].strip() if '~' in x else None, why.strip())) for x in p[2:]]
            if '~' in p[1]: raise ValueError('дұрыс жауапта ~')
            add(l[0], p[0], p[1], wr, e=why.strip() or None, strict=False); pool_(p[0], p[1], wr, why.strip(), True)
        else: errs.append(f'{ln}: танылмаған жол {l[:50]}')
    except Exception as e: errs.append(f'{ln}: {e!r} — {l[:90]}')
auto(); out = []
DROP = [i for i in items if len(i['o'][0]) - max(map(len, i['o'][1:])) > 3]; items = [i for i in items if i not in DROP]
if DROP: print('  ұзын болғаны үшін алынды:', len(DROP), [i['o'][0][:28] for i in DROP][:12])
for it in items:
    it['q'] = re.sub(r'… *\.(?=\s|$)', '…', re.sub(r'… +([.,?!;:])', r'…\1', re.sub(r'_{3,}', '…', it['q'])))
    if it['q'].count('…') == 0 and '___' in it['q']: errs.append('бос орын')
for lv in 'ABC':
    L = [i for i in items if i['l'] == lv]; pos = [i % 4 for i in range(len(L))]; rng.shuffle(pos)
    for k, (it, p) in enumerate(zip(L, pos), 1):
        if all(re.fullmatch(r'\d+', x) for x in it['o']): z = sorted(zip(it['o'], it['n']), key=lambda x: int(x[0])); it['a'] = [x[1] for x in z].index('')
        else: z = SH(list(zip(it['o'][1:], it['n'][1:]))); z.insert(p, (it['o'][0], '')); it['a'] = p
        it['o'] = [x[0] for x in z]; it['n'] = [x[1] for x in z]; out.append({'id': f'N{week:02d}-{lv}-{k:03d}', **it})
c = Counter(i['l'] for i in out); tc = Counter(i['t'] for i in out)
for x in errs: print('ҚАТЕ:', x)
LONG = [i for i in out if len(i['o'][i['a']]) > max(len(o) for j, o in enumerate(i['o']) if j != i['a'])]
lng = sum(len(i['o'][i['a']]) > max(len(o) for j, o in enumerate(i['o']) if j != i['a']) for i in out)
print(week, len(out), dict(c), 'жауап орны', dict(sorted(Counter(i['a'] for i in out).items())), 'қолмен:', sum('g' not in i for i in out), 'дұрысы ұзын:', f'{100*lng//max(1,len(out))}%', dict(tc))
if '-l' in sys.argv:
    for i in LONG: print(i['id'], i['q'][-70:], '||', i['o'][i['a']], '||', ' | '.join(o for j, o in enumerate(i['o']) if j != i['a']))
if '-v' in sys.argv:
    for i in out: print(i['id'], i['q'], '||', ' | '.join(('*' if j == i['a'] else '') + o for j, o in enumerate(i['o'])), '##', ' | '.join(x for x in i['n'] if x), '=>', i.get('e', ''))
if errs: sys.exit(1)
json.dump({'week': week, 'items': out}, open('/tmp/n_last.json', 'w'), ensure_ascii=False)
f = os.path.join(root, 'data', 'eng', f'n{week:02d}.js')
open(f, 'w', encoding='utf8').write(f'window.QBANK=window.QBANK||{{}};QBANK["n{week}"]=' + json.dumps({'week': week, 'items': out}, ensure_ascii=False, separators=(',', ':')) + ';\n')
wp = os.path.join(root, 'data', 'eng', 'nweeks.js'); WK = json.loads(open(wp, encoding='utf8').read().split('=', 1)[1].rstrip().rstrip(';'))
for w in WK:
    if w['n'] == week:
        w['cnt'] = {k: c[k] for k in 'ABC'}; w.pop('soon', None)
        bad = set(tc) - set(w['topics']); mis = [t for t in w['topics'] if not tc[t]]
        if bad or mis: print('ТАҚЫРЫП:', bad, 'сұрақсыз:', mis)
open(wp, 'w', encoding='utf8').write('window.NWEEKS=' + json.dumps(WK, ensure_ascii=False) + ';\n')
