# -*- coding: utf-8 -*-
"""Dos arreglos de render mas, comprobados contra el renderizador real del visor.

TABLA_PARTIDA  las filas de una tabla quedaron en parrafos distintos, asi que el
               visor nunca ve dos filas seguidas y las saca como texto con barras.
DOLAR_DOBLADO  al partir un parrafo en mitad de una formula en linea, el $ quedo
               duplicado: el visor lee como formula destacada lo que es prosa.
"""
import re
from sintaxis import CAMPOS

FILA = re.compile(r'^\s*(>\s*)?\|.*\|\s*$')


def _es_tabla(p):
    ls = [l for l in p.split('\n') if l.strip()]
    return bool(ls) and all(FILA.match(l) for l in ls)


def une_tablas(t):
    paras = re.split(r'\n{2,}', t)
    out = []
    n = 0
    i = 0
    while i < len(paras):
        if _es_tabla(paras[i]):
            j = i
            bloque = []
            while j < len(paras) and _es_tabla(paras[j]):
                bloque.append(paras[j].strip())
                j += 1
            if len(bloque) > 1:
                n += len(bloque) - 1
            out.append('\n'.join(bloque))
            i = j
        else:
            out.append(paras[i]); i += 1
    return '\n\n'.join(out), n


def _libres(s):
    return re.sub(r'\\\$', '', s).count('$')


def arregla_dolar(t):
    """Un parrafo que empieza por $$ pero no es formula destacada."""
    paras = re.split(r'\n{2,}', t)
    n = 0
    for i, p in enumerate(paras):
        s = p.strip()
        if not s.startswith('$$'):
            continue
        if s.endswith('$$') and len(s) > 4:
            dentro = s[2:-2]
            if '**' in dentro or _libres(dentro) % 2:
                paras[i] = p.replace('$$', '$', 1)
                k = paras[i].rfind('$$')
                paras[i] = paras[i][:k] + '$' + paras[i][k + 2:]
                n += 1
                continue
        if _libres(s) % 2:
            paras[i] = p.replace('$$', '$', 1)
            n += 1
    if not n:
        return t, 0
    # si el parrafo anterior dejaba una negrita abierta, la frase estaba partida
    out = [paras[0]]
    for i in range(1, len(paras)):
        prev = out[-1]
        if prev.count('**') % 2 and paras[i].count('**') % 2:
            out[-1] = prev.rstrip() + ' ' + paras[i].lstrip()
        else:
            out.append(paras[i])
    return '\n\n'.join(out), n


def repara(t):
    if not isinstance(t, str) or '\n' not in t:
        return t, 0
    n = 0
    t, a = une_tablas(t); n += a
    t, b = arregla_dolar(t); n += b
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
