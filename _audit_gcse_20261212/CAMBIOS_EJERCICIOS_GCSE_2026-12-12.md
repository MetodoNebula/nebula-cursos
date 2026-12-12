# Limpieza de ejercicios GCSE — cambios aplicados

**Fecha:** 2026-12-12 · **Respaldo:** `bundles/_backup_gcse_fix_20261212/` (36 bundles intactos, restauración = copiar encima).

**89 ejercicios modificados** sobre 7.989 revisados. Chemistry 16, Physics 13, Mathematics 60. Ningún ejercicio añadido ni eliminado; los 7.989 IDs siguen siendo los mismos y los 36 JSON validan.

## Qué se ha corregido

**1. Los 22 irresolubles.** Se ha inyectado en el enunciado el dato que vivía en la teoría, tomándolo de la propia figura para que coincida exactamente con la solución ya guardada. Por ejemplo, los 7 de `l-3-1-2` llevan ahora la curva como lista de puntos: $(0,-10)$, $(3,20)$, $(7,20)$, $(15,80)$, $(35,80)$, $(38,110)$ — que son los mismos valores del TikZ de `TH-STATES-03-1`, así que las respuestas (20 °C, 80 °C, $35-15=20$ min) siguen siendo correctas. Los dos de espejo plano de Physics pasaron a coordenadas explícitas, y se reescribieron 4 referencias cruzadas irresolubles (`Q2`, `this bank-3`).

**2. Referencias a figuras que no existen.** Se han eliminado 55 menciones a `Figure X.Y`, `the supplied diagram`, `the graph below` y similares en ejercicios cuyo contenido sí estaba descrito en el texto. Los 6 del banco de Physics (`l-4-10-3`) y el de Chemistry (`l-3-13-4`) eran papers de Cambridge con la figura perdida en la importación.

**3. Referencias cruzadas entre ejercicios.** 12 más, detectadas en el segundo barrido: `in Q1`, `the earlier exercise in this bank`, `the idea above`, `described in this lesson` cuando lo que pedían era un dato concreto.

## Qué se ha dejado como estaba, y por qué

- **Las referencias internas correctas.** `the table below` seguido de la tabla, o `for each statement below` seguido de los apartados a–f, no son un fallo: lo referido se renderiza justo ahí. Son 60 casos y tocarlos solo habría introducido ruido. (En el informe inicial los había contado como "redacción fantasma"; al revisarlos uno a uno no lo eran.)
- **Los enunciados descriptivos.** 41 ejercicios del tipo *"A pathway diagram shows reactants at 120 units, products at 90 units and a peak at 155 units"* describen la figura con todos sus números. Es el patrón correcto y el que ya usaban 630 ejercicios del curso.
- **Las referencias conceptuales a la lección.** Quedan 35 enunciados que dicen *"using the reasoning / the ideas / the series and parallel rules from this lesson"*. No piden ver nada: piden haber estudiado la lección. Tres son recuerdo de contenido concreto y podrían pulirse si quieres (`CH-C04-04-1` — 'the two equations in this lesson'; `EX-C07-02-G2` — 'one real oxide from this lesson'; `CH-STATES-02-1` — 'five changes of state named in this lesson').

## Verificación

Dos detectores independientes sobre los 7.989 ejercicios de los tres cursos:

| Comprobación | Antes | Después |
|---|---:|---:|
| Ejercicios irresolubles sin la figura | 22 | **0** |
| Referencias a figura o dato de la teoría | 15 | **0** |
| `Figure X.Y` sin figura adjunta | 6 | **0** |
| `the supplied diagram` sin diagrama | 4 | **0** |
| Referencias cruzadas irresolubles (`Q2`, `bank-3`, `previous exercise`) | 7 | **0** |
| Ejercicios con `assets` propios y figura correcta | 235 | 235 |
| JSON válidos / IDs conservados | 36 / 7.989 | **36 / 7.989** |

Las 15 referencias `Figure X.Y` que **sí** tienen su SVG adjunto (banco de Chemistry `l-3-13-4`) se han dejado intactas: ahí la figura existe y se renderiza.

## Rutas para revisar

Las pestañas son `-ejercicios` (incluye resueltos, guiados, examen y challenge) y `-test` (MCQ).

| Ruta | Qué mirar |
|---|---|
| `/#l-3-1-2-ejercicios` | el caso que reportaste: 6 ejercicios con la curva ahora en el enunciado |
| `/#l-3-1-2-test` | el MCQ de la misma lección (`MCQ-STATES-03-4`) |
| `/#l-2-9-6-ejercicios` | Histograms: datos de plantas y de la biblioteca inyectados (3) |
| `/#l-2-9-5-ejercicios` | Cumulative Frequency: tabla de alturas y curva del gimnasio (4) |
| `/#l-2-8-1-ejercicios` | Relative Frequency: tabla de frecuencias relativas del dado |
| `/#l-4-6-2-ejercicios` | espejo plano con coordenadas en vez de ‘the supplied diagram’ |
| `/#l-4-10-3-ejercicios` | banco de Physics: 6 papers sin `Figure X.Y` |
| `/#l-2-2-20-ejercicios` | banco de Álgebra: 33 cambios, los más visibles los ‘Plot the graph… then solve’ |
| `/#l-2-9-7-ejercicios` | Statistics: datos de las pilas A y B inyectados |
| `/#l-3-2-5-ejercicios` | tabla de evidencias de las cuatro estructuras, ahora en el enunciado |
| `/#l-2-1-1-ejercicios` | `EX-NUM-02-S12`: ahora pide dibujar $y=x^2$ y leer de su propia gráfica |
| `/#l-3-13-4-ejercicios` | banco de Chemistry: `Figure 5.1` eliminada (el resto conserva su SVG) |


## Segunda vuelta: figura propia en lugar de datos en el enunciado

Volcar los puntos de la curva en el texto resolvía la dependencia pero destruía el ejercicio: en una pregunta de *leer* una
gráfica, dar los valores ya leídos la convierte en aritmética. Los 13 ejercicios cuya tarea real era leer una figura tienen
ahora **figura propia en SVG**, en el mismo estilo que los 52 assets dibujados a mano que ya había en el repositorio, y
**varias preguntas sobre ella**.

**`l-3-1-2` — curvas de calentamiento y enfriamiento (5 figuras).** Cada ejercicio lleva una curva distinta (sustancias X, Y,
Z, W y una sin nombre para el de examen), ninguna igual a la de la teoría, con las cinco secciones rotuladas A–E. Las preguntas
pasan de una a varias: punto de fusión, punto de ebullición, duración de cada meseta con su resta, qué sección es líquido solo,
en cuáles coexisten dos estados. El de examen conserva sus 4 marcas de descripción y suma dos lecturas (6 marcas en total).

**Estadística y probabilidad (7 figuras).**

| Ejercicio | Figura nueva | Preguntas |
|---|---|---|
| `EX-STA-06-S4` | curva de frecuencia acumulada, 50 alturas | mediana, percentil 90, cuántos > 175 cm, RIC |
| `EX-STA-06-G2` | curva del gimnasio, 60 socios | mediana y RIC, con pistas |
| `EX-STA-06-G3` | la misma curva | cuántos > 40 años (lectura inversa + resta) |
| `EX-STA-07-S6` | histograma de la biblioteca | nº entre 30 y 50, nº > 50 y %, y qué clase tiene más gente aunque no sea la barra más alta |
| `EX-PROB-02-S11` | frecuencia relativa frente a nº de tiradas | mejor estimación, punto más fiable, ¿hay sesgo? |
| `EX-STA-08-043` | dos curvas acumuladas, pilas A y B | cuartiles de cada marca, RIC, cómo se anunciarían |
| `EX-P06-03-B3` y `EX-P06-08-010` | espejo plano sobre cuadrícula de 1 cm | dónde está la imagen, por qué, y qué cambia si se mueve el ojo |

**El MCQ queda fuera.** `renderMcq` no llama a `assetsHtml`, así que la pestaña Test no puede mostrar figuras.
`MCQ-STATES-03-4` se dejó como pregunta conceptual sin gráfica.

Las figuras se generan con `~/fig/gen.py` y `~/fig/gen2.py` (en el equipo), revisadas una a una en el navegador antes de
incrustarlas. Vista rápida sin levantar el servidor: `preview_l312.html` y `preview_rest.html`, en esta misma carpeta.

| Comprobación final | Resultado |
|---|---|
| Ejercicios con figura propia | 235 → **248** |
| Volcados de datos en ejercicios de leer figura | **0** |
| Referencias externas no resolubles | **0** |
| JSON válidos / IDs conservados | **36 / 7.989** |

## Pendiente (no es del tipo que pedías arreglar)

Sigue abierto lo de trazabilidad del temario, que es independiente de esto: 2.658 ejercicios sin `objective_ids`, 107 objetivos sin ejercicio, 50 lecciones sin códigos de syllabus, 15 con IDs huérfanos, y la decisión de fondo sobre si Chemistry y Physics son Cambridge 0654/0973 (Co-ordinated) o 0971/0972 (separate sciences, que es lo que hay en `entrada/`).

---

Detalle por ejercicio: `cambios_aplicados.json`. Diagnóstico original: `AUDITORIA_EJERCICIOS_GCSE_2026-12-12.md`.
