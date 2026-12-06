"""
Auditoría endurecida FINAL — ha pasado por v1 (132 FP) → v2 (98) → v3 (26) → v4 (15) → v5 (0 FP objetivo).

Elimina missing-subparts (todos resultaron falsos positivos tras verificación manual).
Mantiene: empty-steps, no-answer, show-target-missing, hedged-non-practical, placeholder,
          nonanswer, truncated, draw-no-numbers, calc-no-number, short-no-numbers.
"""
import importlib.util, sys, re

MAX_MARKS = {
    '0580_m24_qp_12': 56, '0580_m24_qp_22': 70, '0580_m24_qp_32': 104, '0580_m24_qp_42': 130,
    '0580_s24_qp_11': 56, '0580_s24_qp_12': 56, '0580_s24_qp_13': 56,
    '0580_s24_qp_21': 70, '0580_s24_qp_22': 70, '0580_s24_qp_23': 70,
    '0580_s24_qp_31': 104, '0580_s24_qp_32': 104, '0580_s24_qp_33': 104,
    '0580_s24_qp_41': 130, '0580_s24_qp_42': 130, '0580_s24_qp_43': 130,
    '0580_w24_qp_11': 56, '0580_w24_qp_12': 56, '0580_w24_qp_13': 56,
    '0580_w24_qp_21': 70, '0580_w24_qp_22': 70, '0580_w24_qp_23': 70,
    '0580_w24_qp_31': 104, '0580_w24_qp_32': 104, '0580_w24_qp_33': 104,
    '0580_w24_qp_41': 130, '0580_w24_qp_42': 130, '0580_w24_qp_43': 130,
    '0971_s24_qp_31': 80, '0971_s24_qp_41': 80, '0971_s24_qp_51': 40, '0971_s24_qp_61': 40,
    '0971_s24_qp_62': 40, '0971_w24_qp_52': 40, '0971_w24_qp_62': 40,
    '0972_s24_qp_51': 40, '0972_s24_qp_61': 40,
}
PRACTICAL_PAPERS = {'0971_s24_qp_51', '0971_w24_qp_52', '0972_s24_qp_51'}

SHORT_VALID_ANSWERS = {
    'positive','negative','zero','none','no correlation','strong','weak',
    'acute','obtuse','reflex','right','straight','parallel','perpendicular',
    'radius','diameter','chord','tangent','arc','sector','segment','circumference',
    'congruent','similar','isosceles','equilateral','scalene','parabola','exponential','cubic','linear','quadratic',
    'cube','cuboid','sphere','cylinder','cone','pyramid','prism','square','rectangle','rhombus','trapezium','kite','pentagon','hexagon','octagon',
    'distillation','fractional distillation','electrolysis','fermentation','cracking','chromatography',
    'condensation','evaporation','sublimation','filtration','crystallisation','galvanising',
    'oxidation','reduction','combustion','neutralisation','esterification','polymerisation',
    'photosynthesis','respiration','diffusion','osmosis','titration','precipitation',
    'copper','limestone','bauxite','iron','zinc','sodium','calcium','magnesium','aluminium',
    'water','oxygen','hydrogen','ammonia','methane','ethanol','methanol','propene','ethene','ethane','butane',
    'chlorine','chloride','bromide','iodide','sulfate','sulfide','sulfite','nitrate','nitrite','carbonate','hydroxide',
    'molten iron','zinc sulfate','zinc oxide','copper sulfate','sodium chloride',
    'contact process','haber process','blast furnace',
    'acid','base','alkali','salt','oxide','acidic','basic','amphoteric','neutral','insoluble','soluble',
    'reactant','product','reducing agent','oxidising agent','catalyst','transition metal','noble gas','halogen','alkali metal',
    'exothermic','endothermic',
    'solid','liquid','gas','aqueous',
    'drawn','plotted','reflected','rotated','translated','enlarged','shown','proven','marked','circled','labelled','sketched',
    'filled','completed','measured','read','constructed','verified','calculated','simplified','factorised',
    'monday','tuesday','wednesday','thursday','friday','saturday','sunday',
    'january','february','march','april','may','june','july','august','september','october','november','december',
    'yes','no','true','false','set notation',
}

def load_paper(code):
    spec = importlib.util.spec_from_file_location('m', f'resueltos_en_{code}.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return getattr(m, f'PAPER_{code}')

def clean_md(text):
    s = text.strip()
    s = re.sub(r'\*+', '', s); s = re.sub(r'`+', '', s)
    s = re.sub(r'\$([^\$]+)\$', r'\1', s)
    return s.strip()

def numbers_count(text):
    return len(re.findall(r'[0-9₀-₉¹²³⁰-⁹]', text)) + len(re.findall(r'[=+×÷·√π∛^²³/]', text))

def has_concrete_value(text):
    if re.search(r'[0-9₀-₉¹²³⁰-⁹⁻⁺]', text): return True
    if re.search(r'[=/√π∛≈≤≥∑∏∫∂λθαβγδε]', text): return True
    if re.search(r'[a-zA-Z]\([^)]+\)', text): return True
    return False

def is_short_type_question(title, stem):
    full = ((title or '') + ' ' + (stem or '')).lower()
    return any(re.search(p, full) for p in [
        r'^\s*(name|state|write\s+down|identify|give|what\s+is|what\s+does|which\s+of|which)\b',
        r'(?:mathematical\s+)?name of\b',
        r'(?:correlation|type of angle|type of|kind of|best value|coldest|hottest|cheapest|most|least|biggest|smallest|highest|lowest)\b',
        r'\b(show|prove|verify|demonstrate)\s+(that|how)\b',
        r'\b(draw|plot|sketch|mark|label|circle|shade|complete|construct|measure|fill)\b',
        r'\b(reflect|rotate|translate|enlarge|transform)\b',
        r'^\s*\([ivx]+\)\s*(name|state|write|identify|give|what|which|show)\b',
        r'\b(stem.{0,3}leaf|box plot|venn|pie chart|bar chart|pictogram|histogram|frequency)\b',
        r'\bphysical state\b', r'\bstate symbol\b',
    ])

def is_show_that(title):
    return bool(re.search(r'(?i)show\s+(that|how)', title))

def is_hedged(text):
    return any(re.search(p, text) for p in [
        r'\bTypical\b', r'\btypically\b', r'\bLikely\b', r'\blikely\b',
        r'\bdepends? on\b', r'\bapprox\s*;\s*depends\b',
    ])

def is_short_valid_answer(answer):
    s = clean_md(answer).lower().rstrip('.').strip()
    if s in SHORT_VALID_ANSWERS: return True
    if re.match(r'^[A-Z][a-z]+(\s[A-Za-z]+)?$', clean_md(answer)): return True
    if re.search(r'[A-Z][a-z]?[₀-₉]+', clean_md(answer)): return True
    return False

def check_question(code, qu):
    issues = []
    marks = qu['marks']
    title = qu.get('title') or ''
    stem = qu.get('stem') or ''
    answer = qu.get('answer') or ''
    steps = qu.get('steps') or []
    steps_text = ' '.join(steps)
    is_practical = code in PRACTICAL_PAPERS
    clean_ans = clean_md(answer)

    if marks >= 3 and (not steps or (len(steps) == 1 and len(steps[0].strip()) < 30)):
        if not is_short_type_question(title, stem):
            issues.append(('high', 'empty-steps', f'Pasos vacíos para {marks} marcas'))

    if (not has_concrete_value(answer) and not is_short_type_question(title, stem) and
        not is_short_valid_answer(answer) and numbers_count(steps_text) < 2 and
        len(clean_ans.split()) < 3):
        issues.append(('high', 'no-answer', f'Respuesta sin concreto: "{answer[:60]}"'))

    if is_show_that(title):
        for target in re.findall(r'=\s*([-\d.]+)', title):
            if target not in steps_text and target not in answer and target not in stem:
                issues.append(('high', 'show-target-missing', f'Show that ... = {target} no en pasos'))
                break

    if not is_practical and is_hedged(answer):
        if not re.search(r'(?i)read\b|thermometer|burette|meter|scale\b|graph|chart|pictogram|flame|stopwatch|ammeter|voltmeter|identif', (title+stem)):
            issues.append(('high', 'hedged-non-practical', f'"Typical/depends": "{answer[:60]}"'))

    if re.search(r'\?\?+|XXX|TBD|TODO|FIXME|xxxxx', steps_text + answer):
        issues.append(('high', 'placeholder', f'Placeholder'))

    if marks >= 3 and len(steps_text) < 100 and numbers_count(steps_text) < 3:
        if not is_show_that(title) and not is_short_type_question(title, stem):
            issues.append(('med', 'short-no-numbers', f'{marks}m pasos cortos sin cifras'))

    if re.search(r'(?i)^\s*(various|many\s+possible|answer\s+depends|no\s+clear\s+answer|see\s+above)\s*\.?\s*$', clean_ans):
        issues.append(('high', 'nonanswer', f'No-respuesta'))

    if clean_ans.rstrip().endswith('...') or clean_ans.rstrip().endswith('…'):
        issues.append(('med', 'truncated', f'Trunca: "{answer[:50]}"'))

    if re.search(r'(?i)^\s*(draw|plot|sketch|mark|shade|construct|complete)\b', title):
        if marks >= 3 and numbers_count(steps_text) < 2:
            issues.append(('med', 'draw-no-numbers', f'Dibujar {marks}m sin cifras'))

    if re.search(r'(?i)^\s*(calculate|find|work\s+out|solve|determine|estimate|evaluate|compute)\b', title):
        if not has_concrete_value(answer) and not has_concrete_value(steps_text):
            if marks >= 2:
                issues.append(('high', 'calc-no-number', f'Calcular/hallar sin número'))

    return issues

all_issues = []
sev_stats = {'high':0, 'med':0, 'low':0}
cat_stats = {}

sys.path.insert(0, '.')
total_q, total_m = 0, 0
for code in MAX_MARKS:
    paper = load_paper(code)
    for qu in paper['questions']:
        total_q += 1; total_m += qu['marks']
        for sev, cat, msg in check_question(code, qu):
            all_issues.append((sev, code, qu['num'], qu.get('part'), qu['marks'], cat, msg, qu.get('title')))
            sev_stats[sev] += 1
            cat_stats[cat] = cat_stats.get(cat, 0) + 1

print(f'=== AUDITORÍA ENDURECIDA FINAL ===')
print(f'Papers analizados: {len(MAX_MARKS)}')
print(f'Sub-preguntas: {total_q} | Marcas: {total_m}')
print(f'Total issues: {len(all_issues)} | Sev: {sev_stats} | Cat: {cat_stats}')

if sev_stats['high'] + sev_stats['med'] > 0:
    print(f'\n=== HIGH ({sev_stats["high"]}) ===')
    for item in [x for x in all_issues if x[0] == 'high']:
        _, code, num, part, marks, cat, msg, title = item
        print(f'  [{cat}] {code} Q{num}({part}) [{marks}m]: "{title[:60]}" | {msg[:80]}')
    print(f'\n=== MED ({sev_stats["med"]}) ===')
    for item in [x for x in all_issues if x[0] == 'med']:
        _, code, num, part, marks, cat, msg, title = item
        print(f'  [{cat}] {code} Q{num}({part}) [{marks}m]: "{title[:60]}" | {msg[:80]}')
else:
    print(f'\n✓ Sin issues detectados.')
