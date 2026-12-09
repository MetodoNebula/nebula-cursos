# -*- coding: utf-8 -*-
"""Deduce la paleta real comparando la recompilacion sin tocar con el SVG original.

Evita tener que adivinar cada \\definecolor: si al compilar el mismo TikZ sin
cambios sale un color donde el original tiene otro, es que ese es el color bueno,
y se sustituye tambien en la version corregida.
"""
import re
from collections import Counter

COL = re.compile(r'(stroke|fill)="(rgb\([^)]*\)|#[0-9a-fA-F]{3,6}|[a-z]+)"')


def _hex(c):
    c = c.strip()
    m = re.match(r'rgb\(\s*([\d.]+)%\s*,\s*([\d.]+)%\s*,\s*([\d.]+)%', c)
    if m:
        return '#%02x%02x%02x' % tuple(max(0, min(255, round(float(m.group(i)) * 2.55)))
                                       for i in (1, 2, 3))
    if re.match(r'^#[0-9a-fA-F]{6}$', c): return c.lower()
    if re.match(r'^#[0-9a-fA-F]{3}$', c):
        return '#' + ''.join(ch * 2 for ch in c[1:]).lower()
    return c.lower()


def histograma(svg):
    c = Counter()
    for m in COL.finditer(svg):
        v = _hex(m.group(2))
        if v in ('none',): continue
        c[v] += 1
    return c


def _dist(a, b):
    if not (a.startswith('#') and b.startswith('#')): return 1e9
    pa = [int(a[i:i+2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return sum((x - y) ** 2 for x, y in zip(pa, pb)) ** 0.5


def deduce(svg_original, svg_recompilado):
    """Devuelve {color_mio: color_bueno} emparejando por frecuencia y cercania."""
    ho, hr = histograma(svg_original), histograma(svg_recompilado)
    libres = dict(ho)
    mapa = {}
    # primero los que coinciden exactamente: no hay nada que cambiar
    for c in list(hr):
        if c in libres:
            libres[c] -= hr[c]
            if libres[c] <= 0: del libres[c]
            del hr[c]
    # el resto, por recuento igual y, a igualdad, por color mas parecido
    for c, n in sorted(hr.items(), key=lambda z: -z[1]):
        cands = [(abs(libres[o] - n), _dist(c, o), o) for o in libres]
        if not cands: continue
        cands.sort()
        if cands[0][0] <= max(1, n * 0.25):
            mapa[c] = cands[0][2]
            del libres[cands[0][2]]
    return mapa


def aplica(svg, mapa):
    if not mapa: return svg
    def rep(m):
        v = _hex(m.group(2))
        return f'{m.group(1)}="{mapa[v]}"' if v in mapa else m.group(0)
    return COL.sub(rep, svg)
