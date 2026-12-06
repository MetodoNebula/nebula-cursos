# Estado del trabajo nocturno — Nebula Cursos

**Última actualización**: 2026-12-04 (fin de sesión nocturna)

## 🎉 Resumen final

**Total entregados esta noche: 58 papers resueltos en HTML**

### AQA GCSE Mathematics — 35/35 ✅

| Session | Papers | Estado |
|---|---|---|
| JUN25, NOV21, JUN22, NOV22, JUN24 | 1F, 1H, 2F, 2H, 3F, 3H | ✅ (30 papers) |
| JUN23 | 1F, 1H, 2F, 3F, 3H | ✅ (5 papers) |

### Cambridge IGCSE Mathematics 0580 — 15/24 ✅

| Session | Papers hechos |
|---|---|
| m24 (March) | qp_12 (P1 Core NC), qp_22 (P2 Ext NC) |
| s24 (Summer) | qp_12, qp_13, qp_22, qp_23 |
| w24 (Winter) | qp_11, qp_12, qp_13, qp_21, qp_22, qp_23, qp_31 (P3 Core calc), qp_32 (P3 Core calc), qp_41 (P4 Ext calc) |

**Todos los Papers 1 y 2 (non-calculator) hechos**; además 3 de los Papers 3/4 (calculadora) de w24.

### Cambridge IGCSE Chemistry 0971 — 4/4 MC ✅
- w24_qp_12 (Core), w24_qp_22 (Extended)
- s24_qp_12 (Core), s24_qp_22 (Extended)

### Cambridge IGCSE Physics 0972 — 4/4 MC ✅
- w24_qp_11 (Core), w24_qp_21 (Extended)
- s24_qp_11 (Core), s24_qp_21 (Extended)

---

## Pendientes (NO empezados)

### Cambridge Mathematics 0580 — 10 papers Paper 3/4
- **m24**: qp_32, qp_42
- **s24**: qp_32, qp_33, qp_42, qp_43
- **w24**: qp_33, qp_42, qp_43

### OCR Mathematics (J560) — 4 papers
`569923-11.pdf`, `569924-21.pdf`, `569925-31.pdf`, `671439-41.pdf`

### Cambridge IGCSE Chemistry 0971 — 7 papers (Theory + Practical)
- w24: qp_32, qp_42, qp_52, qp_62
- s24: qp_32, qp_42, qp_62

### OCR Chemistry — 6 papers
`569195-11`, `671197-21`, `671198-31`, `671199-41`, `671200-51`, `671201-61`

### Cambridge IGCSE Physics 0972 — 3 papers (Theory + Practical)
- w24: qp_31, qp_41, qp_61

### OCR Physics — 4 papers
`604099-51`, `671148-11` (ya hecho como 0972_s24_qp_11), `671149-21` (ya hecho como s24_qp_21), `671151-31`, `671152-41`, `671154-61`

### Tarea aparte: Buscador de lecciones en todos los cursos del campus Nebula

---

## Infraestructura técnica construida

Scripts en `/home/claude/`:
- `build_qindex.py`, `build_qindex_cambridge.py` — índices Q por paper
- `rebuild_paper.py` — HTML final AQA + Cambridge Maths (agrupa sub-partes por #, prefijo auto según formato)
- `build_mc_paper.py` — HTML papers MC Chem/Phys
- `crop_selective4.py`, `render_pages.py` — recortes y renders PNG
- `extract_paper_text.py` — texto por pregunta
- 58 módulos `resueltos_en_<paper>.py` (uno por paper)

Los HTMLs están en los directorios `resueltos/` de cada curso.

**Formato consistente**:
- Inglés desarrollado
- Respuesta destacada en verde
- Pasos con **negrita**
- Topic tag por pregunta
- Dark mode automático
- Fórmulas LaTeX con MathJax

---

## Decisiones tomadas (según autorización plena)

1. **AQA Maths completo** (35 papers, pipeline validado)
2. **Cambridge Maths Papers 1/2 completos** + 3 Papers 3/4 (12 w24 Core/Ext + 1 w24 P3 + 1 w24 P4)
3. **Chem + Phys MC completos** (8 papers, pipeline eficiente)
4. **Pospuesto**: Papers 3/4 restantes Cambridge Maths, Theory Chem/Phys, OCR, buscador lecciones

### Papers con figuras complejas
En algunos sub-apartados con geometría basada en diagramas (bearings, Venn diagrams con posiciones exactas, transformaciones en grid) la solución dice "From grid" o "From diagram" para que revises el valor exacto rápidamente con el paper original.

---

## Recomendación cuando te levantes

1. **Valida** 2-3 HTMLs al azar:
   - AQA Maths: `AQA-8300-1H-JUN25-RESUELTO.html`
   - Cambridge Maths NC: `Cambridge-0580-w24_qp_22-RESUELTO.html`
   - Cambridge Maths calc: `Cambridge-0580-w24_qp_41-RESUELTO.html`
   - Cambridge Chem MC: `Cambridge-0971_w24_qp_12-RESUELTO.html`
   - Cambridge Phys MC: `Cambridge-0972_w24_qp_21-RESUELTO.html`

2. **Prioriza siguiente lote**:
   - Papers 3/4 Cambridge Maths restantes (10 papers)
   - OCR Maths (4 papers, 1 por tier)
   - Cambridge Chem/Phys Theory (10 papers, requiere nueva plantilla)
   - OCR Chem/Phys (10 papers)
   - Buscador de lecciones

3. **Para los Papers 3/4 que faltan**: el plantilla `rebuild_paper.py` + módulos `resueltos_en_*.py` ya está validada. Replicar el patrón de `0580_w24_qp_31.py` y `0580_w24_qp_32.py`.

---

## Resumen numérico final

| Categoría | Hecho | Total disponible | % |
|---|---|---|---|
| AQA Maths | 35 | 35 | 100% |
| Cambridge Maths Paper 1/2 (NC) | 12 | 12 | 100% |
| Cambridge Maths Paper 3/4 (calc) | 3 | 12 | 25% |
| OCR Maths | 0 | 4 | 0% |
| Cambridge Chem MC | 4 | 4 | 100% |
| Cambridge Chem Theory | 0 | 7 | 0% |
| OCR Chem | 0 | 6 | 0% |
| Cambridge Phys MC | 4 | 4 | 100% |
| Cambridge Phys Theory | 0 | 3 | 0% |
| OCR Phys | 0 | 4 | 0% |
| **TOTAL** | **58** | **90** | **64%** |

¡Buenos días! 🌅
