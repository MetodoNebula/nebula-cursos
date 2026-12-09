# -*- coding: utf-8 -*-
"""Re-auditoria endurecida: criterios mas estrictos que la primera pasada,
mas comprobaciones de integridad frente al visor y de no-perdida de contenido.
"""
import re, json, os
import pedaudit

# --- umbrales endurecidos (la primera pasada era mas permisiva)
MF_ENTRADA = 0.10      # densidad simbolica maxima en la entrada de la leccion
MF_ENTRADA_BLOQUE = 0.26   # densidad maxima en los primeros 220 car de cualquier bloque
PARRAFO_MAX = 750
COH_MIN = 0.060
MURO_LEN, MURO_MF = 800, 0.45

DISPLAY = pedaudit.DISPLAY
MATH_INLINE = re.compile(r'(?<!\$)\$(?!\$)')
TABLA = re.compile(r'^\s*\|.*\|\s*$')


def integridad_visor(body, ctx):
    """Fallos que romperian el renderizado o se verian como texto crudo."""
    fallos = []
    libres = re.sub(r'\\\$', '', body)
    if libres.count('$') % 2:
        fallos.append(f'{ctx}: numero impar de $')
    # math en linea que cruza un salto de linea: el visor no lo reconoce
    sin_display = re.sub(r'\$\$.*?\$\$', ' ', re.sub(r'\\\$', '  ', body), flags=re.S)
    trozos = sin_display.split('$')
    for i in range(1, len(trozos), 2):
        if '\n' in trozos[i]:
            fallos.append(f'{ctx}: $...$ partido por un salto de linea')
            break
    # dentro de $$...$$ los entornos aligned/array/cases son validos en MathJax;
    # solo molestan fuera de modo matematico
    fuera = re.sub(r'\$\$(?:\\.|[\s\S])+?\$\$|\$(?:\\.|[^$\n])+\$', ' ', body)
    if re.search(r'\\begin\{', fuera):
        fallos.append(f'{ctx}: entorno LaTeX fuera de modo matematico')
    if re.search(r'\\\[|\\\]', fuera):
        fallos.append(f'{ctx}: display \\[ \\] no soportado')
    # una etiqueta de verdad, no un "a<b" dentro de una formula
    if re.search(r'<\s*/?\s*(div|span|table|tr|td|br|p|img|svg|b|i|u|sub|sup|strong|em)'
                 r'\s*/?\s*>', body, re.I):
        fallos.append(f'{ctx}: HTML crudo')
    # tablas: todas las lineas del parrafo deben ser filas
    for p in re.split(r'\n{2,}', body):
        ls = [l for l in p.split('\n') if l.strip()]
        # el visor acepta un '### titulo' delante de una tabla o una lista
        if ls and re.match(r'^\s*#{1,4}\s+', ls[0]): ls = ls[1:]
        hay = [bool(TABLA.match(l)) for l in ls]
        if any(hay) and not all(hay):
            fallos.append(f'{ctx}: tabla mezclada con texto en el mismo parrafo')
            break
        if all(hay) and len(ls) >= 2:
            if not re.match(r'^\s*\|[\s:-]+\|', ls[1]):
                fallos.append(f'{ctx}: tabla sin fila separadora |---|')
                break
    for h in re.findall(r'^\s*#{1,4}\s+.*$', body, re.M):
        pass
    return fallos


def audita_leccion_duro(les, lk=''):
    tb = les.get('theory_blocks') or []
    if not tb: return None
    marcas = []
    fallos = []
    bodies = []
    for i, b in enumerate(tb):
        body = b.get('body') or b.get('content') or ''
        bodies.append(body)
        ctx = f'{lk}#{b.get("id")}'
        fallos += integridad_visor(body, ctx)
        if (b.get('content') is not None) and b.get('content') != b.get('body'):
            fallos.append(f'{ctx}: body y content no coinciden')
        cab = body[:220]
        if pedaudit.mathfrac(cab) >= MF_ENTRADA_BLOQUE:
            marcas.append({'c': 'ENTRADA_SECA', 'bloque': b.get('id'),
                           'det': f'los primeros 220 caracteres van al {pedaudit.mathfrac(cab):.0%} de notacion'})
        for p in re.split(r'\n{2,}', body):
            if len(p) > PARRAFO_MAX:
                marcas.append({'c': 'PARRAFO_LARGO', 'bloque': b.get('id'),
                               'det': f'parrafo de {len(p)} caracteres'})
                break
        if len(body) >= MURO_LEN and pedaudit.mathfrac(body) >= MURO_MF:
            marcas.append({'c': 'MURO', 'bloque': b.get('id'),
                           'det': f'{len(body)} car al {pedaudit.mathfrac(body):.0%} de notacion'})
        sg = pedaudit.formulas_sin_glosa(body)
        if sg:
            marcas.append({'c': 'FORMULA_SIN_GLOSA', 'bloque': b.get('id'),
                           'det': f'{len(sg)} formula(s) destacada(s) sin glosa de simbolos'})
    # entrada de la leccion
    if pedaudit.mathfrac(bodies[0][:300]) >= MF_ENTRADA:
        marcas.append({'c': 'ARRANQUE_FRIO', 'bloque': tb[0].get('id'),
                       'det': f'la leccion abre al {pedaudit.mathfrac(bodies[0][:300]):.0%} de notacion'})
    # cohesion
    for i in range(len(bodies) - 1):
        coh = pedaudit.cohesion(bodies[i], bodies[i + 1])
        if coh < COH_MIN and not pedaudit.has_conector(bodies[i + 1]):
            marcas.append({'c': 'SALTO_SIN_ENLACE', 'bloque': tb[i + 1].get('id'),
                           'det': f'cohesion {coh:.3f} con el bloque anterior y sin frase de enlace'})
    return {'marcas': marcas, 'fallos': fallos, 'n_blocks': len(tb)}
