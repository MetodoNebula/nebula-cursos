# Auditoría de ejercicios — cursos GCSE

**Fecha:** 2026-12-12 · **Alcance:** GCSE Mathematics, GCSE Chemistry, GCSE Physics · 250 lecciones, 7989 ejercicios (exercises + guided + exam + challenge + MCQ) revisados sobre los bundles de `bundles/`.

**Dos preguntas auditadas:** (1) ¿se puede resolver cada ejercicio sin ver nada de la pestaña Teoría? (2) ¿está cada ejercicio anclado al temario de la lección?

## Veredicto

El problema que detectaste es real pero **acotado**: 22 ejercicios son literalmente irresolubles y 104 más llevan una redacción que menciona una figura que no existe, aunque los datos sí estén en el enunciado. Frente a eso, **630 ejercicios ya usan el patrón correcto** (describen la gráfica en palabras o piden al alumno que la dibuje a partir de datos dados). Es decir: el estándar bueno ya existe en el curso, pero no se aplicó de forma uniforme.

El agravante es estructural: en el visor, **Teoría y Ejercicios son pestañas distintas** (`TABS_I18N` en `index.html`). Cualquier enunciado que diga *"in this lesson"*, *"the idea above"* o *"the graph below"* apunta a algo que el alumno **no tiene delante** mientras resuelve. No es un matiz de estilo: rompe el ejercicio.

## 1. Resumen por curso

| Curso | Lecciones | Ejercicios | Irresolubles | Redacción fantasma |
|---|---:|---:|---:|---:|
| GCSE Mathematics | 99 | 5185 | 12 | 85 |
| GCSE Chemistry | 80 | 1321 | 8 | 5 |
| GCSE Physics | 71 | 1483 | 2 | 14 |
| **Total** | **250** | **7989** | **22** | **104** |

## 2. El caso que señalaste: `#l-3-1-2-ejercicios`

GCSE Chemistry › U01 States of Matter › *What heating and cooling curves mean*. La lección tiene **20 ejercicios y 7 están roscados a dos curvas que viven en la teoría** (`TH-STATES-03-1`, `TH-STATES-03-4`). Es la lección más dañada del conjunto:

```
EX-STATES-03-S1   «Using the heating curve, state (a) the melting point, (b) the boiling point...»
EX-STATES-03-S3   «Using the cooling curve, ... the section from 0 to 3 minutes»
EX-STATES-03-G1   «Using the heating curve, ... the section from 36 to 38 minutes»
EX-STATES-03-G3   «Using the cooling curve, ... the section from 24 to 30 minutes»
EXAM-STATES-03-1  «Using the heating curve in this lesson, ... between 3 and 7 minutes»
MCQ-STATES-03-4   «On the heating curve in this lesson, which section shows liquid only...»
CH-STATES-03-2    «The heating curve below shows...» (no hay curva; y el apartado (a) pide dibujar una)
```
Los tramos (*36 a 38 min*, *3 a 7 min*) son valores que solo se pueden leer en una gráfica concreta: no hay forma de contestar ni razonando. `EXAM-STATES-03-3` es el único de esa lección que **trae su propia figura** (SVG incrustado en el ejercicio): la prueba de que el formato correcto ya está soportado y solo hay que aplicarlo al resto.

## 3. Ejercicios irresolubles (arreglo obligatorio)

Verificados uno a uno. `INYECTAR_DATOS` = meter la tabla/valores en el propio enunciado; `BORRAR_REFERENCIA` = basta eliminar la frase fantasma; `CREAR_FIGURA` = necesita SVG propio; `REESCRIBIR` = la referencia cruzada no se puede resolver.

| Curso | Lección | ID | Bloque | Acción | Motivo |
|---|---|---|---|---|---|
| Chemistry | `l-3-1-2` What heating and cooling curves me | `EX-STATES-03-S1` | exercises | **INYECTAR_DATOS** | Pide leer punto de fusion, ebullicion y duracion de la meseta de una curva que solo existe en la pestana Teoria. |
| Chemistry | `l-3-1-2` What heating and cooling curves me | `EX-STATES-03-S3` | exercises | **INYECTAR_DATOS** | Se refiere al tramo 0-3 min de la curva de enfriamiento de la teoria. |
| Chemistry | `l-3-1-2` What heating and cooling curves me | `EX-STATES-03-G1` | guided_exercises | **INYECTAR_DATOS** | Tramo 36-38 min de una curva ausente. |
| Chemistry | `l-3-1-2` What heating and cooling curves me | `EX-STATES-03-G3` | guided_exercises | **INYECTAR_DATOS** | Tramo 24-30 min de una curva ausente. |
| Chemistry | `l-3-1-2` What heating and cooling curves me | `EXAM-STATES-03-1` | exam_questions | **INYECTAR_DATOS** | 'the heating curve in this lesson', tramo 3-7 min. |
| Chemistry | `l-3-1-2` What heating and cooling curves me | `MCQ-STATES-03-4` | mcq | **INYECTAR_DATOS** | 'On the heating curve in this lesson, which section...' sin curva ni secciones etiquetadas. |
| Chemistry | `l-3-1-2` What heating and cooling curves me | `CH-STATES-03-2` | challenge_questions | **BORRAR_REFERENCIA** | Abre con 'The heating curve below shows...' y no hay curva; ademas (a) pide dibujar una curva tipica, asi que la frase inicial sobra y contradice. |
| Chemistry | `l-3-2-5` Metallic bonding and structure com | `EXT-C02-06-1` | exercises | **INYECTAR_DATOS** | 'Using the evidence table from this lesson': la tabla de evidencias vive en la teoria. |
| Physics | `l-4-6-2` Reflection and plane-mirror images | `EX-P06-03-B3` | exercises | **CREAR_FIGURA** | Espejo plano con puntos A,B,C,D,E descritos en prosa ('roughly directly beneath'): la geometria no se puede reconstruir sin el dibujo. |
| Physics | `l-4-6-7` Exercise Bank (Cambridge IGCSE Cou | `EX-P06-08-010` | exercises | **CREAR_FIGURA** | Duplicado del anterior, mismo problema. |
| Mathematics | `l-2-1-1` Powers and Roots | `EX-NUM-02-S12` | exercises | **INYECTAR_DATOS** | 'Use the graph of y=x^2 in this lesson to estimate sqrt(6)': la grafica esta en Teoria. |
| Mathematics | `l-2-2-16` Graphs of Functions | `EX-ALG17-S5` | exercises | **REESCRIBIR** | 'The graph of y=x^2-2x-3 from this lesson is drawn. Use it to solve...': no esta dibujada en Ejercicios. |
| Mathematics | `l-2-8-1` Relative and Expected Frequency | `EX-PROB-02-S11` | exercises | **INYECTAR_DATOS** | Da los numeros de tiradas pero NO las frecuencias relativas, que es justo lo que habria que leer en la grafica de la teoria. |
| Mathematics | `l-2-9-5` Cumulative Frequency Diagrams | `EX-STA-06-S4` | exercises | **INYECTAR_DATOS** | 'the heights data from the idea above': los datos estan en la teoria. |
| Mathematics | `l-2-9-5` Cumulative Frequency Diagrams | `EX-STA-06-G3` | guided_exercises | **INYECTAR_DATOS** | 'same gym curve as the idea above (points as given)': los puntos estan en G2, no en este enunciado. |
| Mathematics | `l-2-9-6` Histograms | `EX-STA-07-S5` | exercises | **INYECTAR_DATOS** | 'the plant-height data in the idea above' sin datos. |
| Mathematics | `l-2-9-6` Histograms | `EX-STA-07-S6` | exercises | **INYECTAR_DATOS** | 'Use the library histogram of this lesson' sin histograma ni tabla. |
| Mathematics | `l-2-9-6` Histograms | `CH-STA-07-1` | challenge_questions | **INYECTAR_DATOS** | 'the 150 library visitors from this lesson' sin la distribucion. |
| Mathematics | `l-2-9-7` Exercise Bank (Cambridge IGCSE Cou | `EX-STA-08-043` | exercises | **INYECTAR_DATOS** | Depende de los datos del ejercicio anterior y de 'las graficas de frecuencia acumulada' que no existen. |
| Mathematics | `l-2-2-20` Exercise Bank (Cambridge IGCSE Cou | `EX-ALG-21-223` | exercises | **REESCRIBIR** | 'on the same graph as in Q2': el banco no numera los ejercicios como Q1/Q2, la referencia es irresoluble. |
| Mathematics | `l-2-2-20` Exercise Bank (Cambridge IGCSE Cou | `EX-ALG-21-337` | exercises | **REESCRIBIR** | 'from Q1 and from the earlier exercise in this bank-3': referencia corrupta. |
| Mathematics | `l-2-2-20` Exercise Bank (Cambridge IGCSE Cou | `EX-ALG-21-507` | exercises | **REESCRIBIR** | El apartado (a) pide leer un tiempo en la grafica, pero el dato (40 m / 4 s) solo aparece en (b): (a) es irresoluble tal y como esta. |

## 4. Redacción fantasma (104 ejercicios)

Aquí **los datos sí están** en el enunciado, pero el texto afirma que hay una figura o tabla que el alumno no ve (*"the table below"*, *"Figure 5.1 shows"*, *"the supplied diagram"*, *"given above"*). Son resolubles, pero generan exactamente la sensación que describes al revisarlos: el enunciado miente. Lista completa en `_audit_gcse_20261212/fix_list.json` → `redaccion`. Concentración por bloque:

| Lección | Afectados |
|---|---:|
| `l-2-2-20` Exercise Bank (Cambridge IGCSE Coursebook) | 40 |
| `l-2-9-7` Exercise Bank (Cambridge IGCSE Coursebook) | 15 |
| `l-4-10-3` Exercise Bank (Cambridge IGCSE Coursebook) | 6 |
| `l-2-1-17` Exercise Bank (Cambridge IGCSE Coursebook) | 6 |
| `l-2-7-4` Exercise Bank (Cambridge IGCSE Coursebook) | 6 |
| `l-2-8-4` Exercise Bank (Cambridge IGCSE Coursebook) | 4 |
| `l-2-4-8` Exercise Bank (Cambridge IGCSE Coursebook) | 3 |
| `l-4-3-2` Springs, extension and proportionality | 2 |
| `l-2-2-15` Graphs in Practical Situations | 2 |
| `l-2-2-16` Graphs of Functions | 2 |
| `l-2-9-6` Histograms | 2 |
| `l-3-5-1` Reaction pathways, ΔH and activation energy | 1 |

Casos tipo, por si quieres ver el patrón:

- `EXAM-CREV-01-020` — *"Figure 5.1 shows an early airship…"*: la figura no existe, pero las preguntas son sobre partículas subatómicas. Sobra la referencia.
- `EX-P05-06-B1` / `EX-P05-07-016` — *"the supplied diagram"* y acto seguido describe la foto entre paréntesis. Basta con quitar la referencia y dejar la descripción.
- `EXAM-ALG-21-043` — *"two equations from the information given above"*: la información está en la propia frase anterior.
- 15 ejercicios de `l-2-9-7` (Statistics Exercise Bank) dicen *"the table below"* y **traen la tabla en Markdown**: solo hay que cambiar la frase.

## 5. El patrón que sí funciona (no tocar)

630 ejercicios mencionan gráficas, diagramas o tablas y son autosuficientes. Dos recetas, ambas válidas:

1. **Describir la figura en palabras con todos los números.** *"A distance–time graph is a straight line from (0,0) to (3,45), with time in hours and distance in km. Find the speed."*
2. **Pedir al alumno que la construya** a partir de datos dados, y luego usarla. *"Draw a graph of y=2^x for −2≤x≤5. Use your graph to find approximate solutions to 2^x=20."*

Esa segunda receta es además el estilo real de Cambridge/AQA, así que no conviene eliminarla: el alumno **debe** practicar el dibujo. La regla no es "sin gráficas", es **"sin gráficas que el alumno no tenga o no pueda construir"**.

## 6. Coherencia con el temario

Aquí el problema no es de contenido sino de **trazabilidad**, y se concentra casi por completo en las lecciones tipo *Exercise Bank* y en las de *Foundations*.

- **2658 de 7989 ejercicios (33%) no declaran `objective_ids`**, así que no hay forma automática de comprobar que cubren el temario. Por curso: Chemistry 15 %, Mathematics 35 %, Physics 46 %. Las 9 *Exercise Bank* de Matemáticas acumulan el grueso: `l-2-2-20` tiene **675/675** ejercicios sin objetivo y `l-2-1-17` **582/624**.
- **107 de 743 objetivos de aprendizaje no tienen ni un ejercicio asociado**, repartidos en 47 lecciones. Las 6 lecciones de *U00 Foundations* de Physics tienen el 100 % de sus objetivos sin ejercicio vinculado.
- **50 lecciones no declaran códigos de temario** (`curriculum.codes` vacío): las 13 *Exercise Bank* de Chemistry, las 10 de Physics, las 9 de Mathematics, las 6 de *Foundations* de Physics, las 4 de *Revision* de Chemistry y las 6 de *AQA Papers*. Sin código no se puede auditar el encaje con el syllabus.
- **15 lecciones apuntan a IDs que no existen** en su propia lección: 12 con `objective_ids` huérfanos (p. ej. `l-4-1-5` → `LO-MOTION-02-2`, que pertenece a otra lección) y 9 con `concept_ids` huérfanos (`l-2-1-17` tiene 27 conceptos inexistentes). Son restos de haber movido ejercicios entre lecciones.
- **Marcos de referencia mezclados.** Chemistry declara *Cambridge IGCSE Co-ordinated Sciences 0654* en sus 80 lecciones; Physics declara *IGCSE (9–1) Co-ordinated Sciences Double Award 0973* en 65 y un genérico `GCSE/IGCSE` en 6. Pero los papers de `entrada/` son **0971 (Chemistry)** y **0972 (Physics)**, que son *separate sciences*, no Co-ordinated. En Matemáticas conviven *Cambridge 0580* (93 lecciones) y *AQA 8300* (6). Decide si el curso es Cambridge Co-ordinated, Cambridge separate o AQA: ahora mismo el temario declarado y el material de examen no son el mismo syllabus.
- 68 ejercicios se declaran explícitamente fuera de temario (*"not in the 0580 syllabus"*, *"Extension — not examined"*) y 35 van marcados `[Supplement]`. Eso **no es un defecto**: está etiquetado y es honesto. Solo conviene que el visor los filtre por nivel.

## 7. Qué haría, por orden

1. **Los 22 irresolubles.** 15 se arreglan metiendo los datos en el enunciado, 4 reescribiendo la referencia cruzada, 2 creando un SVG propio y 1 borrando una frase. `l-3-1-2` concentra 7, así que empezaría por ahí.
2. **Los 104 de redacción.** Es un pase casi mecánico sobre `statement`: eliminar *"below / above / supplied / Figure X.Y / in this lesson"* cuando los datos ya están. Riesgo bajo, mejora inmediata de la percepción.
3. **Regla editorial para el generador**, que es lo que evita la reincidencia: un ejercicio es válido si y solo si (a) trae su propio `assets`, (b) describe la figura con todos sus números, o (c) pide al alumno construirla con datos dados. Prohibir en `statement` toda referencia a la teoría o a otro ejercicio.
4. **Trazabilidad.** Poblar `objective_ids` en los Exercise Bank y limpiar los IDs huérfanos antes de volver a auditar cobertura.
5. **Decidir el syllabus** de Chemistry y Physics (0654/0973 vs 0971/0972) y alinear `curriculum.framework` con los papers de `entrada/`.

---

Datos de apoyo: `_audit_gcse_20261212/fix_list.json` (lista de IDs con acción por ejercicio) y `_audit_gcse_20261212/auditoria.py` (script reproducible).
