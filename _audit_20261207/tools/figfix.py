# -*- coding: utf-8 -*-
"""Reparacion de solapes texto-grafica: halo del color del fondo tras la etiqueta.

No mueve nada. Inserta, justo detras de los glifos de la etiqueta afectada, una
copia de esos mismos glifos trazada con el color que se ve debajo. El resultado es
que la linea deja de cruzar las letras y la figura conserva su composicion.
"""
import re
import svggeom as G
import figaudit

FIG_BG = (0xfb, 0xfc, 0xfd)   # fondo del contenedor .fig del visor


def _parse_color(c):
    if not c: return None
    c = c.strip()
    m = re.match(r'rgb\(\s*([\d.]+)%\s*,\s*([\d.]+)%\s*,\s*([\d.]+)%', c)
    if m:
        return tuple(max(0, min(255, round(float(m.group(i)) * 2.55))) for i in (1, 2, 3))
    m = re.match(r'rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)', c)
    if m:
        return tuple(int(m.group(i)) for i in (1, 2, 3))
    m = re.match(r'#([0-9a-fA-F]{6})$', c)
    if m:
        h = m.group(1); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    m = re.match(r'#([0-9a-fA-F]{3})$', c)
    if m:
        h = m.group(1); return tuple(int(h[i]*2, 16) for i in range(3))
    if c.lower() == 'white': return (255, 255, 255)
    return None


def _blend(base, top, alpha):
    return tuple(round(base[i] * (1 - alpha) + top[i] * alpha) for i in range(3))


def _hex(c):
    return '#%02x%02x%02x' % c


def svg_background(svg):
    m = re.search(r'<rect[^>]*data-nebula-background[^>]*>', svg)
    if m:
        f = re.search(r'fill=["\']([^"\']+)["\']', m.group(0))
        c = _parse_color(f.group(1)) if f else None
        if c: return c
    return FIG_BG


def color_under(label, ops, base):
    """Color que se ve bajo la etiqueta, componiendo los rellenos previos."""
    cx = (label['bbox'][0] + label['bbox'][2]) / 2
    cy = (label['bbox'][1] + label['bbox'][3]) / 2
    cur = base
    for o in ops:
        if o.kind != 'geom' or o.order is None or o.order >= label['order']: continue
        if not o.fill or o.fill == 'none': continue
        bb = o.bbox
        if not (bb[0] <= cx <= bb[2] and bb[1] <= cy <= bb[3]): continue
        col = _parse_color(o.fill)
        if col is None: continue
        a = 1.0
        if o.raw and o.raw[0] is not None:
            try: a = float(o.raw[0])
            except ValueError: a = 1.0
        # solo rellenos que cubren de verdad la zona, no trazos finos convertidos en relleno
        if (bb[2] - bb[0]) < (label['bbox'][2] - label['bbox'][0]) * 0.6: continue
        cur = _blend(cur, col, max(0.0, min(1.0, a)))
    return cur


def _grupo(tiradas, col, w, svg, con_texto):
    """Emite el halo (y opcionalmente el texto encima) respetando la transformacion."""
    out = []
    for t in tiradas:
        uses = ''.join(svg[a:b] for a, b in (t['srcs'] or []))
        if not uses: continue
        m = t.get('ctm') or (1, 0, 0, 1, 0, 0)
        abre = ''
        cierra = ''
        if tuple(round(z, 6) for z in m) != (1.0, 0, 0, 1.0, 0, 0):
            abre = '<g transform="matrix(%s)">' % ','.join('%.6f' % z for z in m)
            cierra = '</g>'
        halo = (f'<g fill="{_hex(col)}" fill-opacity="1" stroke="{_hex(col)}" '
                f'stroke-width="{w:.2f}" stroke-opacity="1" stroke-linejoin="round" '
                f'stroke-linecap="round" data-nebula-halo="1">{uses}</g>')
        enc = ''
        if con_texto:
            f = t.get('fill') or 'rgb(0%, 0%, 0%)'
            enc = f'<g fill="{f}" fill-opacity="1" data-nebula-repaint="1">{uses}</g>'
        out.append(abre + halo + enc + cierra)
    return ''.join(out)


def plan_halos(svg, severities=('alta', 'media')):
    """Devuelve (inserciones_en_sitio, texto_a_anadir_al_final)."""
    vb, glyphs, ops = G.parse_svg(svg)
    texts = [o for o in ops if o.kind == 'text']
    if not texts: return []
    labels = figaudit.cluster_labels(texts)
    res = figaudit.audit_svg(svg)
    objetivo = {}
    for d in res['defects']:
        if d['kind'] != 'OVERLAP_TG' or d['sev'] not in severities: continue
        key = tuple(map(tuple, d['srcs']))
        objetivo[key] = d
    if not objetivo: return [], ''
    base = svg_background(svg)
    porgrupo = {}
    encima = []

    def tapa_a_otra(L):
        """La pantalla de L borraria parte de una etiqueta vecina pintada antes."""
        for O in labels:
            if O is L: continue
            inter = G.bb_inter_area(O['bbox'], L['bbox'])
            if inter <= 0: continue
            if O['order'] < L['order'] and inter > 0.08 * max(1e-9, G.bb_area(O['bbox'])):
                return True
        return False

    for L in labels:
        key = tuple(map(tuple, L['srcs']))
        d = objetivo.get(key)
        if d is None: continue
        if tapa_a_otra(L): continue   # se deja para la via de solape texto-texto
        gh = max(2.0, (L['bbox'][3] - L['bbox'][1]))
        w = max(1.3, min(3.2, 0.42 * gh))
        col = color_under(L, ops, base)
        if d.get('over'):
            # la linea se pinta despues: hay que volver a pintar la etiqueta arriba
            encima.append(_grupo(L['tiradas'], col, w, svg, True))
        else:
            porgrupo.setdefault(L['gopen_end'], []).append(
                _grupo(L['tiradas'], col, w, svg, False))
    ins = [(off, ''.join(parts)) for off, parts in porgrupo.items()]
    cola = ''.join(encima)
    if cola:
        cola = '<g data-nebula-fix="repaint">' + cola + '</g>'
    return ins, cola


def apply_halos(svg, severities=('alta', 'media')):
    ins, cola = plan_halos(svg, severities)
    if not ins and not cola: return svg, 0
    for off, txt in sorted(ins, key=lambda z: -z[0]):
        svg = svg[:off] + txt + svg[off:]
    if cola:
        i = svg.rindex('</svg>')
        svg = svg[:i] + cola + svg[i:]
    return svg, len(ins) + (1 if cola else 0)
