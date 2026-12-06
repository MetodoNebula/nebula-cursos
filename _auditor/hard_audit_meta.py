"""
META-auditoría: comprueba que la auditoría endurecida no tenga puntos ciegos.
Ejecuta 8 chequeos adicionales que podrían revelar problemas reales no cubiertos.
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

sys.path.insert(0, '.')

# META-1: Marcas totales != marcas del examen
# META-2: Preguntas duplicadas (misma num+part)
# META-3: Pasos que contienen literal "steps", "text", "answer" (variables de código mal expandidas)
# META-4: Pasos que son solo el enunciado repetido
# META-5: Respuestas con "N/A", "n/a", "unknown"
# META-6: Preguntas ≥4 marcas con < 150 chars totales (pasos + answer)
# META-7: Preguntas con la palabra "Error", "error" o "¿?" en answer
# META-8: Caracteres de control o caracteres raros no imprimibles

issues_m1, issues_m2, issues_m3, issues_m4, issues_m5, issues_m6, issues_m7, issues_m8 = [], [], [], [], [], [], [], []

for code, expected in MAX_MARKS.items():
    spec = importlib.util.spec_from_file_location('m', f'resueltos_en_{code}.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    paper = getattr(m, f'PAPER_{code}')

    total = sum(q['marks'] for q in paper['questions'])
    if total != expected:
        issues_m1.append((code, total, expected))

    seen = set()
    for qu in paper['questions']:
        key = (qu['num'], qu.get('part'), qu.get('title', '')[:40])
        if key in seen:
            issues_m2.append((code, qu['num'], qu.get('part'), qu.get('title','')[:40]))
        seen.add(key)

        steps_text = ' '.join(qu.get('steps') or [])
        answer = qu.get('answer') or ''
        stem = qu.get('stem') or ''
        total_content = len(steps_text) + len(answer)

        # M3: variables de código no expandidas
        if re.search(r'\{(steps|text|answer|value|placeholder)\}|%\((\w+)\)|__STEP__|__ANS__', steps_text + answer):
            issues_m3.append((code, qu['num'], qu.get('part'), steps_text[:60]))

        # M4: pasos = stem repetido
        if stem and steps_text and stem.lower().strip() in steps_text.lower():
            # Pero solo marca si los pasos NO añaden nada más
            if len(steps_text) < len(stem) * 1.3:
                issues_m4.append((code, qu['num'], qu.get('part'), f"stem≈steps"))

        # M5: N/A, unknown
        if re.search(r'(?i)\b(n/a|unknown|cannot determine|insufficient data|no data)\b', answer):
            # Pero "no data" podría ser legítimo en algunos contextos
            issues_m5.append((code, qu['num'], qu.get('part'), qu['marks'], answer[:60]))

        # M6: ≥4 marcas con <150 chars de contenido total
        if qu['marks'] >= 4 and total_content < 150:
            issues_m6.append((code, qu['num'], qu.get('part'), qu['marks'], total_content, qu.get('title','')[:50]))

        # M7: Error, "¿?", "?!"
        if re.search(r'Error\b|¿\?|\?!', answer):
            issues_m7.append((code, qu['num'], qu.get('part'), answer[:60]))

        # M8: caracteres de control no imprimibles
        for c in steps_text + answer:
            if ord(c) < 32 and c not in '\n\t':
                issues_m8.append((code, qu['num'], qu.get('part'), f"ord={ord(c)}"))
                break

print(f'=== META-AUDITORÍA ===')
print(f'M1 (cobertura != esperada):      {len(issues_m1)}')
for i in issues_m1[:5]: print(f'    {i}')
print(f'M2 (preguntas duplicadas):       {len(issues_m2)}')
for i in issues_m2[:5]: print(f'    {i}')
print(f'M3 (variables sin expandir):     {len(issues_m3)}')
for i in issues_m3[:5]: print(f'    {i}')
print(f'M4 (pasos=stem repetido):        {len(issues_m4)}')
for i in issues_m4[:5]: print(f'    {i}')
print(f'M5 (N/A, unknown):               {len(issues_m5)}')
for i in issues_m5[:5]: print(f'    {i}')
print(f'M6 (≥4m con <150 chars totales): {len(issues_m6)}')
for i in issues_m6[:10]: print(f'    {i}')
print(f'M7 (Error, ¿?, ?!):              {len(issues_m7)}')
for i in issues_m7[:5]: print(f'    {i}')
print(f'M8 (caracteres de control):      {len(issues_m8)}')
for i in issues_m8[:5]: print(f'    {i}')
