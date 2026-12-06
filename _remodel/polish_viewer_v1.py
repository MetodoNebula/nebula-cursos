# Añade chip "Repaso" en el viewer para Exercise Banks
# Idempotente: detecta marcadores y no re-aplica.
import os, shutil, re
from datetime import datetime
P = os.path.expanduser("~/mnt/Nebula_Cursos_Web/index.html")
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
src = open(P, "r", encoding="utf-8").read()
backup = P + f".bak_polish_viewer_{stamp}"
if "/* NEBULA_REPASO_CHIP */" in src:
    print("Ya aplicado; no hago nada.")
    exit(0)
shutil.copyfile(P, backup)

# 1) Añadir CSS justo después de .chip.ext definition (línea donde está)
css_anchor = ".chip.ext{background:#eee5f5;color:#7952a3;margin-bottom:6px}"
css_new = css_anchor + "\n.chip.repaso{/* NEBULA_REPASO_CHIP */background:#fff3e0;color:#9a6d2b;border:1px solid #f0d19b;margin-left:8px;vertical-align:middle;letter-spacing:.2px}"
assert css_anchor in src, "CSS anchor no encontrado"
src = src.replace(css_anchor, css_new, 1)

# 2) Modificar lessonRow para añadir chip cuando titulo contiene "Exercise Bank" o bkey contiene exercise_bank
# Patron del bloque:
orig = """const lessonRow = (l,k) => `<div class="row" tabindex="0" data-go="l-${i}-${j}-${k}">
      <span class="n">${String(l.n).padStart(2,'0')}</span>
      <span class="t">${esc(l.titulo)}</span>
      <span class="meta"><span class="dots" title="dificultad">${dots(l.dificultad)}</span><span>${esc(l.duracion||'')}</span></span></div>`;"""
repl = """const lessonRow = (l,k) => {
    const isBank = /exercise[_ ]?bank/i.test(l.bkey||'') || /exercise bank/i.test(l.titulo||'');
    const chip = isBank ? `<span class="chip repaso" title="${esc('Banco de ejercicios de repaso — reagrupa ejercicios ya vistos en las lecciones de la unidad')}">${esc(LANG==='es'?'Repaso':'Review')}</span>` : '';
    return `<div class="row" tabindex="0" data-go="l-${i}-${j}-${k}">
      <span class="n">${String(l.n).padStart(2,'0')}</span>
      <span class="t">${esc(l.titulo)}${chip}</span>
      <span class="meta"><span class="dots" title="dificultad">${dots(l.dificultad)}</span><span>${esc(l.duracion||'')}</span></span></div>`;
  };"""
assert orig in src, "lessonRow no encontrado"
src = src.replace(orig, repl, 1)
with open(P, "w", encoding="utf-8") as f:
    f.write(src)
print(f"Aplicado. Backup: {backup}")
print(f"Longitud index.html: {len(src)} bytes")
