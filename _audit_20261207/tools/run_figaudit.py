# -*- coding: utf-8 -*-
import json, os, sys, time
import nebula, figaudit

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'figaudit.json')
res = []
t0 = time.time()
bundles = nebula.target_bundles()
for bi, f in enumerate(bundles):
    b = nebula.load(f)
    bn = os.path.basename(f)
    for lk, les in nebula.lessons(b):
        for path, a in nebula.iter_assets(les):
            svg = a.get('svg')
            if not svg:
                res.append({'bundle': bn, 'lesson': lk, 'path': path,
                            'id': a.get('id'), 'no_svg': True, 'defects': []})
                continue
            r = figaudit.audit_svg(svg)
            res.append({'bundle': bn, 'lesson': lk, 'path': path, 'id': a.get('id'),
                        'has_tikz': bool(a.get('tikz')),
                        'n_labels': r.get('n_labels'), 'vb': r.get('vb'),
                        'error': r.get('error'), 'defects': r['defects']})
    print(f'[{bi+1}/{len(bundles)}] {bn} ({time.time()-t0:.0f}s)', flush=True)
with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump(res, fh, ensure_ascii=False)
print('figuras analizadas:', len(res), 'en', round(time.time()-t0, 1), 's')
