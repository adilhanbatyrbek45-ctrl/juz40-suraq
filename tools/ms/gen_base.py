import random, math
from fractions import Fraction as F
NAMES=['Асан','Әлия','Ерлан','Мадина','Дана','Арман','Айгерім','Нұрлан','Сәуле','Бекзат','Аружан','Ерасыл','Динара','Тимур','Жанар','Алихан','Ақбота','Ернар','Томирис','Санжар','Камила','Мирас','Аяжан','Нұрислам']
CITY=['Астана','Алматы','Шымкент','Қарағанды','Ақтөбе','Павлодар','Тараз','Өскемен','Қостанай','Атырау','Семей','Түркістан']
def fnum(x,unit=''):
    if isinstance(x,float): x=F(x).limit_denominator(10**6)
    x=F(x)
    neg=x<0; x=abs(x)
    if x.denominator==1:
        n=x.numerator; s=str(n)
        if n>=10000: s=f"{n:,}".replace(',',' ')
    else:
        d=x.denominator; t=d
        for p in (2,5):
            while t%p==0: t//=p
        if t==1:
            s=('%.6f'%float(x)).rstrip('0').rstrip('.')
            ip,fp=s.split('.') if '.' in s else (s,'')
            if int(ip)>=10000: ip=f"{int(ip):,}".replace(',',' ')
            s=ip+(','+fp if fp else '')
        else:
            s=f"{x.numerator}/{x.denominator}"
    return ('−' if neg else '')+s+(' '+unit if unit else '')
def mixed(x):
    x=F(x); w=x.numerator//x.denominator; r=x-w
    if r==0: return str(w)
    if w==0: return f"{r.numerator}/{r.denominator}"
    return f"{w} {r.numerator}/{r.denominator}"
class Skip(Exception): pass
def fr(x):
    x=F(x)
    return ('−' if x<0 else '')+(f"{abs(x.numerator)}/{x.denominator}" if x.denominator!=1 else str(abs(x.numerator)))
def cf(k,v):
    if k==1: return v
    if k==-1: return '−'+v
    return fnum(k)+v
def mk(r,l,t,q,ans,wrong,e,unit='',fmt=None,intonly=None,pos=None):
    """wrong: list of (value, note). values compared after formatting."""
    f=fmt or (lambda v: fnum(v,unit) if not isinstance(v,str) else v)
    A=f(ans); seen={A}; W=[]
    if intonly is None: intonly=isinstance(ans,int) or (isinstance(ans,F) and ans.denominator==1)
    if pos is None: pos=not isinstance(ans,str) and ans>=0
    for v,nt in wrong:
        if v is None: continue
        if not isinstance(v,str):
            if intonly and F(v).denominator!=1: continue
            if pos and v<0: continue
        s=f(v)
        if '/' in s and '/' not in A: continue
        if s in seen: continue
        seen.add(s); W.append((s,nt))
        if len(W)==3: break
    if len(W)<3: raise Skip
    opts=[(A,'')]+W
    r.shuffle(opts)
    return dict(l=l,t=t,q=q,o=[o for o,_ in opts],a=[o for o,_ in opts].index(A),n=[nt for _,nt in opts],e=e)
def pick(r,lst,k=1): return r.sample(lst,k) if k>1 else r.choice(lst)

FRONT=set('әеіөүі')
def _front(w):
    for ch in reversed(w.lower()):
        if ch in 'аоұыяу': return False
        if ch in 'әеіөүи': return True
    return False
def suf(w,kind):
    last=w[-1].lower(); fr_=_front(w)
    if kind=='abl':   # -дан/-нан/-тан
        if last in 'мнң': base='н'
        elif last in 'аәеоөұүыіияюулйрзж': base='д'
        else: base='т'
        return w+base+('ен' if fr_ else 'ан')
    if kind=='dat':   # -ға/-қа/-на
        if last in 'кпстфхцчшщбвгд': return w+('ке' if fr_ else 'қа')
        return w+('ге' if fr_ else 'ға')
    return w
