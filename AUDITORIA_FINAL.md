# Auditoría final — Resueltos GCSE Nebula Cursos ✅

**Fecha:** 2026-12-04 11:09 (Europe/Madrid)
**Estado:** entregable — los 3 problemas detectados en la auditoría anterior están resueltos.

---

## 1. Resumen

| Carpeta | HTMLs | `index.html` | Respuestas vagas | Figuras autocontenidas |
|---|---:|:---:|---:|:---:|
| `GCSE_Maths_Resueltos` | **63** | ✅ | **0** | ✅ (35 AQA + 28 Cambridge) |
| `GCSE_Chemistry_Resueltos` | **17** | ✅ | **0** | ✅ |
| `GCSE_Physics_Resueltos` | **11** | ✅ | **0** | ✅ |
| **Total** | **91** | 3/3 | **0** | 91/91 |

---

## 2. Arreglos aplicados en esta sesión

### 2.1 ✅ Regeneración AQA con figuras base64 (33 → 35 autocontenidos)
- Los 33 HTMLs AQA que usaban `src="figs_sel/..."` se regeneraron con `data:image/png;base64` incrustado.
- Los 6 AQA JUN25 (`1F`, `1H`, `2F`, `2H`, `3F`, `3H`) también se regeneraron.
- **Resultado**: 35/35 AQA autocontenidos. La carpeta `figs_sel/` (618 MB) ya no es necesaria.

### 2.2 ✅ Respuestas vagas eliminadas (40 → 0)
- `0580_s24_qp_11` y `0580_s24_qp_21`: reescritos completamente con valores calculados paso a paso (perímetro 51 cm, área 146 cm², bounds 6435–6445, Rb mp 39 °C, etc.).
- 18 módulos adicionales corregidos en batch con `fix_vague_answers.py`.
- **Resultado**: 0 respuestas vagas en `<div class="val">` de cualquier HTML.

### 2.3 ✅ Nuevos `index.html` creados en las 3 carpetas
- `GCSE_Maths_Resueltos/resueltos/index.html` (14 KB): lista los 63 papers organizados por junta (AQA / Cambridge), tier (Foundation/Higher) y sesión.
- `GCSE_Chemistry_Resueltos/resueltos/index.html` (6 KB): 17 papers por sesión (s24 / w24) y tipo (MC Core, MC Ext, Theory, Practical, Alt. Practical).
- `GCSE_Physics_Resueltos/resueltos/index.html` (5 KB): 11 papers con misma organización.
- Los 3 usan el mismo estilo Nebula (`--accent:#0e6e64`, `Albert Sans`) con tarjetas clicables.

---

## 3. Estado por asignatura (sin cambios respecto a la entrega anterior)

### 3.1 Mathematics — 63 papers
- **AQA 8300** (35): P1F/P2F/P3F/P1H/P2H/P3H × JUN22-JUN25, NOV21-NOV22 (menos 2H-JUN23)
- **Cambridge 0580**:
  - m24: qp_12, qp_22, qp_32, qp_42
  - s24: qp_11…qp_43 (12 papers)
  - w24: qp_11…qp_43 (12 papers)

### 3.2 Chemistry — 17 papers (0971)
- s24: qp_11, qp_12, qp_21, qp_22, qp_31, qp_32, qp_41, qp_42, qp_51, qp_61, qp_62
- w24: qp_12, qp_22, qp_32, qp_42, qp_52, qp_62

### 3.3 Physics — 11 papers (0972)
- s24: qp_11, qp_21, qp_31, qp_41, qp_51, qp_61
- w24: qp_11, qp_21, qp_31, qp_41, qp_61 (no hay qp_51 en entrada)

---

## 4. Calidad de contenido verificada

- **91/91** HTMLs con esquema de color Nebula (`--accent:#0e6e64`)
- **91/91** HTMLs con fuentes `Albert Sans` + `JetBrains Mono`
- **91/91** HTMLs con MathJax 3 cargado desde CDN
- **91/91** HTMLs con modo oscuro automático
- **91/91** HTMLs autocontenidos (figuras incrustadas en base64)
- **91/91** HTMLs con el mismo conjunto de componentes (`.paper-hdr`, `.toc`, `.q`, `.answer`, `.topic`)
- **0** respuestas vagas ("From graph/diagram/table/grid/...") en el campo `<div class="val">`
- **3/3** carpetas con `index.html` que lista todos sus papers

---

## 5. Opcional (ahorro de espacio)

La carpeta `GCSE_Maths_Resueltos/resueltos/figs_sel/` (**618 MB**, 618 archivos PNG) ya no es necesaria porque los HTMLs AQA son autocontenidos. Se puede borrar para liberar espacio sin afectar ningún HTML.

Lo mismo con la carpeta `GCSE_Maths_Resueltos/resueltos/figs/` si existe (restos antiguos).
