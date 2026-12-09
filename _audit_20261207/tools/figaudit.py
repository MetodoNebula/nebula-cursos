# -*- coding: utf-8 -*-
"""Deteccion de defectos visuales en las figuras SVG de los cursos Nebula.

Defectos:
  OVERLAP_TT   texto sobre texto (dos etiquetas distintas se pisan)
  OVERLAP_TG   texto atravesado por una linea/curva sin pantalla detras
  OUT_OF_BOX   etiqueta recortada por el borde del lienzo
"""
import svggeom as G

TOL_CLUSTER = 2.0     # px de hueco para considerar que dos tiradas son la misma etiqueta
TT_MIN_FRAC = 0.12    # fraccion minima del area menor para contar como solape texto-texto
TG_DEFLATE = 0.18     # se mide el nucleo de la etiqueta, no sus margenes


BASELINE_K = 1.25     # multiplos de la altura del glifo menor del par


def cluster_labels(texts):
    """Agrupa tiradas de texto en etiquetas (acentos, subindices, exponentes).

    No une tiradas de lineas de texto distintas aunque un descendente (q, p, y)
    roce la linea siguiente: para eso se compara la linea base, no la caja."""
    n = len(texts)
    parent = list(range(n))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[rb] = ra
    for i in range(n):
        for j in range(i + 1, n):
            a, b = texts[i].bbox, texts[j].bbox
            gx = max(a[0], b[0]) - min(a[2], b[2])
            gy = max(a[1], b[1]) - min(a[3], b[3])
            inter = G.bb_inter_area(a, b)
            mn = min(G.bb_area(a), G.bb_area(b)) or 1e-9
            touching = gx <= TOL_CLUSTER and gy <= TOL_CLUSTER
            # la tolerancia se mide con la menor de las dos alturas: asi un subindice
            # o un acento se une a su letra, pero dos lineas de texto nunca se unen
            # aunque la figura mezcle tamanos de letra
            hmin = min(texts[i].gh or 5.0, texts[j].gh or 5.0)
            same_line = abs((texts[i].base or 0) - (texts[j].base or 0)) <= BASELINE_K * hmin
            if touching and same_line and inter / mn < TT_MIN_FRAC:
                union(i, j)
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    out = []
    for idxs in groups.values():
        bb = texts[idxs[0]].bbox[:]
        for k in idxs[1:]: bb = G.bb_union(bb, texts[k].bbox)
        out.append({'bbox': bb, 'runs': idxs,
                    'order': min(texts[k].order for k in idxs),
                    'gids': [g for k in idxs for g in (texts[k].gid or [])],
                    'srcs': [sp for k in idxs for sp in (texts[k].srcs or [])],
                    'gopen_end': texts[idxs[0]].gopen_end,
                    'tiradas': [{'srcs': texts[k].srcs, 'fill': texts[k].fill,
                                 'ctm': texts[k].ctm} for k in idxs]})
    out.sort(key=lambda z: z['order'])
    return out


def halo_cubre(label, ops, stroke_order):
    """True si una pantalla de reparacion se pinta despues del trazo y sobre la etiqueta.
    Vale tanto para el halo colocado detras del texto como para el repintado final."""
    union = None
    for o in ops:
        if o.kind != 'halo' or o.order is None: continue
        if o.order <= stroke_order: continue
        if G.bb_inter_area(o.bbox, label['bbox']) <= 0: continue
        union = o.bbox[:] if union is None else G.bb_union(union, o.bbox)
    if union is None: return False
    return G.bb_contains(union, G.bb_deflate(label['bbox'], 0.05), tol=1.2)


def shielded(label, ops, stroke_order):
    """True si entre el trazo y el texto hay un relleno opaco claro del original."""
    for o in ops:
        if o.kind != 'geom' or o.order is None: continue
        if not (stroke_order < o.order < label['order']): continue
        fo = None
        if o.raw and o.raw[0] is not None:
            try: fo = float(o.raw[0])
            except ValueError: fo = None
        if not G.is_opaque_lightfill(o.fill, fo): continue
        if G.bb_contains(o.bbox, G.bb_deflate(label['bbox'], 0.05)): return True
    return False


def delimitador(L, hmed):
    """True si la etiqueta es un delimitador estirado (raiz, parentesis, barra,
    corchete). Su caja envuelve a lo que delimita, y eso no es un solape."""
    w = L['bbox'][2] - L['bbox'][0]
    h = L['bbox'][3] - L['bbox'][1]
    if h <= 1.7 * hmed: return False
    if len(L.get('gids') or []) > 2: return False
    return w < 0.75 * h


def audit_svg(svg):
    try:
        vb, glyphs, ops = G.parse_svg(svg)
    except Exception as e:
        return {'error': f'{type(e).__name__}: {e}', 'defects': []}
    texts = [o for o in ops if o.kind == 'text']
    geoms = [o for o in ops if o.kind == 'geom']
    labels = cluster_labels(texts)
    hs = sorted([t.gh for t in texts if t.gh]) or [5.0]
    hmed = hs[len(hs) // 2] or 5.0
    esdelim = [delimitador(L, hmed) for L in labels]
    defects = []

    # --- texto sobre texto
    for i in range(len(labels)):
        for j in range(i + 1, len(labels)):
            if esdelim[i] or esdelim[j]: continue
            a, b = labels[i]['bbox'], labels[j]['bbox']
            inter = G.bb_inter_area(a, b)
            if inter <= 0: continue
            mn = min(G.bb_area(a), G.bb_area(b)) or 1e-9
            frac = inter / mn
            if frac >= TT_MIN_FRAC:
                defects.append({'kind': 'OVERLAP_TT', 'frac': round(frac, 3),
                                'a': [round(z, 1) for z in a], 'b': [round(z, 1) for z in b],
                                'sev': 'alta' if frac >= 0.45 else ('media' if frac >= 0.25 else 'baja')})

    # --- texto atravesado por geometria
    for L in labels:
        core = G.bb_deflate(L['bbox'], TG_DEFLATE)
        if G.bb_area(core) <= 0.5: continue
        hits = []
        for o in geoms:
            if o.order is None or o.order > L['order']:
                drawn_over = True
            else:
                drawn_over = False
            if not o.stroke or o.stroke == 'none': continue
            if G.bb_inter_area(o.bbox, core) <= 0: continue
            crossed = False
            for sub in (o.subs or []):
                for k in range(len(sub) - 1):
                    if G.seg_hits_rect(sub[k], sub[k + 1], core):
                        crossed = True; break
                if crossed: break
            if not crossed: continue
            if halo_cubre(L, ops, o.order): continue
            if not drawn_over and shielded(L, ops, o.order): continue
            hits.append({'order': o.order, 'over': drawn_over,
                         'sw': round(o.sw or 0, 2), 'stroke': o.stroke})
        if hits:
            over_any = any(h['over'] for h in hits)
            thick = max(h['sw'] for h in hits)
            sev = 'alta' if (over_any and thick >= 0.9) else ('media' if over_any or thick >= 0.9 else 'baja')
            defects.append({'kind': 'OVERLAP_TG', 'bbox': [round(z, 1) for z in L['bbox']],
                            'n': len(hits), 'sev': sev, 'thick': thick,
                            'srcs': L['srcs'], 'gopen_end': L['gopen_end'],
                            'over': over_any})

    # --- recorte en el borde
    for L in labels:
        bb = L['bbox']
        out = max(vb[0] - bb[0], vb[1] - bb[1], bb[2] - vb[2], bb[3] - vb[3])
        if out > 0.5:
            defects.append({'kind': 'OUT_OF_BOX', 'bbox': [round(z, 1) for z in bb],
                            'px': round(out, 1),
                            'sev': 'alta' if out > 4 else ('media' if out > 1.5 else 'baja')})

    return {'vb': vb, 'n_labels': len(labels), 'n_geom': len(geoms), 'defects': defects}
