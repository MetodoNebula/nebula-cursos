# -*- coding: utf-8 -*-
import os, shutil, json, sys
import nebula, fix_sintaxis
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BK = os.path.join(ROOT, 'backup_bundles')
os.makedirs(BK, exist_ok=True)
DRY = '--dry' in sys.argv
tot = 0; reg = []
for f in nebula.target_bundles():
    bn = os.path.basename(f)
    b = nebula.load(f)
    n = 0
    for lk, les in nebula.lessons(b):
        c = fix_sintaxis.repara_nodo(les)
        if c: n += c
    if n:
        tot += n
        reg.append({'bundle': bn, 'uniones': n})
        if not DRY:
            dst = os.path.join(BK, bn)
            if not os.path.exists(dst): shutil.copy2(f, dst)
            nebula.save(f, b)
        print(f'  {bn[:58]:60s} {n:4d}', flush=True)
with open(os.path.join(ROOT, 'fixsintaxis_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(reg, fh, ensure_ascii=False, indent=1)
print(f'\nfrases recompuestas: {tot} en {len(reg)} bundles (dry={DRY})')
