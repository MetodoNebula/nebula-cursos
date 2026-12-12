import json,glob,re,os,collections
BD=os.path.expanduser('~/mnt/Nebula_Cursos_Web/bundles')
cat=json.load(open(os.path.expanduser('~/mnt/Nebula_Cursos_Web/catalog.json')))
loc={}
for i,p in enumerate(cat['projects']):
    for j,u in enumerate(p['units']):
        for k,l in enumerate(u['lecciones']):
            if isinstance(l,dict) and l.get('bundle'):
                loc[(os.path.basename(l['bundle']),l['bkey'])]=(p['label'],u['id'],u.get('titulo'),l.get('titulo'),f"l-{i}-{j}-{k}")
VIS=r'(?:graph|diagram|figure|fig\.|chart|curve|grid|axes|circuit|histogram|scatter diagram|pie chart|tree diagram|venn diagram|number line|net|ray diagram|apparatus|image|photo(?:graph)?|map|plan|drawing)'
M=r'(?:[A-Za-z\u2013\u2014\-]+\s+){0,3}'
VISNOUN=re.compile(r'\b(?:graph|curve|diagram|figure|histogram|chart|grid|axes|image|photo(?:graph)?|sketch|drawing|evidence table|data table|table|data|values|results|heights data|readings)\b',re.I)
# A1: remite a figura/datos de la teoria o de otro ejercicio
P_TEO=re.compile(r'((?:[\w\u2013\u2014\-\']+\s+){0,4})(?:from|in|of|earlier in)\s+(?:this|the)\s+lesson\b|\b(?:idea|graph|curve|diagram|histogram|table) above\b|\bin the theory\b|\bthe lesson\'s figure\b|\bearlier exercise in this bank\b|\bprevious exercise\b|\bsame (?:graph|axes) as in Q\d|\bas in Q\d\b',re.I)
P_FIGNUM=re.compile(r'\b(?:fig(?:ure)?|diagram|graph|chart|grid|curve)\s*\d+(?:\.\d+)*\b',re.I)
P_FIGBELOW=re.compile(r'\b'+VIS+r'\s+(?:below|above|opposite)\b|\b(?:shown|given|drawn|plotted|illustrated|supplied)\s+(?:below|above|opposite|alongside)\b|\bthe supplied '+M+VIS+r'\b|\bsee\s+(?:fig|figure|diagram|graph)\b',re.I)
P_TABBELOW=re.compile(r'\b(?:table|tally chart|two-way table|data|results|statement|sequence)\s+(?:below|above)\b|\btable\s*\d+(?:\.\d+)*\b',re.I)
P_USE=re.compile(r'\b(?:from|using|use|read(?:ing)?(?: off)? from|according to|refer(?:ring)? to|based on)\s+(?:the|this|that|same)\s+'+M+VIS+r'\b',re.I)
P_SHOWS=re.compile(r'\b(?:the|this|these|a|an)\s+'+M+VIS+r'\s+(?:shows?|gives?|represents?|depicts?|plots?|displays?)\b',re.I)
P_OWN=re.compile(r'\b(?:draw|plot|sketch|construct|copy and complete|complete)\b[^.]{0,90}\b(?:graph|table of values|axes|diagram|curve|tree diagram|histogram|table)\b',re.I)
P_YOURS=re.compile(r'\b(?:your|your own)\s+(?:graph|drawing|diagram|tree diagram|axes|sketch)\b',re.I)
INLINE=re.compile(r'\\begin\{(?:tabular|array)\}|(?:\|[^|\n]{0,40}){3,}\|')
DATA=re.compile(r':\s*(?:-?\$?\d[\d.,]*\s*(?:,|;|and|\\,)\s*){3,}')
COORD=re.compile(r'\(\s*-?\d+(?:\.\d+)?\s*,\s*-?\d+(?:\.\d+)?\s*\)')
NUM=re.compile(r'-?\d+(?:[.,]\d+)?')
STD=re.compile(r'\b(?:periodic table|data sheet|formula sheet)\b',re.I)
def classify(e):
    st=e.get('statement') or e.get('stem') or ''
    if e.get('assets'): return None,''
    inline=bool(INLINE.search(st)) or bool(DATA.search(st))
    nc=len(COORD.findall(st)); nn=len(NUM.findall(st))
    own=bool(P_OWN.search(st)) or bool(P_YOURS.search(st))
    datos = inline or nc>=2 or nn>=6
    m=P_TEO.search(st)
    if m:
        # que se remite? mirar las 4 palabras previas
        pre=(m.group(1) or '') + ' ' + m.group(0)
        if VISNOUN.search(pre):
            return ('D_redaccion' if datos else 'A1_figura_o_dato_de_teoria'),m.group(0).strip()
        return 'B_concepto_de_leccion',m.group(0).strip()
    m=P_FIGNUM.search(st) or P_FIGBELOW.search(st) or P_TABBELOW.search(st)
    if m:
        if STD.search(st): return 'E_recurso_estandar',m.group(0)
        if datos or own: return 'D_redaccion',m.group(0)
        return 'A2_figura_inexistente',m.group(0)
    m=P_USE.search(st) or P_SHOWS.search(st)
    if m:
        if STD.search(st): return 'E_recurso_estandar',m.group(0)
        if own: return None,''
        if datos: return 'D_redaccion',m.group(0)
        return 'A3_figura_sin_datos',m.group(0)
    return None,''
ARRAYS=['exercises','guided_exercises','exam_questions','challenge_questions','mcq']
topics=[];rows=[]
for f in sorted(glob.glob(BD+'/gcse_*.json')):
    if '.bak' in f or 'patch' in f: continue
    bn=os.path.basename(f); d=json.load(open(f))
    for tname,t in d.items():
        if not isinstance(t,dict): continue
        L=loc.get((bn,tname),('?','?','?',tname,'?'))
        objlist=[o.get('id') if isinstance(o,dict) else o for o in (t.get('objectives') or [])]
        objs=set(objlist); concepts=set()
        for tb in (t.get('theory_blocks') or []): concepts.update(tb.get('concept_ids') or [])
        th=[tb['id'] for tb in (t.get('theory_blocks') or []) if tb.get('assets')]
        cur=t.get('curriculum') or {}; cur=cur if isinstance(cur,dict) else {'framework':str(cur)}
        nex=0;probs=[];used_o=set();used_c=set();bad_o=set();bad_c=set();noobj=0
        for arr in ARRAYS:
            for e in (t.get(arr) or []):
                nex+=1
                cls,frag=classify(e)
                st=(e.get('statement') or e.get('stem') or '').replace('\n',' ')
                if cls: probs.append(dict(arr=arr,id=e.get('id'),cls=cls,frag=frag,stmt=st[:400]))
                oids=e.get('objective_ids') or ([e['objective_id']] if e.get('objective_id') else [])
                cids=e.get('concept_ids') or ([e['concept_id']] if e.get('concept_id') else [])
                if not oids: noobj+=1
                for o in oids:
                    (used_o if o in objs else bad_o).add(o)
                for c in cids:
                    (used_c if c in concepts else bad_c).add(c)
        topics.append(dict(course=L[0],unit=L[1],unit_t=L[2],lesson=L[3],hash=L[4],bundle=bn,bkey=tname,nex=nex,
          n_obj=len(objs),obj_sin_ejercicio=sorted(objs-used_o),n_concepts=len(concepts),
          concepts_sin_ejercicio=len(concepts-used_c),theory_assets=th,ej_sin_objetivo=noobj,
          obj_fantasma=sorted(bad_o),concepto_fantasma=sorted(bad_c),
          cur_fw=cur.get('framework'),cur_codes=cur.get('codes'),cur_status=cur.get('status'),probs=probs))
json.dump(dict(topics=topics),open(os.path.expanduser('~/audit/final.json'),'w'))
cc=collections.Counter(p['cls'] for t in topics for p in t['probs'])
print('clases:',dict(sorted(cc.items())))
print('total ejercicios:',sum(t['nex'] for t in topics))
print('lecciones:',len(topics))
print('obj sin ningun ejercicio:',sum(len(t['obj_sin_ejercicio']) for t in topics),'/ objetivos',sum(t['n_obj'] for t in topics))
print('lecciones con algun objetivo sin ejercicio:',sum(1 for t in topics if t['obj_sin_ejercicio']))
print('ejercicios sin objective_ids:',sum(t['ej_sin_objetivo'] for t in topics))
print('obj_fantasma lecciones:',sum(1 for t in topics if t['obj_fantasma']),'concepto_fantasma lecciones:',sum(1 for t in topics if t['concepto_fantasma']))
print('curriculum status:',collections.Counter(t['cur_status'] for t in topics))
print('frameworks:',collections.Counter(t['cur_fw'] for t in topics))
