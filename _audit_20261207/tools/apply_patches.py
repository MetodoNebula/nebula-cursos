# -*- coding: utf-8 -*-
"""Valida y aplica los parches de los agentes sobre los bundles.

Nada se escribe si el parche no pasa todas las comprobaciones. La mas importante
es la de no-perdida: toda la sustancia tecnica del bloque original (formulas,
numeros, simbolos) tiene que seguir estando en el texto nuevo.
"""
import json, os, re, sys, shutil, glob
import nebula
import sintaxis

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TANDA = '2_solo' if '--solo' in sys.argv else ('2' if '--t2' in sys.argv else '')
PATCHES = os.path.join(ROOT, 'patches' + TANDA)
PACKETS = os.path.join(ROOT, 'packets' + ('2' if TANDA.startswith('2') else TANDA))
BK = os.path.join(ROOT, 'backup_bundles')
os.makedirs(BK, exist_ok=True)
DRY = '--dry' in sys.argv

MATH = re.compile(r'\$\$.*?\$\$|\$.*?\$', re.S)
NUMERO = re.compile(r'(?<![\w.])\d+(?:[.,]\d+)?(?![\w.])')
def _fuera_de_math(t):
    """El texto quitando lo que va dentro de $...$ o $$...$$."""
    return re.sub(r'\$\$(?:\\.|[\s\S])+?\$\$|\$(?:\\.|[^$\n])+\$', ' ', t or '')


PROHIBIDO = [
    (re.compile(r'\\begin\{(align|equation|gather|eqnarray)\}'), 'entorno LaTeX no soportado'),
    (re.compile(r'\\\['), 'display \\[ no soportado'),
    (re.compile(r'<(div|span|table|br|p|img|svg)\b', re.I), 'HTML crudo'),
]
TIPOS_OK = {'intuition', 'connection', 'formalisation', 'derivation', 'worked_rule',
            'caveat', 'self_explanation', 'procedure', 'definition', 'concept',
            'enrichment', 'intro', 'foundation', 'application', 'summary'}


def norm(s):
    return re.sub(r'\s+', '', s or '')


def _nucleo(x):
    """Contenido de una formula sin sus delimitadores: pasar de $$..$$ a $..$ al
    recomponer una frase no es perder nada."""
    return norm(x).strip('$')


def sustancia(texto):
    """Trozos que no se pueden perder: formulas y numeros."""
    m = [_nucleo(x) for x in MATH.findall(texto or '')]
    n = NUMERO.findall(MATH.sub(' ', texto or ''))
    return [x for x in m if len(x) > 2], n


def revisar_body(body, ctx, errores, avisos, original=None):
    if not isinstance(body, str) or not body.strip():
        errores.append(f'{ctx}: body vacio'); return
    # los $ escapados (\$, moneda) los protege el visor y no abren modo matematico
    libres = re.sub(r'\\\$', '', body)
    if libres.count('$') % 2:
        errores.append(f'{ctx}: dolares desbalanceados ({libres.count("$")} sin escapar)')
    cuerpo_fuera = _fuera_de_math(body)
    for rx, msg in PROHIBIDO:
        if rx.search(cuerpo_fuera if 'LaTeX' in msg else body):
            # si ya venia asi del original, es un defecto heredado, no introducido
            if original and rx.search(_fuera_de_math(original) if 'LaTeX' in msg else original):
                avisos.append(f'{ctx}: {msg} (ya estaba en el original)')
            else:
                errores.append(f'{ctx}: {msg}')
    for p in re.split(r'\n\s*\n', body):
        if len(p) > 900:
            avisos.append(f'{ctx}: parrafo de {len(p)} caracteres')


def lecciones_del_paquete(nombre):
    """Pares (bundle, leccion) que ese paquete tenia asignados."""
    p = os.path.join(PACKETS, nombre)
    if not os.path.exists(p): return None
    d = json.load(open(p, encoding='utf-8'))
    return {(l['bundle'], l['lesson_key']) for l in d.get('lecciones', [])}


def validar(patch, bundles, asignadas=None):
    errores, avisos = [], []
    if asignadas is not None:
        for pa in patch.get('patches', []):
            par = (pa.get('bundle'), pa.get('lesson_key'))
            if par not in asignadas:
                errores.append(f'{par[0]}/{par[1]}: leccion ajena a este paquete '
                               f'(posible cruce entre agentes)')
    for pa in patch.get('patches', []):
        bn, lk = pa.get('bundle'), pa.get('lesson_key')
        ctx0 = f'{bn}/{lk}'
        if bn not in bundles:
            errores.append(f'{ctx0}: bundle desconocido'); continue
        b = bundles[bn]
        if lk not in b:
            errores.append(f'{ctx0}: leccion inexistente'); continue
        tb = b[lk].get('theory_blocks') or []
        ids = [x.get('id') for x in tb]
        nuevos = []
        for op in pa.get('ops', []):
            kind = op.get('op')
            if kind in ('replace_body', 'split_paragraphs'):
                bid = op.get('block_id')
                ctx = f'{ctx0}#{bid}'
                if bid not in ids:
                    errores.append(f'{ctx}: block_id inexistente'); continue
                orig = next(x for x in tb if x.get('id') == bid)
                ob = orig.get('body') or orig.get('content') or ''
                nb = op.get('body') or ''
                revisar_body(nb, ctx, errores, avisos, ob)
                roto = any(t in ('DOLAR_IMPAR', 'MATH_CON_SALTO')
                           for t, _ in sintaxis.revisa(ob))
                # aunque el recuento de $ sea par, el emparejado puede estar
                # desplazado: se nota porque dentro de una formula aparece prosa
                for x in MATH.findall(ob or ''):
                    # una formula bien formada no lleva $ dentro: si lo lleva,
                    # el emparejado del original esta desplazado
                    if '$' in x.strip('$'):
                        roto = True
                        break
                    cuerpo = re.sub(r'\\[a-zA-Z]+', '', x)
                    if re.search(r'[áéíóúñÁÉÍÓÚÑ]', cuerpo) or \
                       re.search(r'\)\s*\.\s*[A-Za-zÁ-ú]', cuerpo):
                        roto = True
                        break
                mf, nf = sustancia(ob)
                nm = norm(nb).replace('$', '')
                faltan_m = [x for x in mf if x not in nm]
                sn = NUMERO.findall(MATH.sub(' ', nb))
                from collections import Counter
                cf, cn = Counter(nf), Counter(sn)
                faltan_n = [k for k, v in cf.items() if cn[k] < v]
                if faltan_m:
                    msg = (f'{ctx}: faltan {len(faltan_m)} formulas del original '
                           f'(p.ej. {faltan_m[0][:50]})')
                    if roto:
                        avisos.append(msg + ' [el original tenia los $ mal emparejados: '
                                            'la comparacion no es fiable]')
                    else:
                        errores.append(msg)
                if len(faltan_n) > max(1, 0.15 * len(cf)):
                    avisos.append(f'{ctx}: {len(faltan_n)} numeros del original no aparecen')
                if len(nb) < 0.75 * len(ob):
                    errores.append(f'{ctx}: el texto nuevo es un {100*len(nb)//max(1,len(ob))}% '
                                   f'del original: parece recorte')
            elif kind == 'insert_block':
                af = op.get('after'); blk = op.get('block') or {}
                ctx = f'{ctx0}+{blk.get("id")}'
                if af not in ids and af not in nuevos:
                    errores.append(f'{ctx}: after "{af}" inexistente')
                if not blk.get('id'):
                    errores.append(f'{ctx}: bloque nuevo sin id')
                elif blk['id'] in ids:
                    avisos.append(f'{ctx}: el bloque ya existe; la insercion se omite')
                elif blk['id'] in nuevos:
                    errores.append(f'{ctx}: id duplicado dentro del parche')
                else:
                    nuevos.append(blk['id'])
                if blk.get('type') not in TIPOS_OK:
                    errores.append(f'{ctx}: type "{blk.get("type")}" no valido')
                revisar_body(blk.get('body'), ctx, errores, avisos)
            else:
                errores.append(f'{ctx0}: op desconocida "{kind}"')
    return errores, avisos


def aplicar(patch, bundles, tocados):
    n_rep = n_ins = 0
    for pa in patch.get('patches', []):
        b = bundles[pa['bundle']]
        les = b[pa['lesson_key']]
        tb = les['theory_blocks']
        tocados.add(pa['bundle'])
        for op in pa.get('ops', []):
            if op['op'] in ('replace_body', 'split_paragraphs'):
                for blk in tb:
                    if blk.get('id') == op['block_id']:
                        blk['body'] = op['body']
                        if 'content' in blk: blk['content'] = op['body']
                        n_rep += 1
                        break
            elif op['op'] == 'insert_block':
                if any(x.get('id') == (op.get('block') or {}).get('id') for x in tb):
                    continue      # ya insertado en una pasada anterior
                pos = [i for i, x in enumerate(tb) if x.get('id') == op['after']]
                if not pos:
                    continue
                idx = pos[0]
                ref = tb[idx]
                nb = dict(op['block'])
                nb.setdefault('scope', ref.get('scope'))
                nb.setdefault('concept_ids', [])
                nb.setdefault('objective_ids', [])
                nb.setdefault('provenance', 'pedagogia_20261207')
                if 'content' in ref: nb['content'] = nb.get('body', '')
                tb.insert(idx + 1, nb)
                n_ins += 1
    return n_rep, n_ins


def main():
    archivos = sorted(glob.glob(os.path.join(PATCHES, '*.json')))
    print(f'parches encontrados: {len(archivos)}')
    bundles, tocados = {}, set()
    resumen = []
    for f in archivos:
        try:
            patch = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            print(f'  {os.path.basename(f)}: JSON INVALIDO ({e})'); continue
        for pa in patch.get('patches', []):
            bn = pa.get('bundle')
            if bn and bn not in bundles:
                p = os.path.join(nebula.BUNDLES, bn)
                if os.path.exists(p): bundles[bn] = nebula.load(p)
        asign = lecciones_del_paquete(os.path.basename(f))
        err, avi = validar(patch, bundles, asign)
        nops = sum(len(p.get('ops', [])) for p in patch.get('patches', []))
        estado = 'RECHAZADO' if err else 'ok'
        if not err and not DRY:
            r, i = aplicar(patch, bundles, tocados)
        else:
            r = i = 0
        resumen.append({'paquete': os.path.basename(f), 'estado': estado, 'ops': nops,
                        'reemplazos': r, 'inserciones': i,
                        'errores': err, 'avisos_validacion': avi,
                        'avisos_agente': patch.get('avisos', [])})
        print(f'  {os.path.basename(f):24s} {estado:10s} ops={nops:3d} '
              f'errores={len(err):2d} avisos={len(avi)}')
        for e in err[:6]: print(f'       ! {e}')
    if not DRY:
        for bn in sorted(tocados):
            p = os.path.join(nebula.BUNDLES, bn)
            dst = os.path.join(BK, bn)
            if not os.path.exists(dst): shutil.copy2(p, dst)
            nebula.save(p, bundles[bn])
        print(f'\nbundles escritos: {len(tocados)}')
    with open(os.path.join(ROOT, 'apply_log' + TANDA + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(resumen, fh, ensure_ascii=False, indent=1)
    tot = sum(r['reemplazos'] for r in resumen), sum(r['inserciones'] for r in resumen)
    print(f'reemplazos: {tot[0]} | inserciones: {tot[1]} | '
          f'rechazados: {sum(1 for r in resumen if r["estado"]!="ok")}')


if __name__ == '__main__':
    main()
