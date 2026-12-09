# -*- coding: utf-8 -*-
"""Negrita con cursiva dentro: el visor no la admite y rompe todo el bloque.

Su regex de negrita es /\\*\\*([^*]+)\\*\\*/, asi que un solo * dentro de un **...**
impide el emparejamiento y a partir de ahi los asteriscos salen en crudo. La
reparacion saca la cursiva fuera de la negrita: **a *b* c** -> **a** *b* **c**.
Se conservan los dos enfasis y no se toca ni una palabra.
"""
import re
from sintaxis import CAMPOS

MASK = re.compile(r'\$\$(?:\\.|[\s\S])+?\$\$|\$(?:\\.|[^$\n])+\$')


def _arregla_span(c):
    partes = re.split(r'(\*[^*\n]+\*)', c)
    out = []
    for p in partes:
        if not p: continue
        if p.startswith('*') and p.endswith('*') and len(p) > 2:
            out.append(p)
        elif p.strip():
            ini = len(p) - len(p.lstrip())
            fin = len(p) - len(p.rstrip())
            out.append(p[:ini] + '**' + p[ini:len(p) - fin] + '**' + (p[len(p) - fin:] if fin else ''))
        else:
            out.append(p)
    return ''.join(out)


def repara(t):
    if not isinstance(t, str) or '**' not in t:
        return t, 0
    guard = []
    def _g(m):
        guard.append(m.group(0)); return '\u0001%d\u0001' % (len(guard) - 1)
    s = MASK.sub(_g, t)
    pos = [m.start() for m in re.finditer(r'\*\*', s)]
    if len(pos) < 2:
        return t, 0
    n = 0
    piezas = []
    last = 0
    i = 0
    while i + 1 < len(pos):
        a, b = pos[i], pos[i + 1]
        dentro = s[a + 2:b]
        piezas.append(s[last:a])
        if '*' in dentro:
            piezas.append(_arregla_span(dentro))
            n += 1
        else:
            piezas.append('**' + dentro + '**')
        last = b + 2
        i += 2
    piezas.append(s[last:])
    if not n:
        return t, 0
    s = ''.join(piezas)
    s = re.sub(r'\u0001(\d+)\u0001', lambda m: guard[int(m.group(1))], s)
    return s, n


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
