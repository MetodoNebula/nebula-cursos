# -*- coding: utf-8 -*-
"""Aplica la reparacion de solapes texto-grafica a todos los bundles afectados."""
import json, os, sys, shutil, time
import nebula, figaudit, figfix

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BK = os.path.join(ROOT, 'backup_bundles')
os.makedirs(BK, exist_ok=True)
SEVS = tuple(sys.argv[1].split(',')) if len(sys.argv) > 1 else ('alta', 'media')
DRY = '--dry' in sys.argv

aud = json.load(open(os.path.join(ROOT, 'figaudit.json'), encoding='utf-8'))
objetivo = {}
for x in aud:
    if any(d['kind'] == 'OVERLAP_TG' and d['sev'] in SEVS for d in x['defects']):
        objetivo.setdefault(x['bundle'], []).append(x)

print(f'bundles a tocar: {len(objetivo)} | severidades: {SEVS} | dry={DRY}')
tot_fig = tot_ant = tot_des = 0
registro = []
t0 = time.time()
for bn, items in sorted(objetivo.items()):
    path = os.path.join(nebula.BUNDLES, bn)
    b = nebula.load(path)
    cambios = 0
    for it in items:
        les = b[it['lesson']]
        node = nebula.walk_to(les, it['path'])
        svg = node.get('svg')
        if not svg: continue
        a0 = figaudit.audit_svg(svg)
        n0 = len(a0['defects'])
        new, nins = figfix.apply_halos(svg, SEVS)
        if new == svg: continue
        a1 = figaudit.audit_svg(new)
        n1 = len(a1['defects'])
        # salvaguarda: no aceptar un arreglo que empeore o altere el recuento de etiquetas
        if n1 > n0 or a1['n_labels'] != a0['n_labels']:
            registro.append({'bundle': bn, 'lesson': it['lesson'], 'id': it['id'],
                             'estado': 'RECHAZADO', 'antes': n0, 'despues': n1,
                             'etq': [a0['n_labels'], a1['n_labels']]})
            continue
        if not DRY:
            node['svg'] = new
        cambios += 1
        tot_fig += 1; tot_ant += n0; tot_des += n1
        registro.append({'bundle': bn, 'lesson': it['lesson'], 'id': it['id'],
                         'estado': 'ok', 'antes': n0, 'despues': n1, 'inserciones': nins})
    if cambios and not DRY:
        dst = os.path.join(BK, bn)
        if not os.path.exists(dst):
            shutil.copy2(path, dst)
        nebula.save(path, b)
    print(f'  {bn[:58]:60s} {cambios:3d} figuras ({time.time()-t0:.0f}s)', flush=True)
with open(os.path.join(ROOT, 'figfix_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(registro, fh, ensure_ascii=False, indent=1)
rech = sum(1 for r in registro if r['estado'] == 'RECHAZADO')
print(f'\nfiguras reparadas: {tot_fig} | defectos {tot_ant} -> {tot_des} | rechazadas: {rech}')
