# -*- coding: utf-8 -*-
"""Analizador geometrico de los SVG Nebula (salida dvisvgm --no-fonts=0).

Modelo:
  - <defs> contiene <g id="glyph-K-N"><path d="..."/></g>  -> forma del glifo en px, y-abajo,
    con el origen en la linea base.
  - El cuerpo contiene:
      * <path ...> geometria (trazo y/o relleno), opcionalmente con transform=matrix(...)
      * <g fill="..."> <use xlink:href="#glyph-K-N" x=".." y=".."/> ... </g>  -> una tirada de texto
  - Se respeta el orden del documento (modelo del pintor) para saber si un trazo queda
    tapado por un relleno opaco colocado detras del texto.
"""
import re, math

NUM = r'[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?'
_num_re = re.compile(NUM)


# ---------------------------------------------------------------- path parsing
def parse_path(d):
    """Devuelve lista de subtrazados; cada uno es lista de puntos (x,y) ya aplanados."""
    toks = re.findall(r'[MmLlHhVvCcSsQqTtAaZz]|' + NUM, d)
    subs, cur = [], []
    i = 0
    x = y = 0.0
    sx = sy = 0.0
    cmd = None
    prev_ctrl = None
    def num():
        nonlocal i
        v = float(toks[i]); i += 1; return v
    while i < len(toks):
        t = toks[i]
        if re.match(r'^[A-Za-z]$', t):
            cmd = t; i += 1
            if cmd in 'Zz':
                if cur:
                    cur.append((sx, sy)); subs.append(cur); cur = []
                x, y = sx, sy
                continue
        if cmd is None:
            i += 1; continue
        rel = cmd.islower()
        c = cmd.upper()
        try:
            if c == 'M':
                nx, ny = num(), num()
                if rel: nx, ny = x + nx, y + ny
                if cur: subs.append(cur)
                cur = [(nx, ny)]
                x, y = nx, ny; sx, sy = nx, ny
                cmd = 'l' if rel else 'L'
                prev_ctrl = None
            elif c == 'L':
                nx, ny = num(), num()
                if rel: nx, ny = x + nx, y + ny
                cur.append((nx, ny)); x, y = nx, ny; prev_ctrl = None
            elif c == 'H':
                nx = num()
                if rel: nx = x + nx
                cur.append((nx, y)); x = nx; prev_ctrl = None
            elif c == 'V':
                ny = num()
                if rel: ny = y + ny
                cur.append((x, ny)); y = ny; prev_ctrl = None
            elif c == 'C':
                x1, y1, x2, y2, nx, ny = (num() for _ in range(6))
                if rel:
                    x1, y1, x2, y2, nx, ny = x+x1, y+y1, x+x2, y+y2, x+nx, y+ny
                cur.extend(_bez(x, y, x1, y1, x2, y2, nx, ny))
                prev_ctrl = (x2, y2); x, y = nx, ny
            elif c == 'S':
                x2, y2, nx, ny = (num() for _ in range(4))
                if rel: x2, y2, nx, ny = x+x2, y+y2, x+nx, y+ny
                if prev_ctrl: x1, y1 = 2*x - prev_ctrl[0], 2*y - prev_ctrl[1]
                else: x1, y1 = x, y
                cur.extend(_bez(x, y, x1, y1, x2, y2, nx, ny))
                prev_ctrl = (x2, y2); x, y = nx, ny
            elif c == 'Q':
                x1, y1, nx, ny = (num() for _ in range(4))
                if rel: x1, y1, nx, ny = x+x1, y+y1, x+nx, y+ny
                cur.extend(_bez(x, y, x+2/3*(x1-x), y+2/3*(y1-y),
                                nx+2/3*(x1-nx), ny+2/3*(y1-ny), nx, ny))
                prev_ctrl = (x1, y1); x, y = nx, ny
            elif c == 'T':
                nx, ny = num(), num()
                if rel: nx, ny = x+nx, y+ny
                if prev_ctrl: x1, y1 = 2*x-prev_ctrl[0], 2*y-prev_ctrl[1]
                else: x1, y1 = x, y
                cur.extend(_bez(x, y, x+2/3*(x1-x), y+2/3*(y1-y),
                                nx+2/3*(x1-nx), ny+2/3*(y1-ny), nx, ny))
                prev_ctrl = (x1, y1); x, y = nx, ny
            elif c == 'A':
                r1, r2, rot, laf, sf, nx, ny = (num() for _ in range(7))
                if rel: nx, ny = x+nx, y+ny
                cur.extend(_arc(x, y, r1, r2, rot, laf, sf, nx, ny))
                x, y = nx, ny; prev_ctrl = None
            else:
                i += 1
        except (IndexError, ValueError):
            break
    if cur: subs.append(cur)
    return [s for s in subs if len(s) >= 1]


def _bez(x0, y0, x1, y1, x2, y2, x3, y3, n=10):
    pts = []
    for k in range(1, n + 1):
        t = k / n; u = 1 - t
        pts.append((u*u*u*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t*t*t*x3,
                    u*u*u*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t*t*t*y3))
    return pts


def _arc(x0, y0, rx, ry, rot, laf, sf, x1, y1, n=16):
    if rx == 0 or ry == 0:
        return [(x1, y1)]
    ph = math.radians(rot)
    cosp, sinp = math.cos(ph), math.sin(ph)
    dx2, dy2 = (x0 - x1) / 2.0, (y0 - y1) / 2.0
    x1p = cosp * dx2 + sinp * dy2
    y1p = -sinp * dx2 + cosp * dy2
    rx, ry = abs(rx), abs(ry)
    lam = x1p**2 / rx**2 + y1p**2 / ry**2
    if lam > 1:
        s = math.sqrt(lam); rx *= s; ry *= s
    num = rx**2 * ry**2 - rx**2 * y1p**2 - ry**2 * x1p**2
    den = rx**2 * y1p**2 + ry**2 * x1p**2
    co = math.sqrt(max(0.0, num / den)) if den else 0.0
    if laf == sf: co = -co
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx = cosp * cxp - sinp * cyp + (x0 + x1) / 2
    cy = sinp * cxp + cosp * cyp + (y0 + y1) / 2
    def ang(ux, uy, vx, vy):
        d = (ux*vx + uy*vy) / (math.hypot(ux, uy) * math.hypot(vx, vy) + 1e-12)
        a = math.acos(max(-1, min(1, d)))
        return -a if ux*vy - uy*vx < 0 else a
    th1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dth = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not sf and dth > 0: dth -= 2 * math.pi
    elif sf and dth < 0: dth += 2 * math.pi
    pts = []
    for k in range(1, n + 1):
        th = th1 + dth * k / n
        pts.append((cx + rx * math.cos(th) * cosp - ry * math.sin(th) * sinp,
                    cy + rx * math.cos(th) * sinp + ry * math.sin(th) * cosp))
    return pts


# ---------------------------------------------------------------- transforms
def parse_transform(s):
    """Compone transformaciones en una matriz (a,b,c,d,e,f)."""
    m = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    if not s: return m
    for name, args in re.findall(r'(matrix|translate|scale|rotate)\s*\(([^)]*)\)', s):
        v = [float(z) for z in _num_re.findall(args)]
        if name == 'matrix' and len(v) >= 6: t = tuple(v[:6])
        elif name == 'translate': t = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == 'scale':
            sx = v[0]; sy = v[1] if len(v) > 1 else v[0]; t = (sx, 0, 0, sy, 0, 0)
        elif name == 'rotate':
            a = math.radians(v[0]); t = (math.cos(a), math.sin(a), -math.sin(a), math.cos(a), 0, 0)
        else: continue
        m = _mul(m, t)
    return m


def _mul(m, n):
    a1, b1, c1, d1, e1, f1 = m
    a2, b2, c2, d2, e2, f2 = n
    return (a1*a2 + c1*b2, b1*a2 + d1*b2,
            a1*c2 + c1*d2, b1*c2 + d1*d2,
            a1*e2 + c1*f2 + e1, b1*e2 + d1*f2 + f1)


def apply(m, p):
    a, b, c, d, e, f = m
    return (a*p[0] + c*p[1] + e, b*p[0] + d*p[1] + f)


def scale_of(m):
    a, b, c, d = m[0], m[1], m[2], m[3]
    return math.sqrt(abs(a*d - b*c)) or 1.0


# ---------------------------------------------------------------- bbox helpers
def bbox_of(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return [min(xs), min(ys), max(xs), max(ys)]


def bb_union(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


def bb_inter_area(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return w * h if (w > 0 and h > 0) else 0.0


def bb_area(a):
    return max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])


def bb_deflate(a, fx, fy=None):
    fy = fx if fy is None else fy
    w, h = a[2] - a[0], a[3] - a[1]
    return [a[0] + w*fx, a[1] + h*fy, a[2] - w*fx, a[3] - h*fy]


def bb_contains(outer, inner, tol=0.5):
    return (outer[0] - tol <= inner[0] and outer[1] - tol <= inner[1]
            and outer[2] + tol >= inner[2] and outer[3] + tol >= inner[3])


def seg_hits_rect(p, q, r):
    """Interseccion segmento-rectangulo (incluye segmento interior)."""
    x0, y0 = p; x1, y1 = q
    if (r[0] <= x0 <= r[2] and r[1] <= y0 <= r[3]) or (r[0] <= x1 <= r[2] and r[1] <= y1 <= r[3]):
        return True
    # Liang-Barsky
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, x0 - r[0]), (dx, r[2] - x0), (-dy, y0 - r[1]), (dy, r[3] - y0)):
        if pp == 0:
            if qq < 0: return False
        else:
            t = qq / pp
            if pp < 0:
                if t > t1: return False
                if t > t0: t0 = t
            else:
                if t < t0: return False
                if t < t1: t1 = t
    return t0 <= t1


# ---------------------------------------------------------------- color
def is_opaque_lightfill(fill, opacity):
    """True si el relleno es blanco/casi blanco y opaco (pantalla tras una etiqueta)."""
    if opacity is not None and opacity < 0.95: return False
    if not fill or fill in ('none',): return False
    m = re.match(r'rgb\(\s*(' + NUM + r')%\s*,\s*(' + NUM + r')%\s*,\s*(' + NUM + r')%', fill)
    if m:
        r, g, b = (float(m.group(i)) for i in (1, 2, 3))
        return min(r, g, b) > 88.0
    if fill.lower() in ('white', '#fff', '#ffffff'): return True
    return False


# ---------------------------------------------------------------- runs
BASELINE_TOL = 0.9   # px: cambio de linea base que rompe la tirada
WORD_GAP_K = 0.30    # fraccion de la altura de glifo que separa palabras


def split_runs(glyphs):
    """Separa una lista de glifos en tiradas contiguas: misma linea base y sin
    hueco de palabra. Subindices, acentos y exponentes quedan en tiradas aparte
    y los vuelve a unir despues el agrupador de etiquetas."""
    if not glyphs: return []
    hs = sorted(g['bbox'][3] - g['bbox'][1] for g in glyphs)
    hmed = hs[len(hs) // 2] or 5.0
    gap_max = max(1.2, WORD_GAP_K * hmed * 2.2)
    gs = sorted(glyphs, key=lambda g: (round(g['by'], 1), g['bx']))
    runs, cur = [], [gs[0]]
    for g in gs[1:]:
        prev = cur[-1]
        same_line = abs(g['by'] - prev['by']) <= BASELINE_TOL
        gap = g['bbox'][0] - prev['bbox'][2]
        if same_line and gap <= gap_max:
            cur.append(g)
        else:
            runs.append(cur); cur = [g]
    runs.append(cur)
    return runs


# ---------------------------------------------------------------- SVG model
class Op:
    __slots__ = ('kind', 'bbox', 'subs', 'fill', 'stroke', 'sw', 'order', 'raw', 'span',
                 'gid', 'base', 'gh', 'srcs', 'gopen_end', 'ctm')
    def __init__(self, **kw):
        for k in self.__slots__: setattr(self, k, kw.get(k))


TAG_RE = re.compile(r'<(/?)(svg|defs|g|path|use|rect|circle|line|polyline|polygon|clipPath)\b([^>]*?)(/?)>', re.S)
ATTR_RE = re.compile(r'([\w:-]+)\s*=\s*"([^"]*)"')


def _attrs(s):
    return dict(ATTR_RE.findall(s))


def parse_svg(svg):
    """Devuelve (viewBox, glyphs, ops) donde ops va en orden de pintado."""
    vb = [0, 0, 100, 100]
    m = re.search(r'viewBox\s*=\s*"([^"]+)"', svg)
    if m:
        v = [float(z) for z in _num_re.findall(m.group(1))]
        if len(v) == 4: vb = [v[0], v[1], v[0] + v[2], v[1] + v[3]]

    # --- glifos de defs
    glyphs = {}
    for dm in re.finditer(r'<defs>(.*?)</defs>', svg, re.S):
        for gm in re.finditer(r'<g[^>]*\bid="(glyph-[^"]+)"[^>]*>(.*?)</g>', dm.group(1), re.S):
            gid, inner = gm.group(1), gm.group(2)
            pts = []
            for pm in re.finditer(r'<path[^>]*\bd="([^"]*)"', inner):
                for sub in parse_path(pm.group(1)): pts.extend(sub)
            if pts: glyphs[gid] = bbox_of(pts)

    # se sustituye defs por relleno del mismo tamano para que los offsets
    # sigan siendo validos sobre la cadena original del SVG
    body = re.sub(r'<defs>.*?</defs>', lambda m: ' ' * len(m.group(0)), svg, flags=re.S)

    ops = []
    stack = []          # pila de (transform, fill, opacity, clip)
    cur_text = None     # tirada de texto en construccion
    cur_halo = {'on': False, 'depth': 0, 'pts': []}
    order = 0

    def flush_text():
        """Parte la <g> en tiradas reales: dvisvgm agrupa por color, no por etiqueta,
        asi que una sola <g> puede contener varias lineas y varias palabras."""
        nonlocal cur_text, order
        if cur_text and cur_text['glyphs']:
            for run in split_runs(cur_text['glyphs']):
                hh = sorted(g['bbox'][3] - g['bbox'][1] for g in run)
                ops.append(Op(kind='text',
                              bbox=bbox_of([p for g in run for p in g['corners']]),
                              order=order, fill=cur_text['fill'],
                              span=cur_text['span'],
                              gid=[g['gid'] for g in run],
                              base=sorted(g['by'] for g in run)[len(run)//2],
                              gh=hh[len(hh)//2],
                              srcs=[g['src'] for g in run],
                              gopen_end=cur_text['gopen_end'],
                              ctm=cur_text.get('ctm')))
                order += 1
        cur_text = None

    pos = 0
    for tm in TAG_RE.finditer(body):
        closing, tag, attrs_s, selfclose = tm.group(1), tm.group(2), tm.group(3), tm.group(4)
        a = _attrs(attrs_s)
        if closing:
            if tag == 'g':
                if cur_halo['on'] and len(stack) == cur_halo['depth']:
                    if cur_halo['pts']:
                        ops.append(Op(kind='halo', bbox=bbox_of(cur_halo['pts']), order=order))
                        order += 1
                    cur_halo['on'] = False
                    cur_text = None
                else:
                    flush_text()
                if stack: stack.pop()
            continue
        ctm = stack[-1][0] if stack else (1, 0, 0, 1, 0, 0)
        inh_fill = stack[-1][1] if stack else None
        inh_op = stack[-1][2] if stack else None

        if tag == 'g':
            t = _mul(ctm, parse_transform(a.get('transform')))
            f = a.get('fill', inh_fill)
            o = float(a['fill-opacity']) if 'fill-opacity' in a else inh_op
            if not selfclose:
                stack.append((t, f, o, a.get('clip-path')))
                flush_text()
                if 'data-nebula-halo' in a or 'data-nebula-repaint' in a:
                    # pantalla insertada por la reparacion: no es texto, es fondo
                    cur_halo['on'] = True
                    cur_halo['depth'] = len(stack)
                    cur_halo['pts'] = []
                cur_text = {'glyphs': [], 'fill': f, 'span': [tm.start(), None],
                            'gopen_end': tm.end(), 'ctm': t}
            continue

        if tag == 'use':
            href = a.get('xlink:href') or a.get('href') or ''
            gid = href.lstrip('#')
            gb = glyphs.get(gid)
            if gb is None:
                continue
            ux = float(a.get('x', 0) or 0); uy = float(a.get('y', 0) or 0)
            corners = [(ux + gb[0], uy + gb[1]), (ux + gb[2], uy + gb[1]),
                       (ux + gb[2], uy + gb[3]), (ux + gb[0], uy + gb[3])]
            corners = [apply(ctm, c) for c in corners]
            if cur_text is None:
                cur_text = {'glyphs': [], 'fill': inh_fill, 'span': [tm.start(), None],
                            'gopen_end': tm.start(), 'ctm': ctm}
            base = apply(ctm, (ux, uy))
            if cur_halo['on']:
                cur_halo['pts'].extend(corners)
                continue
            cur_text['glyphs'].append({'corners': corners, 'gid': gid,
                                       'bx': base[0], 'by': base[1],
                                       'bbox': bbox_of(corners),
                                       'src': (tm.start(), tm.end())})
            cur_text['span'][1] = tm.end()
            continue

        if tag in ('path', 'rect', 'circle', 'line', 'polyline', 'polygon'):
            flush_text()
            t = _mul(ctm, parse_transform(a.get('transform')))
            subs = []
            if tag == 'path':
                for sub in parse_path(a.get('d', '')):
                    subs.append([apply(t, p) for p in sub])
            elif tag == 'rect':
                x = float(a.get('x', 0) or 0); y = float(a.get('y', 0) or 0)
                w = float(a.get('width', 0) or 0); h = float(a.get('height', 0) or 0)
                subs.append([apply(t, p) for p in
                             [(x, y), (x+w, y), (x+w, y+h), (x, y+h), (x, y)]])
            elif tag == 'circle':
                cx = float(a.get('cx', 0) or 0); cy = float(a.get('cy', 0) or 0)
                r = float(a.get('r', 0) or 0)
                subs.append([apply(t, (cx + r*math.cos(k*math.pi/12), cy + r*math.sin(k*math.pi/12)))
                             for k in range(25)])
            elif tag == 'line':
                subs.append([apply(t, (float(a.get('x1', 0) or 0), float(a.get('y1', 0) or 0))),
                             apply(t, (float(a.get('x2', 0) or 0), float(a.get('y2', 0) or 0)))])
            else:
                v = [float(z) for z in _num_re.findall(a.get('points', ''))]
                pl = [apply(t, (v[i], v[i+1])) for i in range(0, len(v) - 1, 2)]
                if pl: subs.append(pl)
            if not subs: continue
            allp = [p for s in subs for p in s]
            if not allp: continue
            sw = float(a.get('stroke-width', 0) or 0) * scale_of(t)
            ops.append(Op(kind='geom', bbox=bbox_of(allp), subs=subs, order=order,
                          fill=a.get('fill', inh_fill),
                          stroke=a.get('stroke'), sw=sw,
                          raw=(a.get('fill-opacity'), a.get('stroke-opacity'))))
            order += 1
    flush_text()
    return vb, glyphs, ops
