# -*- coding: utf-8 -*-
"""Reparacion de solapes texto-texto: separa la etiqueta pisada lo justo.

Mueve una sola de las dos etiquetas, por el eje en el que ya estaban mas
diferenciadas, la distancia minima que las despega, y solo si el destino esta
libre y dentro del lienzo. Si no encuentra un hueco limpio, no toca nada.
"""
import re
import svggeom as G
import figaudit

GAP = 1.1          # separacion final entre cajas, en px
MAX_MOVE = 26.0    # desplazamiento maximo admisible


def _inv_lin(m):
    a, b, c, d = m[0], m[1], m[2], m[3]
    det = a * d - b * c
    if abs(det) < 1e-9: return None
    return (d / det, -b / det, -c / det, a / det)


def _candidatos(A, B):
    """Traslaciones que despegan A de B, de menor a mayor coste."""
    dx_r = B[2] - A[0] + GAP     # mover A a la derecha
    dx_l = B[0] - A[2] - GAP     # a la izquierda
    dy_d = B[3] - A[1] + GAP     # abajo
    dy_u = B[1] - A[3] - GAP     # arriba
    cx_a, cy_a = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2
    cx_b, cy_b = (B[0] + B[2]) / 2, (B[1] + B[3]) / 2
    w = max(1e-6, (A[2] - A[0] + B[2] - B[0]) / 2)
    h = max(1e-6, (A[3] - A[1] + B[3] - B[1]) / 2)
    vertical_primero = abs(cy_a - cy_b) / h >= abs(cx_a - cx_b) / w
    vert = [(0.0, dy_d), (0.0, dy_u)]
    hori = [(dx_r, 0.0), (dx_l, 0.0)]
    vert.sort(key=lambda t: abs(t[1]))
    hori.sort(key=lambda t: abs(t[0]))
    # el sentido natural es alejarse del otro
    if cy_a > cy_b: vert.sort(key=lambda t: (t[1] < 0, abs(t[1])))
    else: vert.sort(key=lambda t: (t[1] > 0, abs(t[1])))
    if cx_a > cx_b: hori.sort(key=lambda t: (t[0] < 0, abs(t[0])))
    else: hori.sort(key=lambda t: (t[0] > 0, abs(t[0])))
    return (vert + hori) if vertical_primero else (hori + vert)


def _libre(bb, idx, labels, vb, geoms):
    if bb[0] < vb[0] + 0.5 or bb[1] < vb[1] + 0.5 or bb[2] > vb[2] - 0.5 or bb[3] > vb[3] - 0.5:
        return False
    for j, O in enumerate(labels):
        if j == idx: continue
        if G.bb_inter_area(bb, O['bbox']) > 0.02 * max(1e-9, G.bb_area(bb)):
            return False
    core = G.bb_deflate(bb, 0.18)
    for o in geoms:
        if not o.stroke or o.stroke == 'none': continue
        if G.bb_inter_area(o.bbox, core) <= 0: continue
        for sub in (o.subs or []):
            for k in range(len(sub) - 1):
                if G.seg_hits_rect(sub[k], sub[k + 1], core):
                    return False
    return True


def plan_moves(svg):
    vb, glyphs, ops = G.parse_svg(svg)
    texts = [o for o in ops if o.kind == 'text']
    geoms = [o for o in ops if o.kind == 'geom']
    if not texts: return [], []
    labels = figaudit.cluster_labels(texts)
    res = figaudit.audit_svg(svg)
    pares = []
    for d in res['defects']:
        if d['kind'] != 'OVERLAP_TT': continue
        ia = ib = None
        for i, L in enumerate(labels):
            bb = [round(z, 1) for z in L['bbox']]
            if bb == d['a']: ia = i
            elif bb == d['b']: ib = i
        if ia is None or ib is None: continue
        pares.append((ia, ib, d))
    movs = []
    fallos = []
    movidos = set()
    for ia, ib, d in pares:
        # se mueve la que se pinta despues: suele ser la que queda encima
        i, j = (ia, ib) if labels[ia]['order'] > labels[ib]['order'] else (ib, ia)
        if i in movidos or j in movidos:
            fallos.append({'motivo': 'cadena de solapes', 'frac': d['frac']}); continue
        A, B = labels[i]['bbox'], labels[j]['bbox']
        elegido = None
        for dx, dy in _candidatos(A, B):
            if abs(dx) + abs(dy) > MAX_MOVE: continue
            nb = [A[0] + dx, A[1] + dy, A[2] + dx, A[3] + dy]
            if _libre(nb, i, labels, vb, geoms):
                elegido = (dx, dy); break
        if elegido is None:
            fallos.append({'motivo': 'sin hueco limpio', 'frac': d['frac'],
                           'bbox': [round(z, 1) for z in A]})
            continue
        movs.append({'label': i, 'd': elegido, 'srcs': labels[i]['srcs'],
                     'tiradas': labels[i]['tiradas']})
        movidos.add(i)
    return movs, fallos


def apply_moves(svg):
    movs, fallos = plan_moves(svg)
    if not movs: return svg, 0, fallos
    ed = []
    for mv in movs:
        dx, dy = mv['d']
        for t in mv['tiradas']:
            m = t.get('ctm') or (1, 0, 0, 1, 0, 0)
            inv = _inv_lin(m)
            if inv is None: continue
            ldx = inv[0] * dx + inv[2] * dy
            ldy = inv[1] * dx + inv[3] * dy
            for a, b in (t['srcs'] or []):
                ed.append((a, b, ldx, ldy))
    for a, b, ldx, ldy in sorted(ed, key=lambda z: -z[0]):
        svg = (svg[:a] + f'<g transform="translate({ldx:.3f},{ldy:.3f})" '
               f'data-nebula-move="1">' + svg[a:b] + '</g>' + svg[b:])
    return svg, len(movs), fallos
