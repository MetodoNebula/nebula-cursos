# Auditoría y mejora de GCSE y Selectividad — 7 de diciembre de 2026

Alcance: **79 bundles, 700 lecciones, 4.378 bloques teóricos y 1.814 figuras**
(GCSE Mathematics, Chemistry y Physics; Selectividad Matemáticas II, Matemáticas
CCSS, Física y Química). Todo el trabajo respeta el esquema que consume el visor:
no se ha alterado ninguna clave, ningún `id`, `type`, `scope`, `concept_ids` ni
`objective_ids`, y `catalog.json` no necesita regenerarse.

Las herramientas quedan en `_audit_20261207/tools/` y los registros en
`_audit_20261207/`. Copias de seguridad de todos los bundles tocados en
`_audit_20261207/backup_bundles/` (los ficheros originales, antes de nada).

---

## 1. Resumen de lo que se ha arreglado

| Frente | Antes | Después |
|---|---|---|
| Solapes texto-gráfica en figuras | 328 | 7 (todos leves) |
| Solapes texto-texto **reales** en figuras | 13 | **0** |
| Figuras con alguna marca geométrica | 146 | 35 (todas artefactos de notación) |
| Frases partidas por una línea en blanco | 1.258 | 6 |
| Fallos que rompen el render del visor | 46 | **0** |
| Bloques con marcado crudo visible (motor real) | 15 | **0** |
| Lecciones sin ninguna incidencia pedagógica | 213 | **318** |
| Lecciones impecables con el criterio endurecido | 181 | **212** |
| Puntuación pedagógica del corpus entero | 1.320 | 770 (−42 %) |
| Puntuación de las 226 lecciones intervenidas | 809 | 259 (−68 %) |

Cifras de intervención: **130 figuras reparadas** (117 con halo y 13 regeneradas),
**941 bloques reescritos**, **63 bloques nuevos de andamiaje**, **1.987 frases
recompuestas** y **115 campos con marcado que el visor no entendía**.

La comprobación final no es una heurística mía: se extrajo el renderizador real
de `index.html` y se pasaron por él **los 4.441 bloques teóricos del corpus**.
Resultado: **0 excepciones y 0 marcado en crudo**. Antes de empezar había 15
bloques que mostraban al alumno `<br>`, `\[`, asteriscos sueltos o filas de tabla
con barras.

---

## 2. Figuras: los solapes visuales

### Cómo se midió

Se escribió un analizador geométrico de los SVG (`tools/svggeom.py`) que
reconstruye la caja de cada etiqueta a partir de los glifos y de las matrices de
transformación, aplana los trazados a polilíneas y aplica un modelo de orden de
pintado. Sobre eso, `tools/figaudit.py` busca tres cosas: etiquetas que se pisan,
etiquetas atravesadas por una línea y etiquetas recortadas por el borde.

El detector se calibró en tres rondas contra figuras renderizadas de verdad,
porque la primera versión daba muchísimos falsos positivos. Las causas fueron:

- `dvisvgm` agrupa el texto por color, no por etiqueta, así que una sola `<g>`
  puede contener tres líneas de pie de figura;
- un descendente (una *q*, una *p*) de una línea roza la línea siguiente y
  encadenaba ambas en una etiqueta gigante;
- los delimitadores estirados (raíces, paréntesis grandes, barras de
  determinante) envuelven su contenido, y eso no es un solape.

### Lo que se ha reparado: 117 figuras

El problema real y masivo era **texto atravesado por líneas**: ejes, asíntotas y
líneas de rejilla cruzando etiquetas. La reparación inserta tras la etiqueta un
halo del color exacto que se ve debajo —compuesto a partir de los rellenos
previos, así que también funciona sobre regiones sombreadas— siguiendo la misma
idea que el estilo de la casa ya usaba para las etiquetas de los ejes. Cuando la
línea se pinta *después* del texto, se repinta la etiqueta encima.

No se mueve nada: la composición que decidió el autor se conserva intacta.
Resultado: **328 → 10 solapes**, y los 10 restantes son leves. Se añadió una
salvaguarda que descarta el halo cuando borraría una etiqueta vecina.

### Lo que NO se ha tocado: 13 solapes texto-texto

Quedan 42 figuras marcadas con solape texto-texto. Se revisaron **una a una**
sobre recortes ampliados (`_audit_20261207/preview_tt/_hoja_*.png`): **29 son
artefactos de notación matemática** y **13 son defectos reales**.

Se probó la reparación automática separando las etiquetas, y se descartó: sobre
seis casos arregló dos y **estropeó tres**, porque despegar los glifos no
recompone una expresión mal maquetada (un determinante con las filas pisadas
sigue leyéndose mal aunque las cifras ya no se toquen). Arreglarlos bien exige
editar el TikZ y recompilar, y en el repositorio conviven dos preámbulos de
estilo incompatibles y sin definición completa, así que regenerar figuras
arriesgaba romper la coherencia visual del conjunto.

El inventario verificado está en `_audit_20261207/solapes_texto_texto.json`, con
qué pasa exactamente en cada una. Los trece:

| Bundle | Figura | Qué ocurre |
|---|---|---|
| fisica / mas | AS-02-5 | el signo menos y el 0 de «−0,5» se montan |
| matematicas / determinantes | AS-MD01-2 | determinante 2×2: la segunda columna sale machacada |
| matematicas / determinantes | AS-MD06-2 | determinante 3×3: la fila central pisa la primera |
| matematicas / matrices | AS-MM07-1 | un «0» suelto cae sobre la palabra «por» |
| matematicas / matrices | AS-MM07-2 | un «1» y un «0» sueltos caen sobre el texto |
| ccss / matrices | AS-MM07-1 | igual que la anterior (gemela CCSS) |
| ccss / matrices | AS-MM07-2 | igual que la anterior (gemela CCSS) |
| ccss / muestreo | AS-MU05-1 | el subíndice de $z_{1-\alpha/2}$ choca con el «2» del eje |
| ccss / muestreo | AS-MU07-5 | el «2» del eje se monta sobre el valor 1,96 |
| ccss / programación lineal | AS-PL02-5 | la etiqueta del punto (0,0) choca con el «1» del eje |
| ccss / programación lineal | AS-PL03-3 | la anotación «f = 2» choca con las marcas 70 y 80 |
| ccss / programación lineal | AS-PL05-2 | la etiqueta del punto (24,0) choca con el «25» del eje |
| quimica / termoquimica | AS-Q04-02-1 | tres números apilados sobre $V_1$ en el eje |

Son trece ediciones de TikZ, no un problema de escala. Es el siguiente paso
natural si se quiere cerrar el frente visual del todo.

---

## 3. El hilo pedagógico

### El diagnóstico

Estructuralmente los cursos ya estaban bien: 622 de 669 lecciones abren con un
bloque de intuición. El problema no era la ausencia del escalón, sino **su
altura**. Se midió con `tools/pedaudit.py`: densidad simbólica de la entrada,
salto de densidad entre bloques consecutivos, fórmulas destacadas sin glosa de
símbolos, muros de texto y cohesión léxica real entre bloques (cuánto vocabulario
reutiliza un bloque del anterior, que es la forma medible de «hilo argumentativo»).

También aquí hubo que recalibrar: la primera versión marcaba el 72 % de las
lecciones por «hilo roto» usando conectores literales, y al leer el contenido
marcado resultaba estar perfectamente hilado. Se sustituyó por solape de
vocabulario.

### La intervención

Se priorizaron **104 lecciones** y se repartieron en 15 paquetes por área. Cada
paquete lo trabajó un agente con un briefing común
(`_audit_20261207/BRIEFING_AGENTES.md`) cuya regla central es **se añade
andamiaje, no se quita rigor**: nunca borrar contenido técnico, nunca simplificar
un resultado, nunca tocar una fórmula o un dato. Si algo está mal explicado, se
explica más largo.

Los agentes no escribieron en los bundles: entregaron parches que se validaron
centralmente (`tools/apply_patches.py`) comprobando que cada `id` existe, que los
`$` cuadran, que no hay sintaxis que el visor no entienda, que no hay lecciones
cruzadas entre paquetes y, sobre todo, que **no se pierde nada**: cada fórmula y
cada número del original tiene que seguir estando en el texto nuevo.

Resultado sobre las 104 lecciones:

| Incidencia | Antes | Después |
|---|---|---|
| Salto brusco de densidad | 61 | 1 |
| Muro simbólico | 50 | 13 |
| Párrafo monolítico | 21 | 1 |
| Fórmula sin glosa de símbolos | 19 | 2 |
| Arranque en frío | 16 | 6 |
| Hilo roto | 70 | 30 |

De 0 lecciones impecables se pasó a 58 de 104. Bajo el criterio **endurecido** de
la segunda pasada, las lecciones intervenidas quedan en 1,53 marcas por lección
frente a 2,11 del resto del corpus.

---

## 4. Un defecto sistémico que no estaba en el encargo

Al revisar el trabajo de los agentes apareció un fallo de generación que afectaba
a todo el corpus y que no tenía que ver con pedagogía: **frases cortadas por la
mitad por una línea en blanco**. El visor convierte cada línea en blanco en un
párrafo nuevo, así que el alumno leía dos trozos sueltos donde había una frase.

Se buscó en los 79 bundles y aparecieron **1.258 casos**. Se recompusieron 1.987
(contando los espejos `content`) con una regla conservadora: solo se unen cuando
el primer trozo acaba en coma, punto y coma o palabra sin terminar y el segundo
empieza en minúscula, y nunca junto a listas, tablas, citas o fórmulas.

En la misma pasada se corrigieron otros defectos de marcado que el visor no
entiende y mostraba literalmente al alumno:

- 53 campos con `<br>` crudo (el visor escapa el HTML) y con `\[ \]`;
- 48 campos con tablas cuyas filas habían quedado en párrafos distintos, de modo
  que el visor nunca veía dos filas seguidas y sacaba las barras como texto;
- 12 campos con **cursiva dentro de negrita**, que la expresión regular del visor
  no admite: un solo `*` dentro de `**…**` desemparejaba el resto del bloque. Se
  reescribió sacando la cursiva fuera (`**a *b* c**` → `**a** *b* **c**`), con lo
  que se conservan los dos énfasis y no cambia ni una palabra.

**El corpus queda con 0 fallos de render**, verificado contra el motor del visor.

---

## 5. Lo que queda abierto

**146 avisos de los agentes** en `_audit_20261207/avisos_agentes.json`. Son cosas
que se detectaron y **no se corrigieron a propósito**, porque tocar contenido
exige tu criterio. Las que más merecen una mirada:

- Posibles erratas de contenido: en GCSE Mensuration, baldosas de 10 cm sobre
  1 m² dan 100 baldosas y el texto dice 10.000; en ondas, la velocidad de la luz
  en el agua aparece como 2,26·10⁸ en un bloque y 2,25·10⁸ en otros tres; en
  química, un Kb de acetato que no cuadra con el redondeo de su propia tabla.
- Huecos de cobertura: objetivos que piden «hemisphere» y «frustum» sin que
  ningún bloque los defina.
- Bloques colocados fuera de orden pedagógico (la deducción de $K_p$ llega
  después de los bloques que la usan). El formato de parche solo permite insertar
  *después* de un bloque, así que reordenar requiere otra herramienta.
- Convenios mezclados: `scope` con CORE/EXTENSION/ADVANCED/EXTENDED, y tipos de
  bloque (`procedure`, `formalization`) fuera de la taxonomía dominante.

Bajo el criterio endurecido quedan 565 lecciones del corpus sin intervenir, con
2,11 marcas de media frente a 1,53 de las intervenidas. No están mal —muchas de
esas marcas son exigencias altas, como pedir glosa de símbolos tras *toda*
fórmula destacada, o cohesión léxica mínima con el bloque anterior— pero ahí está
el siguiente lote si se quiere seguir. En total, 181 de las 669 lecciones pasan
hoy el criterio endurecido sin una sola marca.

Garantías de que no se ha perdido nada: se compararon los 77 bundles tocados con
su copia original. **0 problemas estructurales** (ninguna clave, sección ni bloque
desaparecido, `body` y `content` siempre en espejo) y **17.617 fórmulas
comprobadas, 0 perdidas**.

---

## 6. Cómo reproducirlo

```
cd _audit_20261207/tools
python3 run_figaudit.py      # auditoría geométrica de las 1814 figuras
python3 run_pedaudit.py      # triaje pedagógico de las 669 lecciones
python3 apply_patches.py --dry   # validación de parches sin escribir
```

`render.py` rasteriza cualquier figura a PNG y la marca con los defectos
detectados, que es como se validó todo lo visual.

---

## 7. Segunda ronda

### Las 13 figuras con solape real: regeneradas desde TikZ

En la primera ronda se dejaron inventariadas porque el repositorio tiene dos
preámbulos de estilo incompatibles y a medio definir, y recompilar a ciegas
arriesgaba cambiar el aspecto de las figuras. En esta ronda se reconstruyó el
preámbulo y se verificó **antes de tocar nada**: se recompiló cada figura *sin
modificar* y se comparó con la publicada, en tamaño y en paleta.

Dos hallazgos hicieron falta por el camino:

- El pipeline perdía todos los trazos. TikZ en modo DVI emite PostScript y
  `dvisvgm` necesita Ghostscript para leerlo; sin él solo sobrevivía el texto. Se
  resolvió compilando con el driver nativo `dvisvgm`, que emite SVG directamente.
- La paleta no era la que decían los scripts del repositorio. Comparando los
  colores de las figuras publicadas con los de la recompilación salieron los
  valores reales: `NebulaError` es un carmín `#B23A48` (no el violeta que
  declaran los scripts), los ejes van en gris `#A6A6A6` y `NebulaErrorBack` es
  `#FFF0F2`. Con eso, **las figuras recompiladas coinciden color a color** con
  las publicadas.

Diez figuras se regeneraron desde el TikZ corregido y tres necesitaron además
calibrar el tamaño de los ejes (se ajustó por medición hasta reproducir el
original al décimo de punto). La recta numérica de MAS usa macros que no están
en ningún script del repositorio y no se puede recompilar con fidelidad: ahí la
corrección se hizo moviendo sobre el SVG las dos etiquetas culpables a una
segunda fila, que es exactamente lo que les faltaba.

Las causas de fondo resultaron ser tres, y dos se repetían:

| Causa | Figuras |
|---|---|
| `align=left` en un nodo secuestra el `\\` de un `vmatrix` y apila las filas del determinante una sobre otra | AS-MD01-2, AS-MD06-2 |
| El pie de figura empieza dentro de la última fila de la matriz | AS-MM07-1 y AS-MM07-2 (×2 cursos) |
| Una etiqueta pegada al eje choca con la marca del propio eje | AS-MU05-1, AS-MU07-5, AS-PL02-5, AS-PL03-3, AS-PL05-2, AS-Q04-02-1, AS-02-5 |

Cada arreglo se validó dos veces: re-auditando la figura resultante (los 13 pasan
de tener solape a **cero**) y mirándola al lado de la original.

Quedan 29 figuras marcadas por el detector. Son las que ya se habían clasificado
a mano como **artefactos de notación**: raíces, paréntesis estirados y barras de
determinante cuya caja envuelve a lo que delimitan. No son defectos.

### 122 lecciones más, con el listón alto

El segundo lote se eligió con la auditoría endurecida: las 122 lecciones peor
paradas de las que no se habían tocado. El briefing añadió una advertencia que
resultó decisiva: **con el listón alto, muchas marcas son falsos positivos, y
rellenar para callar al auditor empeora el texto**. Los agentes dejaron intactas
y argumentadas decenas de marcas —bloques de autotest, tablas de consulta,
enlaces conceptuales que la métrica no ve— y hubo lecciones que no se tocaron en
absoluto por estar ya bien.

| Marca (criterio endurecido) | Antes | Después |
|---|---|---|
| Entrada seca | 231 | 73 |
| Salto sin enlace | 260 | 134 |
| Fórmula sin glosa | 55 | 15 |
| Arranque en frío | 44 | 20 |
| Párrafo largo | 35 | 7 |
| Muro simbólico | 5 | 0 |

En total, **630 → 249 marcas** en ese lote, y 56 de las 122 lecciones quedan sin
ninguna incidencia. Sumando las dos rondas: **226 lecciones intervenidas, 941
bloques reescritos y 63 bloques nuevos**.

### Estado final verificado

- **0 fallos de render** y **0 marcado en crudo** sobre los 4.441 bloques pasados
  por el motor real del visor, sin una sola excepción.
- **0 problemas estructurales** comparando los 78 bundles tocados con su copia
  original: ninguna clave, sección ni bloque desaparecido, `body` y `content`
  siempre en espejo, ningún id duplicado.
- **17.704 fórmulas comprobadas, 0 perdidas.**
- Los bloques teóricos pasan de 4.372 a 4.435: todo lo que hay es lo que había
  más el andamiaje nuevo.

Los avisos de contenido de esta ronda se suman a los de la primera en
`_audit_20261207/apply_log2.json`. Siguen sin corregirse a propósito: son
decisiones de contenido que te tocan a ti.
