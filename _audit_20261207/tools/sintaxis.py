# -*- coding: utf-8 -*-
"""Busca defectos de marcado que el visor renderiza mal, en TODO el corpus.

No juzga pedagogia: busca cosas que se ven rotas en pantalla.
  DOLAR_IMPAR      numero impar de $ -> MathJax se come el resto del bloque
  MATH_CON_SALTO   $...$ partido por un salto de linea -> el visor no lo reconoce
  FRASE_PARTIDA    una frase cortada por una linea en blanco -> dos parrafos sueltos
  NEGRITA_ABIERTA  ** sin cerrar
  COLOR_ABIERTO    [[color: sin cerrar
  PARRAFO_HUERFANO parrafo de uno o dos caracteres (restos de un corte)
  CITA_VACIA       parrafo que solo contiene ">"
  TABLA_MIXTA      tabla mezclada con texto en el mismo parrafo
"""
import re

CAMPOS = ('body', 'content', 'statement', 'full_solution', 'answer', 'explanation',
          'interpretation', 'common_mistake', 'caption', 'back', 'front', 'definition',
          'correct_model', 'incorrect_model', 'remediation', 'why_it_appears',
          'diagnostic_signal', 'big_idea', 'what_to_remember_if_nothing_else',
          'expected_answer', 'why_it_matters', 'statement_md', 'how_to_avoid', 'why',
          'mistake', 'remediation_action')

TABLA = re.compile(r'^\s*\|.*\|\s*$')
FIN_ABIERTO = re.compile(r'[a-záéíóúüñ,;¿¡(\[]$')
EMPIEZA_MINUS = re.compile(r'^[a-záéíóúüñ]')


def revisa(texto):
    d = []
    if not isinstance(texto, str) or not texto.strip():
        return d
    t = texto
    # los $ escapados (\$) los protege el visor, no cuentan
    libres = re.sub(r'\\\$', '', t)
    if libres.count('$') % 2:
        crudo = re.findall(r'(?<![\\$])\$\s?\d', t)
        d.append(('DOLAR_IMPAR',
                  f'{libres.count("$")} simbolos $ sin escapar'
                  + (f' (parece moneda: {len(crudo)} como "$5")' if crudo else '')))
    # los \$ escapados no abren modo matematico: se tapan antes de emparejar
    sin_esc = re.sub(r'\\\$', '  ', t)
    sin_disp = re.sub(r'\$\$.*?\$\$', lambda m: ' ' * len(m.group(0)), sin_esc, flags=re.S)
    trozos = sin_disp.split('$')
    for i in range(1, len(trozos), 2):
        if '\n' in trozos[i]:
            d.append(('MATH_CON_SALTO', trozos[i].strip()[:48].replace('\n', '\\n')))
            break
    if t.count('**') % 2:
        d.append(('NEGRITA_ABIERTA', f'{t.count("**")} marcas **'))
    if t.count('[[') != t.count(']]'):
        d.append(('COLOR_ABIERTO', f'{t.count("[[")} aperturas, {t.count("]]")} cierres'))
    # el visor extrae las formulas ANTES de partir en parrafos: aqui igual, o un
    # $$ que abarque una linea en blanco parece un parrafo suelto y no lo es
    guardadas = []
    def _guarda(m):
        guardadas.append(m.group(0))
        return '\u0001%d\u0001' % (len(guardadas) - 1)
    tm = re.sub(r'\$\$(?:\\.|[\s\S])+?\$\$|\$(?:\\.|[^$\n])+\$', _guarda, t)
    paras = [p for p in re.split(r'\n{2,}', tm)]
    for i, p in enumerate(paras):
        s = p.strip()
        if not s: continue
        # un campo entero corto (una respuesta "B.") es legitimo; solo molesta
        # un fragmento suelto rodeado de otros parrafos
        if len(s) <= 2 and len(paras) > 1 and s not in ('OK',):
            d.append(('PARRAFO_HUERFANO', repr(s)))
        if s == '>' or re.fullmatch(r'>\s*', s):
            d.append(('CITA_VACIA', ''))
        ls = [l for l in p.split('\n') if l.strip()]
        # el visor acepta un '### titulo' delante de una tabla o una lista
        if ls and re.match(r'^\s*#{1,4}\s+', ls[0]): ls = ls[1:]
        hay = [bool(TABLA.match(l)) for l in ls]
        if any(hay) and not all(hay):
            d.append(('TABLA_MIXTA', ls[0][:48]))
    # frase partida: un parrafo acaba en mitad de frase y el siguiente sigue en minuscula
    for i in range(len(paras) - 1):
        a = paras[i].strip()
        b = paras[i + 1].strip()
        if not a or not b: continue
        if TABLA.match(a.split('\n')[-1]) or TABLA.match(b.split('\n')[0]): continue
        if re.match(r'^\s*([-•>#]|\d+[.)])\s', b): continue
        a_last = a.split('\n')[-1].strip()
        b_first = b.split('\n')[0].strip()
        if a_last.endswith(':'): continue
        if '\u0001' in a_last[-3:] or '\u0001' in b_first[:3]:
            continue       # pegado a una formula: el corte es tipografico, no de frase
        if FIN_ABIERTO.search(a_last) and EMPIEZA_MINUS.match(b_first):
            d.append(('FRASE_PARTIDA', (a_last[-38:] + ' ⏎⏎ ' + b_first[:38])))
        elif a.count('(') > a.count(')') and EMPIEZA_MINUS.match(b_first):
            d.append(('FRASE_PARTIDA', '(parentesis abierto) ' + a_last[-34:]))
    return d


def recorre(obj, ruta=''):
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'content' and isinstance(obj.get('body'), str) \
               and obj.get('body') == v:
                continue      # espejo de body: no se cuenta dos veces
            if k in CAMPOS and isinstance(v, str):
                for kind, det in revisa(v):
                    out.append({'campo': f'{ruta}/{k}', 'tipo': kind, 'detalle': det})
            else:
                out += recorre(v, f'{ruta}/{k}')
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += recorre(v, f'{ruta}[{i}]')
    return out
