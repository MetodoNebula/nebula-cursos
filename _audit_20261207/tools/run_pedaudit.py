# -*- coding: utf-8 -*-
import json, os
import nebula, pedaudit
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pedaudit.json')
res = []
for f in nebula.target_bundles():
    bn = os.path.basename(f)
    b = nebula.load(f)
    for lk, les in nebula.lessons(b):
        r = pedaudit.audit_lesson(les)
        if r is None: continue
        res.append({'bundle': bn, 'lesson': lk, 'title': les.get('title'),
                    'score': r['score'], 'n_blocks': r['n_blocks'], 'tipos': r['tipos'],
                    'mf_media': r['mf_media'], 'flags': r['flags'],
                    'blocks': [{k: v for k, v in b2.items() if k != 'sg'} for b2 in r['blocks']]})
with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump(res, fh, ensure_ascii=False)
print('lecciones auditadas:', len(res))
