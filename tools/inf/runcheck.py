"""Барлық код-сұрақтарды орындап, дұрыс жауаппен салыстыру."""
import sys, io, contextlib, signal
sys.path.insert(0, __import__('os').path.dirname(__file__))
from infio import load

def run(code, inp=None):
    buf = io.StringIO()
    def h(*a): raise TimeoutError
    signal.signal(signal.SIGALRM, h); signal.alarm(2)
    try:
        with contextlib.redirect_stdout(buf):
            exec(code, {'__name__': '__main__', 'input': lambda *a: (inp or ['0']).pop(0)})
    finally: signal.alarm(0)
    return buf.getvalue()

def norm(s): return ' '.join(s.split())

if __name__ == '__main__':
    bad = 0; tot = 0; skip = 0
    for w in [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6, 7, 8]:
        for it in load(w)['items']:
            c = it.get('code')
            if not c or 'input(' in c or 'open(' in c or 'import' in c: skip += c is not None; continue
            tot += 1
            try: out = run(c)
            except Exception as e: out = f'ERR {type(e).__name__}'
            ans = it['o'][it['a']]
            if norm(out) != norm(ans):
                # also allow options that show multi-line as ' '
                bad += 1
                print(it['id'], '|', repr(norm(out))[:60], '!=', repr(ans)[:60], '| others:', [o for o in it['o'] if norm(o) == norm(out)][:1])
    print('checked', tot, 'mismatch', bad, 'skipped', skip)
