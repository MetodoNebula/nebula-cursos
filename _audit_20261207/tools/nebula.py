# -*- coding: utf-8 -*-
"""Utilidades comunes: localizar lecciones, bloques teoricos y figuras dentro de los bundles."""
import json, glob, os

BUNDLES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), 'bundles')


def target_bundles(scopes=('gcse', 'selectividad')):
    out = []
    for f in sorted(glob.glob(os.path.join(BUNDLES, '*.json'))):
        b = os.path.basename(f)
        if '.bak' in b or b.startswith('catalog') or b.startswith('diagnostic'):
            continue
        if any(s in b for s in scopes):
            out.append(f)
    return out


def load(path):
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def save(path, data):
    tmp = path + '.tmp_write'
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def lessons(bundle):
    """Devuelve [(clave_leccion, dict_leccion)] saltando metadatos no-leccion."""
    out = []
    for k, v in bundle.items():
        if isinstance(v, dict) and ('theory_blocks' in v or 'objectives' in v):
            out.append((k, v))
    return out


def iter_assets(lesson):
    """Genera (ruta, dict_asset) para cada figura de la leccion.
    ruta es una lista de claves/indices navegable con walk_to()."""
    def rec(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == 'assets' and isinstance(v, list):
                    for i, a in enumerate(v):
                        if isinstance(a, dict) and ('svg' in a or 'tikz' in a):
                            yield (path + [k, i], a)
                else:
                    yield from rec(v, path + [k])
        elif isinstance(node, list):
            for i, v in enumerate(node):
                yield from rec(v, path + [i])
    yield from rec(lesson, [])


def walk_to(root, path):
    node = root
    for p in path:
        node = node[p]
    return node
