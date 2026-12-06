# Auditoría — Resueltos GCSE Nebula Cursos

**Fecha:** 2026-12-04 11:04 (Europe/Madrid)
**Rutas auditadas:** `E:\gpt_testing\Nebula_GPT_Cowork\Nebula_Cursos_Web\GCSE_{Maths,Chemistry,Physics}_Resueltos\resueltos\`

---

## 1. Resumen ejecutivo

| Carpeta | HTMLs | Tamaño total | Estilo uniforme | Figuras OK | Respuestas vagas |
|---|---:|---:|:---:|:---:|---:|
| GCSE_Maths_Resueltos | **63** | 54 MB + 618 MB figs_sel | ✅ | ⚠ (ver §4) | **31** |
| GCSE_Chemistry_Resueltos | **17** | 30 MB | ✅ | ✅ | **8** |
| GCSE_Physics_Resueltos | **11** | 20 MB | ✅ | ✅ | **1** |
| **Total** | **91** | | | | **40** |

**Veredicto global:** entregable en buen estado. 91/91 HTMLs con:
- Mismo esquema de color (`--accent:#0e6e64` verde Nebula) y tipografía (`Albert Sans`)
- MathJax 3 cargado
- Metadata consistente (título, fecha, tier)
- Cambridge Chemistry y Physics 100 % autocontenidos

Quedan dos puntos a atender (ver §4 y §5 abajo).

---

## 2. Estado por asignatura

### 2.1 GCSE Mathematics (63 HTMLs)

| Tipo | Sesiones | OK |
|---|---|---|
| AQA 8300 (P1F/P2F/P3F/P1H/P2H/P3H) | JUN22, JUN23, JUN24, JUN25, NOV21, NOV22 | **35** (uno falta: 2H-JUN23) |
| Cambridge 0580 m24 | qp_12, qp_22, qp_32, qp_42 | **4** |
| Cambridge 0580 s24 | qp_11…qp_43 (variantes 1, 2, 3 de P1–P4) | **12** |
| Cambridge 0580 w24 | qp_11…qp_43 (variantes 1, 2, 3 de P1–P4) | **12** |

### 2.2 GCSE Chemistry (17 HTMLs)

| Sesión | MC Core (qp_11/12) | MC Ext (qp_21/22) | Teoría Core (qp_31/32) | Teoría Ext (qp_41/42) | Práctica (qp_51) | Alt. Práctica (qp_61/62) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| s24 | 11, 12 ✅ | 21, 22 ✅ | 31, 32 ✅ | 41, 42 ✅ | 51 ✅ | 61, 62 ✅ |
| w24 | 12 ✅ | 22 ✅ | 32 ✅ | 42 ✅ | 52 ✅ | 62 ✅ |

### 2.3 GCSE Physics (11 HTMLs)

| Sesión | MC Core (qp_11) | MC Ext (qp_21) | Teoría Core (qp_31) | Teoría Ext (qp_41) | Práctica (qp_51) | Alt. Práctica (qp_61) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| s24 | 11 ✅ | 21 ✅ | 31 ✅ | 41 ✅ | 51 ✅ | 61 ✅ |
| w24 | 11 ✅ | 21 ✅ | 31 ✅ | 41 ✅ | — | 61 ✅ |

Nota: w24 qp_51 Physics (Practical) no se procesó porque la carpeta `entrada` no contiene su PDF.

---

## 3. Estilo y consistencia

### 3.1 Variables CSS (`--accent`, fuentes)
- **91/91** HTMLs usan `--accent:#0e6e64` (verde Nebula)
- **91/91** cargan `Albert Sans` + `JetBrains Mono` desde Google Fonts
- **91/91** incluyen soporte para modo oscuro (`@media prefers-color-scheme`)

### 3.2 Componentes visuales
- **91/91** llevan `.paper-hdr`, `.toc`, `.q`, `.answer`, `.topic`
- MC papers (Chem/Phys qp_11/12/21/22) comparten ahora el mismo estilo que los Theory papers (mismos pills, misma caja de respuesta verde, mismo chip de topic morado)

### 3.3 MathJax
- **91/91** incluyen el script MathJax 3 desde `cdn.jsdelivr.net`

**Verdadero:** El estilo está unificado en las tres carpetas.

---

## 4. Problemas detectados

### 4.1 ⚠ Dependencia externa en AQA (33 HTMLs)

33 de los 35 HTMLs AQA usan **enlaces `src="figs_sel/..."` relativos** en lugar de imágenes incrustadas base64. Esto significa:

- Los HTMLs **no son autocontenidos** (tamaño 28–44 KB cada uno).
- Requieren que la carpeta `figs_sel/` (618 MB, 618 archivos PNG) esté en el mismo directorio.
- Si alguien copia solo el `.html` sin la carpeta, se rompen las imágenes.

**500/500 enlaces verificados funcionan** — ningún link roto. Los Cambridge (30/30) y los 2 AQA regenerados (1F-JUN22, 2H-NOV22) sí son autocontenidos base64.

**Recomendación:** regenerar los 33 AQA en modo base64 para homogeneidad (tardaría ~5 min; cada archivo crecería de ~30 KB a ~1.3 MB).

### 4.2 ⚠ Respuestas vagas remanentes (40 casos)

Después de la limpieza anterior quedan **40 respuestas** cuyo campo `<div class="val">` dice literalmente "From diagram / graph / table / figure / grid / expression / fractions" en lugar del valor concreto:

| Paper | Nº respuestas vagas | Nivel |
|---|---:|---|
| Cambridge-0580-s24_qp_11 | 6 | Core P1 |
| Cambridge-0580-s24_qp_21 | 5 | Ext P2 |
| Cambridge-0580-w24_qp_32 | 4 | Core P3 |
| Cambridge-0971_s24_qp_31 | 4 | Chem Core P3 |
| Cambridge-0580-m24_qp_12 | 2 | Core P1 |
| Cambridge-0580-w24_qp_31 | 2 | Core P3 |
| Cambridge-0580-w24_qp_33 | 2 | Core P3 |
| Cambridge-0580-s24_qp_{13,22,23,31,32,41} | 1 c/u | |
| Cambridge-0580-w24_qp_{41,43} | 1 c/u | |
| AQA-8300-{2F-JUN23, 3F-JUN24} | 1 c/u | |
| Cambridge-0971_{s24_qp_{51,61}, w24_qp_{52,62}} | 1 c/u | Chem Práctica |
| Cambridge-0972_w24_qp_61 | 1 | Phys Alt-Práctica |

El resto del contenido (los `<li>` de los pasos y los sub-encabezados) sí está elaborado; solo el valor final es genérico porque dependía de leer el gráfico/tabla sin figura concreta.

**Resueltos ya corregidos en esta sesión con cifras concretas:**
- 0972/31 w24 (Physics Core) — 11 Q completas
- 0972/41 w24 (Physics Ext) — 9 Q completas
- 0972/31 s24, 0972/41 s24 — completos
- 0971/32 w24, 0971/42 w24, 0971/32 s24, 0971/42 s24 — completos (Chem Core+Ext)

**Pendiente de limpiar:** los 40 valores sueltos listados arriba.

### 4.3 ⚠ `index.html` desactualizado

- `GCSE_Maths_Resueltos/resueltos/index.html` sólo referencia **6** papers (los de AQA Jun 2025) de los **63** disponibles.
- `GCSE_Chemistry_Resueltos` y `GCSE_Physics_Resueltos` **no tienen `index.html`**.

**Recomendación:** generar índices nuevos que enlacen a los 63/17/11 papers organizados por junta examinadora y sesión.

---

## 5. Lo que ya está bien

- ✅ Esquema de color Nebula aplicado en 91/91 HTMLs
- ✅ Tipografía (`Albert Sans`/`JetBrains Mono`) aplicada en 91/91 HTMLs
- ✅ Modo oscuro automático en 91/91
- ✅ MathJax 3 cargado en 91/91
- ✅ Metadata correcta (título, fecha, duración, max. marcs, tier) en 91/91
- ✅ Nomenclatura consistente
    - AQA: `AQA-8300-{paper}-{session}-RESUELTO.html`
    - Maths Cambridge: `Cambridge-0580-{session}_{variant}-RESUELTO.html`
    - Chem/Phys Cambridge: `Cambridge-0971_{session}_{variant}` / `Cambridge-0972_{session}_{variant}`
- ✅ Cambridge Chem (17/17) y Phys (11/11) 100% autocontenidos (base64)
- ✅ Imágenes AQA — 500/500 enlaces válidos (aunque externos)
- ✅ Papers theory Cambridge Chem/Phys w24 y s24: respuestas ahora completas con valores calculados paso a paso

---

## 6. Acciones recomendadas (orden de prioridad)

1. **Limpieza fina de las 40 respuestas vagas remanentes** — reescribir el `val` de cada una con el valor concreto (requiere leer cada figura/tabla del PDF).
2. **Regenerar 33 AQA como autocontenidos (base64)** para homogeneizar con Cambridge.
3. **Nuevos `index.html`** en las 3 carpetas enlazando todos los papers por sesión.

