# -*- coding: utf-8 -*-
"""Rasteriza figuras a PNG, con opcion de marcar los defectos detectados."""
import json, os, sys, re
import cairosvg
import nebula, figaudit

OUTDIR = '/tmp/figpng'


def find_asset(bundle_name, lesson_key, asset_id):
    path = os.path.join(nebula.BUNDLES, bundle_name)
    b = nebula.load(path)
    les = b[lesson_key]
    for p, a in nebula.iter_assets(les):
        if a.get('id') == asset_id:
            return a
    return None


def annotate(svg, defects):
    """Inyecta rectangulos de aviso sobre el SVG para ver que ha marcado el detector."""
    col = {'OVERLAP_TT': '#e01b4c', 'OVERLAP_TG': '#f08c00', 'OUT_OF_BOX': '#7952a3'}
    marks = []
    for d in defects:
        c = col.get(d['kind'], '#000')
        boxes = []
        if d['kind'] == 'OVERLAP_TT':
            boxes = [d['a'], d['b']]
        elif 'bbox' in d:
            boxes = [d['bbox']]
        for bb in boxes:
            marks.append(
                f'<rect x="{bb[0]}" y="{bb[1]}" width="{max(0.4,bb[2]-bb[0])}" '
                f'height="{max(0.4,bb[3]-bb[1])}" fill="none" stroke="{c}" '
                f'stroke-width="0.8" stroke-opacity="0.95"/>')
    if not marks:
        return svg
    i = svg.rindex('</svg>')
    return svg[:i] + '<g data-audit="marks">' + ''.join(marks) + '</g>' + svg[i:]


def render(svg, out, scale=2.2):
    cairosvg.svg2png(bytestring=svg.encode('utf-8'), write_to=out,
                     scale=scale, background_color='white')


if __name__ == '__main__':
    os.makedirs(OUTDIR, exist_ok=True)
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    for job in spec:
        a = find_asset(job['bundle'], job['lesson'], job['id'])
        if not a or not a.get('svg'):
            print('NO ENCONTRADA', job); continue
        svg = a['svg']
        r = figaudit.audit_svg(svg)
        name = job.get('name') or re.sub(r'\W+', '_', f"{job['bundle'][:22]}_{job['id']}")
        render(svg, f'{OUTDIR}/{name}.png')
        if r['defects']:
            render(annotate(svg, r['defects']), f'{OUTDIR}/{name}__marcado.png')
        print(name, '->', len(r['defects']), 'defectos',
              [d['kind'] + ':' + d['sev'] for d in r['defects']][:6])
