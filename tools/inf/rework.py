"""Бір шаблонмен қайталанған сұрақтарды әртүрлі жаңа сұрақтармен ауыстыру.

  python3 tools/inf/rework.py 5 6 …     # апталар
Әр «қаңқа» (сандар/жолдар/бір әріпті айнымалылар алынып тасталған мәтін) аптада ең көбі 2 рет қалады.
Артығы — сол деңгей мен тақырыптағы жаңа сұрақпен ауыстырылады (pygen / tgen генераторлары).
"""
import sys, os, re, random, collections
sys.path.insert(0, os.path.dirname(__file__))
from infio import load, save
import pygen
try:
    import tgen
except ImportError:
    tgen = None

def sk(s):
    s = re.sub(r'\d+([.,]\d+)?', '#', s)
    s = re.sub(r'"[^"]*"|\'[^\']*\'|«[^»]*»', 'S', s)
    s = re.sub(r'\b[A-Za-z]\b', 'v', s)
    return re.sub(r'\s+', ' ', s).strip()

def key(it):
    return sk(it['q'] + ('|' + sk(it['code']) if it.get('code') else ''))

def make(topic, level, rng):
    r = pygen.make(topic)
    if r and r.get('qtext'):
        d = dict(q=r['q'], o=r['o'], n=r['n'], e=r['e'])
        if r.get('code'): d['code'] = r['code']
        return d
    if r:
        q = 'Программа не шығарады?'
        return dict(q=q, code=r['code'], o=r['o'], n=r['n'], e=r['e'])
    if tgen:
        r = tgen.make(topic, level)
        if r: return r
    return None

def rework(w, keep=2):
    rng = random.Random(1000 + w)
    pygen.R.seed(2000 + w)
    if tgen: tgen.R.seed(3000 + w)
    bank = load(w); items = bank['items']
    groups = collections.defaultdict(list)
    for i, it in enumerate(items): groups[key(it)].append(i)
    drop = []
    for k, idx in groups.items():
        if len(idx) > keep:
            # keep one per level where possible
            seen, kept = set(), []
            for i in idx:
                if items[i]['l'] not in seen and len(kept) < keep: kept.append(i); seen.add(items[i]['l'])
            for i in idx:
                if i not in kept and len(kept) < keep: kept.append(i)
            drop += [i for i in idx if i not in kept]
    cnt = collections.Counter(key(it) for it in items)
    for i in drop: cnt[key(items[i])] -= 1
    done, failed = 0, collections.Counter()
    for i in sorted(drop):
        old = items[i]
        new = None
        for _ in range(60):
            cand = make(old['t'], old['l'], rng)
            if not cand: break
            kk = sk(cand['q'] + ('|' + sk(cand['code']) if cand.get('code') else ''))
            if cnt[kk] < keep:
                new = cand; cnt[kk] += 1; break
        if not new:
            failed[old['t']] += 1; cnt[key(old)] += 1; continue
        # shuffle options, keep notes aligned
        order = list(range(4)); rng.shuffle(order)
        o = [new['o'][j] for j in order]; n = [new.get('n', [''] * 4)[j] for j in order]
        it = dict(id=old['id'], l=old['l'], t=old['t'], q=new['q'], o=o, a=order.index(0))
        if new.get('code'): it['code'] = new['code']
        if any(n): it['n'] = n
        if new.get('e'): it['e'] = new['e']
        items[i] = it; done += 1
    save(w, bank)
    left = sum(len(v) - keep for v in collections.Counter(key(x) for x in items).values() if False)
    big = [v for v in collections.Counter(key(x) for x in items).values() if v > keep]
    print(f'W{w}: dropped {len(drop)}, replaced {done}, failed {dict(failed)}, groups>2 left {len(big)}')

if __name__ == '__main__':
    for a in sys.argv[1:]:
        rework(int(a))
