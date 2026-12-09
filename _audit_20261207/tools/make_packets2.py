# -*- coding: utf-8 -*-
"""Crea los paquetes de trabajo que leeran los agentes de mejora."""
import json, os, math
import nebula

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PK = os.path.join(ROOT, 'packets2')
os.makedirs(PK, exist_ok=True)

cola = json.load(open(os.path.join(ROOT, 'cola_mejora_2.json'), encoding='utf-8'))

# agrupar por area para que cada agente trabaje un dominio coherente
def area(b):
    if b.startswith('gcse_mates'): return 'GCSE_MATES'
    if b.startswith('gcse_ciencias_chem'): return 'GCSE_CHEM'
    if b.startswith('gcse_ciencias_phys'): return 'GCSE_PHYS'
    if b.startswith('selectividad_matematicas_ccss'): return 'SEL_MAT_CCSS'
    if b.startswith('selectividad_matematicas'): return 'SEL_MAT_II'
    if b.startswith('selectividad_fisica'): return 'SEL_FISICA'
    if b.startswith('selectividad_quimica'): return 'SEL_QUIMICA'
    return 'OTROS'

grupos = {}
for x in cola:
    grupos.setdefault(area(x['bundle']), []).append(x)

MAXL = 8   # lecciones por agente
cache = {}
manifest = []
for ar, xs in sorted(grupos.items()):
    xs.sort(key=lambda z: -z['prio'])
    nlotes = math.ceil(len(xs) / MAXL)
    for li in range(nlotes):
        lote = xs[li * MAXL:(li + 1) * MAXL]
        if not lote: continue
        name = f'{ar}_{li+1:02d}'
        data = {'paquete': name, 'area': ar,
                'idioma': 'en' if ar.startswith('GCSE') else 'es',
                'lecciones': []}
        for x in lote:
            bp = os.path.join(nebula.BUNDLES, x['bundle'])
            if bp not in cache: cache[bp] = nebula.load(bp)
            les = cache[bp][x['lesson']]
            data['lecciones'].append({
                'bundle': x['bundle'], 'lesson_key': x['lesson'],
                'title': les.get('title'), 'course_label': les.get('course_label'),
                'lang': les.get('lang'), 'estimated_difficulty': les.get('estimated_difficulty'),
                'diagnostico': x['marcas'], 'prioridad': x['prio'],
                'objectives': les.get('objectives'),
                'prerequisites': les.get('prerequisites'),
                'keywords': les.get('keywords'),
                'summary': les.get('summary'),
                'theory_blocks': [{'id': b.get('id'), 'type': b.get('type'),
                                   'title': b.get('title'), 'scope': b.get('scope'),
                                   'concept_ids': b.get('concept_ids'),
                                   'objective_ids': b.get('objective_ids'),
                                   'provenance': b.get('provenance'),
                                   'body': b.get('body') or b.get('content') or '',
                                   'tiene_figura': bool(b.get('assets'))}
                                  for b in (les.get('theory_blocks') or [])],
            })
        p = os.path.join(PK, name + '.json')
        with open(p, 'w', encoding='utf-8') as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
        manifest.append({'paquete': name, 'archivo': p, 'n_lecciones': len(lote),
                         'area': ar, 'idioma': data['idioma'],
                         'kb': round(os.path.getsize(p) / 1024)})
with open(os.path.join(ROOT, 'packets2', '_manifest.json'), 'w', encoding='utf-8') as fh:
    json.dump(manifest, fh, ensure_ascii=False, indent=1)
for m in manifest:
    print(f"  {m['paquete']:18s} {m['n_lecciones']:2d} lecc  {m['kb']:5d} KB  {m['idioma']}")
print('paquetes:', len(manifest), '| lecciones:', sum(m['n_lecciones'] for m in manifest))
