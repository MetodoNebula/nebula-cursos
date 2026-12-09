# -*- coding: utf-8 -*-
"""Recompone las frases que una linea en blanco parte en dos parrafos.

El visor convierte cada linea en blanco en un parrafo nuevo, asi que una frase
cortada a la mitad se ve como dos trozos sueltos. Solo se unen los casos en los
que el corte es inequivoco: el primer trozo acaba en coma, punto y coma o palabra
sin terminar, y el segundo empieza en minuscula.
"""
import re
from sintaxis import CAMPOS, TABLA, FIN_ABIERTO, EMPIEZA_MINUS

MASCARA = re.compile(r'\$\$(?:\\.|[\s\S])+?\$\$|\$(?:\\.|[^$\n])+\$')


def repara(texto):
    if not isinstance(texto, str) or '\n' not in texto:
        return texto, 0
    guardadas = []
    def _g(m):
        guardadas.append(m.group(0))
        return '\u0001%d\u0001' % (len(guardadas) - 1)
    t = MASCARA.sub(_g, texto)
    piezas = re.split(r'(\n{2,})', t)        # conserva los separadores
    paras = piezas[0::2]
    seps = piezas[1::2]
    n = 0
    for i in range(len(seps)):
        a, b = paras[i].strip(), paras[i + 1].strip()
        if not a or not b: continue
        if TABLA.match(a.split('\n')[-1]) or TABLA.match(b.split('\n')[0]): continue
        if re.match(r'^\s*([-•>#]|\d+[.)])\s', b): continue
        if re.match(r'^\s*([-•>#]|\d+[.)])\s', a.split('\n')[-1]): continue
        a_last = a.split('\n')[-1].strip()
        b_first = b.split('\n')[0].strip()
        if a_last.endswith(':'): continue
        if '\u0001' in a_last[-3:] or '\u0001' in b_first[:3]: continue
        if FIN_ABIERTO.search(a_last) and EMPIEZA_MINUS.match(b_first):
            seps[i] = ' '
            n += 1
    if not n:
        return texto, 0
    out = []
    for i, p in enumerate(paras):
        out.append(p.rstrip() if i < len(seps) and seps[i] == ' ' else p)
        if i < len(seps):
            out.append(seps[i])
    t = ''.join(out)
    t = re.sub(r'\u0001(\d+)\u0001', lambda m: guardadas[int(m.group(1))], t)
    return t, n


def repara_nodo(obj):
    """Repara en sitio todos los campos de texto, manteniendo content == body."""
    n = 0
    if isinstance(obj, dict):
        for k, v in list(obj.items()):
            if k in CAMPOS and isinstance(v, str):
                nuevo, c = repara(v)
                if c:
                    obj[k] = nuevo; n += c
            else:
                n += repara_nodo(v)
        if isinstance(obj.get('body'), str) and 'content' in obj:
            obj['content'] = obj['body']
    elif isinstance(obj, list):
        for v in obj: n += repara_nodo(v)
    return n
