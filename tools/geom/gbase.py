"""Геометрия генераторының негізі: дәл есептеу (sympy), KaTeX пішімі, чертеждер (cairo).

Әр шаблон  f(r) -> dict(l, t, q, o=[дұрыс, қате1, қате2, қате3], n=['', түсін1, түсін2, түсін3], e, f, img?)
Дұрыс жауап әрқашан o[0]-де; build.py оның орнын әр деңгейде тең бөледі.
"""
import math, random, base64, io, re
import sympy as sp
from sympy import sqrt, Rational as Q, pi, sin, cos, tan, nsimplify

class Skip(Exception): pass

# ---------- KaTeX пішімі ----------
def L(x):
    """Дәл мәннің LaTeX жазуы: 6\\sqrt{3}, \\dfrac{5}{2}, \\dfrac{49\\pi}{4}-\\dfrac{49}{2}."""
    if isinstance(x, str): return x
    x = sp.nsimplify(x) if isinstance(x, float) else sp.sympify(x)
    if x.has(sp.pi):
        x = sp.expand(x)
        s = sp.latex(x, order='rev-lex')
    else:
        x = sp.radsimp(sp.simplify(x)) if not x.is_Rational else x
        s = sp.latex(x)
    s = s.replace('\\frac', '\\dfrac').replace('\\cdot', '\\cdot ')
    s = re.sub(r'(\d) \\sqrt', r'\1\\sqrt', s)
    s = re.sub(r'(\d) \\pi', r'\1\\pi', s)
    s = s.replace('\\sqrt{3} \\pi', '\\pi\\sqrt{3}').replace('\\sqrt{2} \\pi', '\\pi\\sqrt{2}')
    return s
def M(x): return f'${L(x)}$'
def D(x):                                            # градус: 37,5° (бөлшек болса жақшамен)
    if isinstance(x, str): return x
    x = sp.nsimplify(x)
    if x.is_Rational and x.q != 1:
        q = x.q
        while q % 2 == 0: q //= 2
        while q % 5 == 0: q //= 5
        if q == 1: return f'${dec(float(x))}^\\circ$'
        return f'$\\left({L(x)}\\right)^\\circ$'
    return f'${L(x)}^\\circ$'
def dms(d, m):                                       # 37°45′
    return f"${d}^\\circ{m:02d}'$" if m else f'${d}^\\circ$'
def dec(x):                                          # ондық бөлшек: 2,5
    s = ('%.4f' % x).rstrip('0').rstrip('.'); return s.replace('.', '{,}')
def val(x):
    try: return float(sp.N(x))
    except Exception: return None

# ---------- сұрақ құрастыру ----------
def mk(l, t, q, ans, wrong, e, f='', fmt=M, img=None, pos_only=True):
    """ans — дұрыс мән; wrong — [(мән, түсіндірме), …] (3-тен көп болса, алғашқы жарамды 3-еуі алынады)."""
    A = fmt(ans); av = val(ans) if not isinstance(ans, str) else None
    seen = {A.replace(' ', '')}; vals = [av]; W = []
    for v, nt in wrong:
        if v is None: continue
        if not isinstance(v, str):
            vv = val(v)
            if vv is None or (pos_only and vv <= 0): continue
            if any(x is not None and abs(x - vv) < 1e-9 for x in vals): continue
        else: vv = None
        s = fmt(v)
        if s.replace(' ', '') in seen: continue
        seen.add(s.replace(' ', '')); vals.append(vv); W.append((s, nt))
        if len(W) == 3: break
    if len(W) < 3: raise Skip
    it = dict(l=l, t=t, q=q, o=[A] + [w for w, _ in W], n=[''] + [nt for _, nt in W], e=e)
    if f: it['f'] = f
    if img: it['img'] = [img]
    return it

def txt(l, t, q, ans, wrong, e='', f=''):
    """Мәтіндік нұсқалар (wrong: [(мәтін, түсіндірме)])."""
    return mk(l, t, q, ans, wrong, e, f, fmt=lambda s: s)

def pick(r, *xs): return r.choice(xs)
P3 = 'ABCDEFKMNOPST'
def letters(r, k=3):
    base = r.choice(['ABC', 'MNK', 'DEF', 'PQR', 'ABC', 'KLM', 'ABC'])
    return list(base[:k])

# ---------- чертеж ----------
INK = (0x17 / 255, 0x40 / 255, 0x4E / 255)
ACC = (0, 0x99 / 255, 0x8A / 255)
SOFT = (0xE0 / 255, 1, 0xFC / 255)
class Fig:
    """Әлемдік координаталардағы сызба → PNG data URI. y жоғары қарай."""
    def __init__(s, xmin, ymin, xmax, ymax, W=640, pad=46):
        import cairocffi as cairo
        s.cairo = cairo
        sc = (W - 2 * pad) / (xmax - xmin)
        H = int((ymax - ymin) * sc + 2 * pad)
        if H > 520:                                   # тым биік болса, кішірейтеміз
            sc = (520 - 2 * pad) / (ymax - ymin); H = 520; W = int((xmax - xmin) * sc + 2 * pad)
        s.W, s.H, s.sc, s.x0, s.y1, s.pad = W, H, sc, xmin, ymax, pad
        s.surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        c = s.c = cairo.Context(s.surf)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def p(s, x, y): return (s.pad + (x - s.x0) * s.sc, s.pad + (s.y1 - y) * s.sc)
    def _stroke(s, w=3, col=INK, dash=None):
        c = s.c; c.set_source_rgb(*col); c.set_line_width(w)
        c.set_dash(dash or []); c.stroke(); c.set_dash([])
    def line(s, a, b, w=3, col=INK, dash=None):
        s.c.move_to(*s.p(*a)); s.c.line_to(*s.p(*b)); s._stroke(w, col, dash)
    def poly(s, pts, w=3, col=INK, fill=None, dash=None):
        c = s.c; c.move_to(*s.p(*pts[0]))
        for q in pts[1:]: c.line_to(*s.p(*q))
        c.close_path()
        if fill: c.set_source_rgb(*fill); c.fill_preserve()
        s._stroke(w, col, dash)
    def circle(s, ctr, R, w=3, col=INK, fill=None, dash=None):
        x, y = s.p(*ctr); s.c.new_sub_path(); s.c.arc(x, y, R * s.sc, 0, 2 * math.pi)
        if fill: s.c.set_source_rgb(*fill); s.c.fill_preserve()
        s._stroke(w, col, dash)
    def dot(s, a, rad=5, col=INK):
        x, y = s.p(*a); s.c.new_sub_path(); s.c.arc(x, y, rad, 0, 2 * math.pi); s.c.set_source_rgb(*col); s.c.fill()
    def text(s, a, t, size=26, col=INK, italic=False, dx=0, dy=0, anchor='c', bold=False):
        c = s.c; cairo = s.cairo
        c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                           cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size); xb, yb, ew, eh, _, _ = c.text_extents(t)
        x, y = s.p(*a); x += dx; y += dy
        if anchor == 'c': x -= ew / 2 + xb; y -= eh / 2 + yb
        c.move_to(x, y); c.set_source_rgb(*col); c.show_text(t)
    def label(s, a, t, toward=None, off=28, size=31):
        """Нүкте атауы: toward — сызбаның ортасы, атау одан әрі қарай жазылады."""
        if toward is None: dx, dy = 0, -off
        else:
            vx, vy = a[0] - toward[0], a[1] - toward[1]; n = math.hypot(vx, vy) or 1
            dx, dy = vx / n * off, -vy / n * off
        s.text(a, t, size=size, italic=True, dx=dx, dy=dy)
    def mid_text(s, a, b, t, side=1, off=24, size=29, col=ACC):
        """Кесіндінің ортасына ұзындығын жазу (side: ±1 — қай жағына)."""
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        vx, vy = b[0] - a[0], b[1] - a[1]; n = math.hypot(vx, vy) or 1
        nx, ny = -vy / n * side, vx / n * side
        s.text((mx, my), t, size=size, col=col, dx=nx * off, dy=-ny * off)
    def arc(s, v, a, b, rad=0.6, t=None, col=ACC, size=27, n=1, toff=None):
        """v төбесіндегі ∠(a v b) доғасы (сағат тіліне қарсы a-дан b-ға қарай кіші бұрыш)."""
        a1 = math.atan2(a[1] - v[1], a[0] - v[0]); a2 = math.atan2(b[1] - v[1], b[0] - v[0])
        d = (a2 - a1) % (2 * math.pi)
        if d > math.pi: a1, a2 = a2, a1; d = 2 * math.pi - d
        x, y = s.p(*v)
        for k in range(n):
            rr = rad * s.sc + k * 6
            s.c.new_sub_path(); s.c.arc_negative(x, y, rr, -a1, -(a1 + d))
            s._stroke(2.4, col)
        if t:
            m = a1 + d / 2; ro = (toff or rad * 1.75)
            s.text((v[0] + ro * math.cos(m), v[1] + ro * math.sin(m)), t, size=size, col=col)
    def right(s, v, a, b, k=0.35):
        ua = _u(v, a); ub = _u(v, b)
        p1 = (v[0] + ua[0] * k, v[1] + ua[1] * k); p2 = (v[0] + ub[0] * k, v[1] + ub[1] * k)
        p3 = (p1[0] + ub[0] * k, p1[1] + ub[1] * k)
        s.c.move_to(*s.p(*p1)); s.c.line_to(*s.p(*p3)); s.c.line_to(*s.p(*p2)); s._stroke(2.2, ACC)
    def tick(s, a, b, n=1, size=0.18):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; u = _u(a, b); nv = (-u[1], u[0])
        for k in range(n):
            o = (k - (n - 1) / 2) * 0.12
            cx, cy = mx + u[0] * o, my + u[1] * o
            s.line((cx - nv[0] * size, cy - nv[1] * size), (cx + nv[0] * size, cy + nv[1] * size), w=2.4, col=ACC)
    def uri(s):
        from PIL import Image
        buf = io.BytesIO(); s.surf.write_to_png(buf)
        im = Image.open(io.BytesIO(buf.getvalue())).convert('RGB').quantize(colors=24)
        out = io.BytesIO(); im.save(out, 'PNG')
        return 'data:image/png;base64,' + base64.b64encode(out.getvalue()).decode()

def _u(a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]; n = math.hypot(vx, vy) or 1; return (vx / n, vy / n)
def centroid(*pts): return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

def tri_pts(a, b, c):
    """a=BC, b=AC, c=AB қабырғалары бойынша A, B, C нүктелері (B=(0,0), C=(a,0))."""
    a, b, c = map(float, (a, b, c))
    x = (a * a + c * c - b * b) / (2 * a); y = math.sqrt(max(c * c - x * x, 1e-9))
    return (x, y), (0.0, 0.0), (a, 0.0)

def fig_triangle(A, B, C, names='ABC', sides=None, angles=None, dash=None, extra=None):
    """Үшбұрыш сызбасы. sides: {'AB': '7', …}; angles: {'A': '60°', …}."""
    pts = dict(zip(names, (A, B, C)))
    xs = [p[0] for p in pts.values()]; ys = [p[1] for p in pts.values()]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    m = span * 0.08
    f = Fig(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)
    f.poly([A, B, C], fill=SOFT)
    G = centroid(A, B, C)
    for k, v in pts.items(): f.label(v, k, toward=G)
    for k, t in (sides or {}).items():
        p, q = pts[k[0]], pts[k[1]]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        side = 1 if ((q[0] - p[0]) * (G[1] - my) - (q[1] - p[1]) * (G[0] - mx)) < 0 else -1
        f.mid_text(p, q, t, side=side, off=24)
    for k, t in (angles or {}).items():
        v = pts[k]; o = [pts[x] for x in names if x != k]
        if t == '90°': f.right(v, o[0], o[1], k=span * 0.07)
        else: f.arc(v, o[0], o[1], rad=span * 0.12, t=t, toff=span * 0.23)
    if extra: extra(f)
    return f.uri()

TEMPLATES_REG = []
def T(level, w=1):
    """Шаблонды тіркеу: @T('A') немесе @T('B', w=2) (w — салмақ, үлесі)."""
    def d(f):
        f.level, f.w = level, w; TEMPLATES_REG.append(f); return f
    return d
def rad(deg): return sp.pi * sp.Integer(deg) / 180
def SIN(d): return sp.sin(rad(d))
def COS(d): return sp.cos(rad(d))
NICE = [30, 45, 60, 90, 120, 135, 150]

# ---------- жалпы сызбалар ----------
def fig_poly(P, names, sides=None, angles=None, extra=None, diag=None, circle=None, right=None, fill=SOFT, pad_k=0.1):
    """Көпбұрыш: P — нүктелер тізімі, names — әріптер жолы; sides {'AB':'7'}; angles {'A':'60°'}; diag [('A','C'), …];
    circle (центр, R, 'O' немесе None); right — тік бұрыш белгісі қойылатын төбелер."""
    pts = dict(zip(names, P))
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    if circle:
        (cx, cy), R = circle[0], circle[1]; xs += [cx - R, cx + R]; ys += [cy - R, cy + R]
    span = max(max(xs) - min(xs), max(ys) - min(ys)); m = span * pad_k
    f = Fig(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)
    f.poly(P, fill=fill)
    for a, b in (diag or []): f.line(pts[a], pts[b], w=2.4, dash=[8, 6])
    if circle:
        f.circle(circle[0], circle[1], w=2.6, col=ACC)
        if len(circle) > 2 and circle[2]: f.dot(circle[0], 4, ACC); f.label(circle[0], circle[2], off=22, size=26)
    G = centroid(*P)
    for k, v in pts.items(): f.label(v, k, toward=G)
    for k, t in (sides or {}).items():
        p, q = pts[k[0]], pts[k[1]]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        side = 1 if ((q[0] - p[0]) * (G[1] - my) - (q[1] - p[1]) * (G[0] - mx)) < 0 else -1
        f.mid_text(p, q, t, side=side, off=24)
    i = {k: n for n, k in enumerate(names)}
    for k, t in (angles or {}).items():
        v = pts[k]; n = len(names); a = P[(i[k] - 1) % n]; b = P[(i[k] + 1) % n]
        f.arc(v, a, b, rad=span * 0.1, t=t, toff=span * 0.2)
    for k in (right or []):
        n = len(names); f.right(pts[k], P[(i[k] - 1) % n], P[(i[k] + 1) % n], k=span * 0.06)
    if extra: extra(f, pts)
    return f.uri()

def proj3(p, k=0.45, ang=35):
    """Кеңістік нүктесін (x, y, z) жазықтыққа қиғаш проекциялау: z — жоғары, y — тереңдік."""
    a = math.radians(ang); x, y, z = p
    return (x + k * y * math.cos(a), z + k * y * math.sin(a))

def _inside(p, poly):
    """p нүктесі дөңес қабықтың ішінде ме (қатаң)."""
    import itertools
    pts = sorted(set(poly))
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], q) <= 0: hi.pop()
        hi.append(q)
    h = lo[:-1] + hi[:-1]
    return all(cross(h[i], h[(i + 1) % len(h)], p) > 1e-6 for i in range(len(h)))
def auto_hidden(V, E):
    P = {k: proj3(v) for k, v in V.items()}
    hv = [k for k in P if _inside(P[k], [P[j] for j in P if j != k])]
    return [e for e in E if e[0] in hv or e[1] in hv]
def fig_solid(V, E, hidden=(), names=None, labels=None, extra=None, W=600):
    """V — 3D нүктелер {атау: (x,y,z)}, E — қырлар [(a,b)], hidden — көрінбейтін қырлар (штрихпен)."""
    P = {k: proj3(v) for k, v in V.items()}
    xs = [p[0] for p in P.values()]; ys = [p[1] for p in P.values()]
    span = max(max(xs) - min(xs), max(ys) - min(ys)); m = span * 0.1
    f = Fig(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m, W=W)
    for a, b in E:
        hid = (a, b) in hidden or (b, a) in hidden
        f.line(P[a], P[b], w=2.2 if hid else 3, dash=[8, 6] if hid else None, col=INK)
    G = centroid(*P.values())
    for k in (names or []): f.label(P[k], k, toward=G, size=28)
    for (a, b), t in (labels or {}).items():
        f.mid_text(P[a], P[b], t, side=1, off=22)
    if extra: extra(f, P)
    return f.uri()

def fig_box(a=4, b=3, c=2.5, labels=None, diag=False):
    V = {'A': (0, 0, 0), 'B': (a, 0, 0), 'C': (a, b, 0), 'D': (0, b, 0), 'A₁': (0, 0, c), 'B₁': (a, 0, c), 'C₁': (a, b, c), 'D₁': (0, b, c)}
    E = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A'), ('A₁', 'B₁'), ('B₁', 'C₁'), ('C₁', 'D₁'), ('D₁', 'A₁'), ('A', 'A₁'), ('B', 'B₁'), ('C', 'C₁'), ('D', 'D₁')]
    hid = [('C', 'D'), ('D', 'A'), ('D', 'D₁')]
    if diag: E.append(('A', 'C₁')); hid.append(('A', 'C₁'))
    return fig_solid(V, E, hid, names=list(V), labels=labels)

def fig_pyramid(n=4, a=4, h=4, labels=None, apex='S'):
    import itertools
    R = a / (2 * math.sin(math.pi / n))
    base = {}
    nm = 'ABCDEF'[:n]
    for k in range(n):
        t = -math.pi / 2 - math.pi / n + 2 * math.pi * k / n + (math.radians(28) if n == 3 else 0)
        base[nm[k]] = (R * math.cos(t), R * math.sin(t) * 1.0, 0)
    V = dict(base); V[apex] = (0, 0, h)
    E = [(nm[k], nm[(k + 1) % n]) for k in range(n)] + [(apex, x) for x in nm]
    return fig_solid(V, E, auto_hidden(V, E), names=list(V), labels=labels)

def fig_round(kind='cyl', r=2, h=4, labels=None, r2=None):
    """Цилиндр / конус / қиық конус / шар сызбасы. labels: {'r': '3', 'h': '5', 'l': '…', 'R': …}."""
    f = Fig(-r * 1.6, -r * 0.6, r * 1.6, h + r * 0.6, W=520) if kind != 'sph' else Fig(-r * 1.3, -r * 1.3, r * 1.3, r * 1.3, W=480)
    c = f.c; k = 0.32
    def ell(cy, rx, dash_back=False, fill=None):
        x, y = f.p(0, cy); c.save(); c.translate(x, y); c.scale(rx * f.sc, rx * k * f.sc)
        if dash_back:
            c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); f._stroke(2.2, INK, [8, 6])
            x, y = f.p(0, cy); c.save(); c.translate(x, y); c.scale(rx * f.sc, rx * k * f.sc); c.arc(0, 0, 1, 0, math.pi); c.restore(); f._stroke(3, INK)
        else:
            c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); f._stroke(3, INK)
    L = labels or {}
    if kind == 'cyl':
        ell(0, r, True); ell(h, r); f.line((-r, 0), (-r, h)); f.line((r, 0), (r, h))
        f.line((0, 0), (0, h), w=2, dash=[6, 6]); f.line((0, 0), (r, 0), w=2.4, col=ACC)
        if 'r' in L: f.text((r / 2, 0), L['r'], col=ACC, dy=-18, size=28)
        if 'h' in L: f.text((r, h / 2), L['h'], col=ACC, dx=26, size=28)
    elif kind in ('cone', 'frus'):
        rt = r2 if kind == 'frus' else 0
        ell(0, r, True)
        if kind == 'frus': ell(h, rt)
        f.line((-r, 0), (-rt, h)); f.line((r, 0), (rt, h))
        f.line((0, 0), (0, h), w=2, dash=[6, 6]); f.line((0, 0), (r, 0), w=2.4, col=ACC)
        if 'r' in L: f.text((r / 2, 0), L['r'], col=ACC, dy=-18, size=28)
        if 'h' in L: f.text((0, h / 2), L['h'], col=ACC, dx=-24, size=28)
        if 'l' in L: f.text(((r + rt) / 2, h / 2), L['l'], col=ACC, dx=26, size=28)
        if 'r2' in L: f.text((rt / 2, h), L['r2'], col=ACC, dy=-18, size=28)
    else:
        f.circle((0, 0), r, w=3); x, y = f.p(0, 0); c.save(); c.translate(x, y); c.scale(r * f.sc, r * k * f.sc)
        c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); f._stroke(2, INK, [8, 6])
        x, y = f.p(0, 0); c.save(); c.translate(x, y); c.scale(r * f.sc, r * k * f.sc); c.arc(0, 0, 1, 0, math.pi); c.restore(); f._stroke(2.6, INK)
        f.dot((0, 0), 4); f.line((0, 0), (r * 0.8, r * 0.6), w=2.4, col=ACC)
        if 'R' in L: f.text((r * 0.4, r * 0.3), L['R'], col=ACC, dx=-6, dy=-22, size=28)
    return f.uri()

def nz(x):
    if isinstance(x, float): return sp.nsimplify(x)
    x = sp.sympify(x)
    return x if x.has(sp.pi) else sp.radsimp(sp.nsimplify(x) if x.is_number and not x.free_symbols and x.is_algebraic else x)
def pyth(a, b): return sp.sqrt(sp.Integer(a) ** 2 + sp.Integer(b) ** 2) if isinstance(a, int) and isinstance(b, int) else sp.sqrt(nz(a) ** 2 + nz(b) ** 2)
PT = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (12, 16, 20), (15, 20, 25), (9, 40, 41), (20, 21, 29), (12, 35, 37), (10, 24, 26), (15, 36, 39), (18, 24, 30), (11, 60, 61), (16, 30, 34), (21, 28, 35), (24, 32, 40)]
HERON = [(5, 5, 6), (5, 5, 8), (13, 14, 15), (10, 13, 13), (13, 13, 24), (9, 10, 17), (13, 20, 21), (11, 13, 20), (10, 17, 21), (7, 15, 20), (15, 26, 37), (17, 25, 26), (25, 29, 36), (13, 37, 40), (4, 13, 15), (5, 29, 30), (8, 29, 35), (12, 17, 25), (20, 37, 51), (26, 28, 30), (17, 17, 16), (25, 25, 14), (29, 29, 40), (10, 10, 12), (6, 25, 29)]
def heron(a, b, c):
    p = sp.Rational(a + b + c, 2); return sp.sqrt(p * (p - a) * (p - b) * (p - c))
