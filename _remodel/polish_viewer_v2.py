# Añade chip "Formato examen" visible en cada exam_question + traducción
import os, shutil, re
from datetime import datetime
P = os.path.expanduser("~/mnt/Nebula_Cursos_Web/index.html")
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
src = open(P, "r", encoding="utf-8").read()
if "/* NEBULA_EXAMSTYLE_CHIP */" in src:
    print("Ya aplicado; no hago nada.")
    exit(0)
shutil.copyfile(P, P + f".bak_polish_viewer2_{stamp}")

# 1) Traducciones (añade después de 'ejercicios:')
dict_anchor_es = "ejercicios:  {es:'Ejercicios',  en:'Exercises'},"
if dict_anchor_es not in src:
    # fallback: anchor sin espacios
    dict_anchor_es = "ejercicios: {es:'Ejercicios', en:'Exercises'},"
dict_new = dict_anchor_es + "\n  formato_examen: {es:'Formato examen', en:'Exam-style'},\n  formato_examen_tt: {es:'Preguntas redactadas al estilo de los papers GCSE, no son copias literales de exámenes reales', en:'Questions written in the style of GCSE papers, not verbatim copies of real exams'},"
assert dict_anchor_es in src, "dict anchor no encontrado"
src = src.replace(dict_anchor_es, dict_new, 1)

# 2) CSS para chip examstyle
css_anchor = ".chip.repaso{/* NEBULA_REPASO_CHIP */"
css_new = ".chip.examstyle{/* NEBULA_EXAMSTYLE_CHIP */background:#e8f0fe;color:#1a5fb4;border:1px solid #c7d7f1;margin-left:8px;vertical-align:middle;letter-spacing:.2px}\n" + css_anchor
assert css_anchor in src, "css anchor repaso no encontrado"
src = src.replace(css_anchor, css_new, 1)

# 3) Modificar el extra del exam_questions en viewEjercicios
orig_extra = "[t('preguntas_examen'), d.exam_questions, e => e.marks ? `<div class=\"marks\">[${e.marks} ${t('puntos')}]</div>` : '', 'eq'],"
repl_extra = "[t('preguntas_examen'), d.exam_questions, e => (e.marks ? `<div class=\"marks\">[${e.marks} ${t('puntos')}] <span class=\"chip examstyle\" title=\"${esc(t('formato_examen_tt'))}\">${esc(t('formato_examen'))}</span></div>` : `<div class=\"marks\"><span class=\"chip examstyle\" title=\"${esc(t('formato_examen_tt'))}\">${esc(t('formato_examen'))}</span></div>`), 'eq'],"
assert orig_extra in src, "orig_extra no encontrado"
src = src.replace(orig_extra, repl_extra, 1)

open(P, "w", encoding="utf-8").write(src)
print(f"Aplicado. Longitud: {len(src)}")
