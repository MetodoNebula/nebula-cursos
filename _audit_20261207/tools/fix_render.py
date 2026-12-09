# -*- coding: utf-8 -*-
"""Arreglos de render seguros: \\[ \\] -> $$ $$ y <br> crudo -> espacio."""
import re
from sintaxis import CAMPOS

MASK = re.compile(r'\$\$(?:\\.|[\s\S])+?\$\$|\$(?:\\.|[^$\n])+\$')
BR = re.compile(r'(?:<\s*br\s*/?\s*>\s*)+', re.I)


def repara(t):
    if not isinstance(t, str) or not t:
        return t, 0
    n = 0
    if BR.search(t):
        # el visor escapa el HTML, asi que <br> se veria literal; un espacio
        # mantiene la frase legible tambien dentro de una celda de tabla
        t2 = BR.sub(' ', t)
        n += 1
        t = re.sub(r'  +', ' ', t2)
    # \[ ... \] solo cuenta fuera de modo matematico (dentro, \\[4pt] es legitimo)
    guard = []
    def _g(m):
        guard.append(m.group(0)); return '\u0001%d\u0001' % (len(guard) - 1)
    tm = MASK.sub(_g, t)
    if re.search(r'\\\[', tm):
        tm2 = re.sub(r'\\\[\s*', '$$', tm)
        tm2 = re.sub(r'\s*\\\]', '$$', tm2)
        if tm2 != tm:
            tm = tm2; n += 1
    t = re.sub(r'\u0001(\d+)\u0001', lambda m: guard[int(m.group(1))], tm)
    return t, n


def repara_nodo(o):
    n = 0
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k in CAMPOS and isinstance(v, str):
                nv, c = repara(v)
                if c: o[k] = nv; n += c
            else:
                n += repara_nodo(v)
        if isinstance(o.get('body'), str) and 'content' in o:
            o['content'] = o['body']
    elif isinstance(o, list):
        for v in o: n += repara_nodo(v)
    return n
