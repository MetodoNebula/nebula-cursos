# -*- coding: utf-8 -*-
"""Auditoria del hilo pedagogico de los bloques teoricos.

No mide si el contenido es correcto, sino si el alumno puede subir por el.
Senales: arranque en frio, saltos de densidad simbolica, formulas sin glosa de
simbolos, muros de texto y ausencia de conectores argumentativos.
"""
import re

MATH_SPAN = re.compile(r'\$\$.*?\$\$|\\\[.*?\\\]|\$.*?\$|\\\(.*?\\\)', re.S)
DISPLAY = re.compile(r'\$\$(.+?)\$\$|\\\[(.+?)\\\]', re.S)

CONECTORES = [
    'por tanto', 'por eso', 'asi que', 'así que', 'entonces', 'de modo que', 'de ahi',
    'de ahí', 'esto significa', 'es decir', 'dicho de otro modo', 'en otras palabras',
    'la razon', 'la razón', 'volvamos', 'hasta aqui', 'hasta aquí', 'fijate', 'fíjate',
    'observa', 'conviene', 'ahora bien', 'pero', 'sin embargo', 'ahora que', 'con esto',
    'lo anterior', 'lo que acabamos', 'si esto', 'una vez que', 'recordemos', 'recuerda',
    'en la leccion', 'en la lección', 'antes de', 'para ver por que', 'para ver por qué',
    'imagina', 'supongamos', 'piensa', 'de nuevo', 'como veiamos', 'como veíamos',
    'eso explica', 'y aqui', 'y aquí', 'el problema', 'la idea', 'justo por eso',
]
GLOSA = ['donde', 'siendo', 'en la que', 'en el que', 'con ', 'aqui ', 'aquí ',
         'el simbolo', 'el símbolo', 'representa', 'denota', 'significa', 'es la',
         'es el', 'son las', 'son los', 'mide', 'indica', 'en palabras', 'es decir',
         'se lee', 'esto es', 'leido', 'leído', 'o sea', 'that is', 'where', 'with',
         'means', 'is the', 'are the', 'in words', 'tells us', 'gives the', 'se interpreta',
         'interpretacion', 'interpretación', 'traducido', 'dicho de otro modo']

VACIAS = set('''el la los las un una unos unas de del al a en y o u que se es son ser
era con por para sin sobre entre como mas más pero si no lo le les su sus este esta estos
estas ese esa eso aquel cuando donde cual cuales quien porque ya solo tambien también
hay han ha he has hemos habia había muy tan todo toda todos todas otro otra cada
the of and to in is are be this that it its for on as we you can will with from
at by an or if then than so not but which what when where how each both
'''.split())


def palabras(t):
    """Palabras de contenido del texto en prosa, para medir cohesion entre bloques."""
    w = re.findall(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]{4,}", strip_math(t).lower())
    return {x for x in w if x not in VACIAS}


def cohesion(a, b):
    """Solape de vocabulario entre dos bloques consecutivos (Jaccard)."""
    pa, pb = palabras(a), palabras(b)
    if not pa or not pb: return 1.0
    return len(pa & pb) / len(pa | pb)


def strip_math(t):
    return MATH_SPAN.sub(' ', t)


def mathfrac(t):
    """Fraccion del texto ocupada por notacion matematica."""
    if not t: return 0.0
    m = sum(len(x.group(0)) for x in MATH_SPAN.finditer(t))
    cmds = sum(len(x.group(0)) for x in re.finditer(r'\\[a-zA-Z]+', strip_math(t)))
    return min(1.0, (m + cmds) / max(1, len(t)))


def first_prose(t, n=260):
    """Primeras frases en prosa, para ver con que recibe el bloque al alumno."""
    return strip_math(t).strip()[:n]


def has_conector(t):
    head = strip_math(t).strip().lower()[:170]
    return any(c in head for c in CONECTORES)


def formulas_sin_glosa(body):
    """Formulas destacadas sin explicacion de sus simbolos justo despues."""
    out = []
    for m in DISPLAY.finditer(body):
        tail = strip_math(body[m.end():m.end() + 320]).lower()
        head = strip_math(body[max(0, m.start() - 220):m.start()]).lower()
        simbolos = set(re.findall(r'\\?[A-Za-z]{1,12}', m.group(1) or m.group(2) or ''))
        cerca = (head[-160:] + ' ' + tail[:260])
        mencion = any(sb.lower() in cerca for sb in simbolos if len(sb) >= 3)
        if not any(g in tail for g in GLOSA) and not any(g in head for g in GLOSA) and not mencion:
            frag = (m.group(1) or m.group(2) or '').strip()
            if len(frag) >= 12 and re.search(r'[a-zA-Z]', frag):
                out.append(frag[:90])
    return out


def long_paragraph(body):
    return max([len(p) for p in re.split(r'\n\s*\n', body)] or [0])


def pedaudit_entrada_seca(blk, n=200):
    """True si el bloque recibe al alumno con simbolos en vez de con una frase."""
    body = blk.get('body') or blk.get('content') or ''
    cab = body[:n]
    return mathfrac(cab) >= 0.22 or len(strip_math(cab).strip()) < 70


def audit_lesson(les):
    tb = les.get('theory_blocks') or []
    if not tb:
        return None
    bl = []
    for b in tb:
        body = b.get('body') or b.get('content') or ''
        bl.append({'type': b.get('type'), 'id': b.get('id'), 'title': b.get('title'),
                   'len': len(body), 'mf': mathfrac(body),
                   'con': has_conector(body), 'par': long_paragraph(body),
                   'sg': formulas_sin_glosa(body), 'head': first_prose(body, 160)})
    flags = []
    tipos = [b['type'] for b in bl]
    WARM = ('intuition', 'intro', 'context', 'foundation', 'concept', 'connection')

    # C1 arranque en frio
    b0 = bl[0]
    if b0['mf'] >= 0.17 or (b0['type'] not in WARM and b0['mf'] >= 0.10):
        flags.append({'c': 'ARRANQUE_FRIO', 'sev': 'alta' if b0['mf'] >= 0.28 else 'media',
                      'det': f"primer bloque '{b0['type']}' densidad {b0['mf']:.2f}"})
    # C2 sin intuicion
    if not any(t in WARM for t in tipos):
        flags.append({'c': 'SIN_INTUICION', 'sev': 'alta',
                      'det': 'ningun bloque de entrada intuitiva'})
    # C3 salto de densidad temprano
    for i in range(min(3, len(bl) - 1)):
        d = bl[i + 1]['mf'] - bl[i]['mf']
        entrada_seca = pedaudit_entrada_seca(tb[i + 1])
        if d >= 0.30 and entrada_seca:
            flags.append({'c': 'SALTO_BRUSCO', 'sev': 'alta' if d >= 0.42 else 'media',
                          'det': f"bloque {i+1}→{i+2} ({bl[i]['type']}→{bl[i+1]['type']}) "
                                 f"densidad {bl[i]['mf']:.2f}→{bl[i+1]['mf']:.2f}"})
            break
    # C4 muro simbolico
    for i, b in enumerate(bl):
        if b['len'] >= 850 and b['mf'] >= 0.38:
            flags.append({'c': 'MURO_SIMBOLICO', 'sev': 'alta' if b['mf'] >= 0.5 else 'media',
                          'det': f"bloque {i+1} '{b['type']}' {b['len']} car, densidad {b['mf']:.2f}"})
    # C5 formulas sin glosa
    nsg = sum(len(b['sg']) for b in bl)
    if nsg >= 2:
        flags.append({'c': 'FORMULA_SIN_GLOSA', 'sev': 'alta' if nsg >= 4 else 'media',
                      'det': f'{nsg} formulas destacadas sin explicar sus simbolos'})
    # C6 hilo roto: el bloque no reutiliza el vocabulario del anterior ni lo enlaza
    cortes = []
    for i in range(len(tb) - 1):
        a = tb[i].get('body') or tb[i].get('content') or ''
        b2 = tb[i + 1].get('body') or tb[i + 1].get('content') or ''
        coh = cohesion(a, b2)
        if coh < 0.055 and not bl[i + 1]['con']:
            cortes.append((i + 1, round(coh, 3)))
    if cortes:
        flags.append({'c': 'HILO_ROTO', 'sev': 'alta' if len(cortes) >= 3 else 'media',
                      'det': f'{len(cortes)} salto(s) sin enlace ni vocabulario comun: '
                             + ', '.join(f'bloque {i}→{i+1} (coh {c})' for i, c in cortes[:4])})
    # C7 parrafo monolito
    mx = max(b['par'] for b in bl)
    if mx >= 750:
        flags.append({'c': 'PARRAFO_MONOLITO', 'sev': 'media' if mx < 1100 else 'alta',
                      'det': f'parrafo de {mx} caracteres sin respiro'})

    peso = {'alta': 3, 'media': 1.6, 'baja': 0.6}
    score = sum(peso[f['sev']] for f in flags)
    return {'n_blocks': len(bl), 'tipos': tipos, 'flags': flags, 'score': round(score, 1),
            'mf_media': round(sum(b['mf'] for b in bl) / len(bl), 3),
            'blocks': bl}
