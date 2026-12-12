# Alumno y profesor en los cursos de ESO: Matemáticas y Física y Química

Pasada sobre los dos cursos del grupo ESO de `Nebula_Cursos_Web`:

| curso | etiqueta | unidades | lecciones | piezas |
|---|---|---|---|---|
| `eso_matematicas` | Matemáticas · ESO y 1.º Bach | 21 | 129 | 6.806 |
| `fq_completo` | Física y Química | 28 | 176 | 10.885 |

**No se ha tocado nada de Selectividad, IB ni GCSE**, según tu instrucción. Tampoco los
cinco bundles `eso_fisicaquimica__*`: comprobé que ninguna lección del catálogo los
referencia, así que son material heredado y los he dejado en paz.

Se ha respetado el esquema de los JSON: mismos campos, mismos tipos, bundles con
`indent=1`/LF y catálogo con `indent=2`/CRLF, los tres sin salto final. Verificado byte a
byte después de escribir.

---

## Lo primero: qué he medido mal

Lo pongo delante porque condiciona cómo leer el resto.

Esta pasada ha sido, sobre todo, un ejercicio de desmontar mis propias alarmas. Siete
veces he creído encontrar un fallo y era mi medidor el que estaba roto:

1. **"75 explicaciones de test nombran una letra de opción."** Falso. Mi regex contaba
   `Culombio (C)`, `Amperio (A)`, `T(°C)` y `J/(kg·°C)` como referencias a opciones. Son
   símbolos de unidad. Y con `re.IGNORECASE` contaba *"no es la **respuesta a** esta
   pregunta"* como referencia a la opción A, donde la "a" es preposición. **Real: 40.**

2. **"2.295 comandos LaTeX mal escritos."** Falso: mi lista de comandos válidos estaba
   incompleta. `\le`, `\ge`, `\ne`, `\mid`, `\ell`, `\small`, `\longrightarrow`,
   `\rightleftharpoons` y `\bigl` son LaTeX legítimo. Y los `\node`, `\draw`,
   `\definecolor`, `\nbfuncplot`, `\nbnumline` eran código TikZ dentro de
   `theory_blocks[].assets[].tikz`: fuentes de diagramas, no errores.

3. **"El visor pinta los baremos como `[object Object]`."** Falso. Los elementos de
   `mark_scheme` son objetos `{mark, criterion}` y el visor los pinta con `str(x)`, pero
   su helper `str()` está escrito a la defensiva y resuelve los objetos como
   `Object.values(x).join(' — ')`, es decir "M1 — Ajuste por tanteo: …". Bien hecho.

4. **"77 criterios de corrección están cortados."** Mi detector marcaba como cortada toda
   frase larga que acabase en letra sin punto. Muchas eran frases completas a las que solo
   les falta el punto final. Peor: mi primer arreglo extendió solo el final, cuando los
   criterios estaban cortados por **los dos extremos** ("ositivo obtendría…" era "Quien
   tomase el sentido positivo obtendría…"). El segundo arreglo se pasó al otro lado y
   marcaba como cortados criterios perfectamente normales que empiezan por "(a)" o
   "ΣF_y=0:", y en un caso mi extensión duplicaba el criterio anterior. **Reverté los dos
   intentos** y me quedé solo con lo que está objetivamente roto en pantalla.

5. **"41 ecuaciones químicas mal ajustadas."** Falso. Al convertir `=` en flecha de
   reacción, `P1V1 = P2V2` (Boyle), `C1V1 = C2V2` (dilución) y `V1I1 = V2I2`
   (transformador) pasaban por reacciones químicas. **Real: 0** (ver abajo).

6. **"5 fórmulas con comandos LaTeX colgando."** Falso: son entradas de `summary.formulas`
   escritas en LaTeX crudo sin `$`, y el visor las envuelve él mismo en `$$…$$` con
   `texDisplay()`.

7. **El barrido aritmético: abandonado.** Quise verificar toda cuenta escrita en el
   material. Tres versiones, tres familias nuevas de falsos positivos:
   - v1 (283 "fallos"): no entendía porcentajes (`0,4/12,0 = 3,3 %` es correcto), potencias
     de diez (`1000×1000 = 10⁶`), la incógnita a la derecha (`20 − 8,82 = 3a`), el factor
     ½, ni los miles con espacio (`40 000`).
   - v2 (1.027 "fallos"): las igualdades en cadena. En `x = 20 + 15·6 = 20 + 90 = 110` yo
     comparaba el primer miembro contra el `20` del siguiente.
   - v3 (1.991 "fallos"): mi cadena se comía igualdades distintas de la misma frase
     ("p=12, N=24−12=12, e=12−2=10") y los marcadores de lista "(1)", "(2)".

   **Decisión: no te doy esa cifra.** Convertir prosa matemática en español a aritmética
   verificable no me sale lo bastante fiable, y seguir parcheando el heurístico sería
   ajustarlo a los datos hasta que me diera el número que quiero oír. Las fórmulas
   químicas son una gramática cerrada y por eso ahí sí respondo del resultado; la prosa
   no lo es.

Lo que sigue es solo lo que he verificado y de lo que respondo.

---

## Lo que he corregido (20 textos en 13 bundles + el catálogo)

### 1. Las letras de opción que el visor baraja — 40 arreglos

El visor **baraja las opciones del test cada vez que las pinta** y las reetiqueta A, B, C,
D, remapeando la letra correcta (`viewTest`, líneas 948-955: lo hace bien, con
`findIndex(o => o.key === q.correct)`). Pero 40 textos dicen cosas como *"La opción A es
correcta: …"* o *"La opción A (29,4 m) confunde la altura con la velocidad"*. Después del
barajado, esa letra señala a otra opción. El alumno lee una explicación que contradice lo
que tiene en pantalla.

32 de los 40 están en una sola unidad, `U-B1F-03` (Trabajo, energía y termodinámica), todos
con el arranque *"La opción X es correcta:"*. Ese arranque además es redundante, porque el
visor ya escribe "Respuesta: X." delante. Los he retirado.

Los 8 restantes los reescribí a mano, cambiando la letra por el contenido, que es estable:

- *"(opción A, que es distinto de la distancia."* → *"que es una magnitud distinta de la
  distancia: entre las opciones aparece como distractor"* (arregla también el paréntesis
  sin cerrar).
- *"Solo la opción A necesita conocer el término anterior"* → *"Solo $a_1=3,\ a_{n+1}=a_n+5$
  necesita conocer el término anterior"*.
- *"Aplica la misma distribución incorrecta de la opción B"* → *"…de
  $\sin(a+b)=\sin a+\sin b$"*.

Comprobado después: **0 referencias a letras** en los dos cursos.

### 2. LaTeX roto en pantalla — 4 arreglos

Cuatro piezas dejaban un `$` sin cerrar. MathJax no reconoce la fórmula y el alumno ve el
código crudo o pierde el texto hasta el siguiente `$`:

| archivo | pieza | estaba |
|---|---|---|
| `fq_completo__U-4Q-04` lesson_02 | `exam_questions[1].mark_scheme[0]` | `…\rightarrow2\,\mathrm{Fe` |
| `fq_completo__U-4Q-04` lesson_03 | `exam_questions[1].mark_scheme[0]` | `…+13\,\mathrm{O_2(g)}\right` |
| `fq_completo__U-4Q-04` lesson_05 | `exam_questions[1].mark_scheme[0]` | `…=0{,}010\,\mathrm{mo` |
| `eso_matematicas__mat_proporcionalidad_financiera` 05 | `exercises[4].full_solution` | `= 10\,170$ € > 10\,000$.` |

El texto que faltaba lo tomé del `full_solution` de la propia pieza, sin inventar nada, y
verifiqué antes la aritmética de cada una (10 000·1,04² = 10 816; 11 000/1,04² = 10 169,4;
el ajuste del butano C 8=8, H 20=20, O 26=26).

### 3. Dónde acaba ESO y empieza Bachillerato — 10 unidades

Este es el hallazgo de alumno que más me importa de los tres.

El curso se llama *"Matemáticas · ESO y 1.º Bach"* y **57 de sus 129 lecciones son de
Bachillerato** (`schema_v2.is_bachillerato`), repartidas en tres itinerarios:
`COMUN_1BACH` 65, `CIENCIAS` 23, `CCSS` 16, `ESO` 22.

El visor **sí** dice el nivel, pero solo en el subtítulo al abrir la lección
(`course_label`, línea 837). En el **índice** pinta número, título, dificultad y duración,
y nada más. Quien va por la ruta de ESO no sabe dónde acaba su parte: lo descubre
abriendo lecciones una por una. Y 10 de las 21 unidades están mezcladas por dentro.

Al mirar los datos salió lo que lo hacía arreglable: **en las 10 unidades mezcladas las
lecciones de ESO van primero y las de Bachillerato después, en tramos contiguos**. El autor
ya las había ordenado así; solo faltaba decirlo en el índice.

Y el visor ya sabe pintarlo. Tiene `u.nav_groups` = `[{label, from, to}]`, grupos plegables
con cuenta de lecciones (líneas 749-764), que `selectividad_quimica` ya usa. Así que no he
tocado el visor ni inventado ningún campo: he añadido `nav_groups` a esas 10 unidades.

| unidad | ESO | 1.º Bachillerato |
|---|---|---|
| `mat_potencias_raices` | 1-3 | 4-5 |
| `mat_proporcionalidad_financiera` | 1-4 | 5 |
| `mat_algebra_polinomios` | 1-3 | 4-5 |
| `mat_ecuaciones` | 1-2 | 3-5 |
| `mat_sistemas_inecuaciones` | 1-5 | 6-7 |
| `mat_sucesiones` | 1-3 | 4-6 |
| `mat_familias_funciones` | 1-5 | 6-7 |
| `mat_trigonometria` | 1-5 | 6-9 |
| `mat_estadistica_bidimensional` | 1-4 | 5-7 |
| `mat_probabilidad` | 1-5 | 6-7 |

El nivel lo tomé de `schema_v2.is_bachillerato`, que es por lección, y no de
`course_label`, que es por unidad: en `mat_potencias_raices` el `course_label` dice
"1º Bachillerato" también para las tres primeras lecciones, que son de ESO.

**Física y química no necesita nada**: cada unidad es entera de ESO (`U-ESO-*`, `U-4F-*`,
`U-4Q-*`) o entera de Bachillerato (`U-B1F-*`, `U-B1Q-*`), y los identificadores ya lo
dicen.

### 4. Opciones correctas que se delataban — 8 arreglos

Ver el apartado siguiente para la medición. El caso mecánicamente arreglable: la opción
correcta llevaba una aclaración final entre paréntesis que ningún distractor tenía, y esa
aclaración **ya estaba dicha en la `explanation`**. Era información duplicada que además
delataba la respuesta por longitud. La he quitado de la opción:

- `2°C (preferiblemente 1,5°C)` → `2°C` — 27 caracteres frente a 3 del mayor distractor.
- `Precipitación (doble desplazamiento)` → `Precipitación` — 36 frente a 10.
- `3-etil-2-metilhexano (orden alfabético: etil antes de metil)` → `3-etil-2-metilhexano`.
- `Grupo 16, periodo 3 (azufre, S)` → `Grupo 16, periodo 3`.
- `Tipo de vivienda (piso, chalet, adosado)` → `Tipo de vivienda`.
- `La circunferencia (perímetro del círculo)` → `La circunferencia`.
- `perpendicular a la barra (al vector $\vec r$)` → `perpendicular a la barra`.
- `Porque aumentan las fuerzas de dispersión de London (más electrones y superficie de
  contacto)` → sin el paréntesis.

En cada caso comprobé que la explicación ya transmite la idea (solapamiento de palabras de
contenido ≥ 50 %). **Dejé 17 casos sin tocar** por razones concretas: 5 porque la
explicación *no* lo cubría y habría perdido información, 2 por tener varios paréntesis
(quitar solo el último deja la frase asimétrica), 8 porque no eran la opción más larga y
2 porque seguirían siéndolo.

Mi primera versión de este arreglo **añadía** la aclaración a la explicación, y quedaba
redundante: *"…la velocidad está disminuyendo (el coche frena). Desaceleración."* La
reverté.

---

## Lo que he medido y no he arreglado

### Se puede aprobar el test sin saber la materia

Esto es medible sin ambigüedad y es el hallazgo más serio que te traigo.

Apliqué estrategias que **ignoran el significado** y solo miran la forma de las opciones,
sobre las 1.317 preguntas de test de los dos cursos. Control verificado: elección al azar,
media de 300 pasadas, **25,1 %** (lo esperado).

| estrategia | acierto | azar | aplica en |
|---|---|---|---|
| **elegir siempre la opción más larga** | **39,6 %** | 25,0 % | 989 preguntas |
| elegir la más corta | 13,2 % | 25,0 % | 929 |
| la única con fórmula LaTeX | 51,9 % | 25,0 % | 52 |
| la única con un número no redondo | 44,2 % | 25,0 % | 52 |
| la única que lleva unidades | 42,3 % | 25,0 % | 52 |
| el valor numérico intermedio | 29,6 % | 25,0 % | 213 |
| la primera que no sea "ninguna/todas" | 28,8 % | 25,0 % | 104 |
| la única con lenguaje de matiz | 14,9 % | 25,0 % | 87 |

Quien no sabe nada y elige siempre la más larga saca **40 en vez de 25**. Que la estrategia
inversa (la más corta) saque 13,2 % confirma que la señal es real y no ruido: la longitud
correlaciona con ser la respuesta correcta. Las tres estrategias con más de 42 % solo
aplican a 52 preguntas cada una, así que las doy como indicio, no como medida.

Lo que me preocupa no es la nota: **es que el alumno cree haber aprendido más de lo que ha
aprendido**, y el test es justo la pieza que debería decirle la verdad.

Mis 8 arreglos movieron el conjunto de **39,6 % a 39,1 %**. Medio punto. Te lo digo tal
cual: la pista de longitud es **estructural** en 986 preguntas, no está concentrada en unos
pocos casos arreglables a mano. Hay 93 preguntas donde la correcta es ≥1,6 veces más larga
que el mayor distractor (67 en física y química, 26 en matemáticas): las tienes listadas en
`/home/claude/largas.json` si quieres atacarlas. Pero esto se arregla en la generación,
dando a los distractores una longitud comparable a la correcta, no parcheando preguntas.

### Los criterios de corrección: 62 fragmentos y 96 de relleno

Los `mark_scheme` se generaron **partiendo el `full_solution` en ventanas de unos 200
caracteres**. El reparto de longitudes lo confirma: hay un pico de 55 criterios justo en la
franja 200-224.

Consecuencias en las 444 preguntas de examen:

- **62 criterios son fragmentos de frase**, cortados por uno o los dos extremos. Se leen
  peor, pero se leen. No los he tocado, por lo que cuento en el punto 4 de mis errores: mis
  dos intentos de reconstruirlos automáticamente hicieron más daño que bien.
- **96 criterios son relleno genérico** ("Respuesta final correcta con unidades."), y en 32
  preguntas ese mismo relleno aparece **repetido más de una vez**. Con eso el alumno no
  puede autocorregirse: no sabe por qué paso se gana cada punto.
- **187 preguntas** tienen un número de criterios distinto de los puntos declarados en
  `marks`.

Esto sí merece arreglarse, pero uno a uno y con la lección delante: hay que escribir el
criterio real de cada paso. No es trabajo de script.

### Dos lecciones invisibles en Selectividad (no tocado, es tuyo decidir)

No es de mi ámbito, pero lo encontré leyendo el visor y te interesa saberlo: `nav_groups`
filtra las lecciones por rango (`l.n >= g.from && l.n <= g.to`) y **no recoge las que
quedan fuera de todos los grupos**. En `selectividad_quimica` eso está pasando ahora:

- `U05_Equilibrio`: 20 lecciones, los grupos cubren 1-19 → la lección 20, *"Ejercicios de
  selectividad (PAU)"*, **no aparece en el índice**.
- `U08_Organica`: 28 lecciones, los grupos cubren 1-27 → la 28, *"Ejercicios de
  selectividad (PAU)"*, tampoco.

Dos lecciones de práctica PAU que existen y nadie puede abrir. Se arregla extendiendo el
`to` del último grupo, o añadiendo un grupo "Ejercicios PAU". No lo he tocado porque me
dijiste que no entre en Selectividad. Mis 10 grupos nuevos sí cubren todas sus lecciones:
lo comprobé expresamente antes de escribir.

---

## Lo que está bien y no hay que romper

Resultados negativos, que también son resultados:

- **Química: 0 ecuaciones mal ajustadas.** Verifiqué 89 ecuaciones contando átomos de cada
  elemento y la carga en los dos lados. Las 7 que mi detector marcó eran falsos positivos
  míos: el símbolo de precipitado ↓ cortaba mi búsqueda (`AgNO₃ + NaCl → AgCl↓ + NaNO₃` y
  `Pb(NO₃)₂ + 2KI → PbI₂↓ + 2KNO₃` cuadran, las conté a mano), y en el resto la flecha
  significa "entonces es" o "el siguiente de la serie", no "reacciona para dar".

- **Las constantes son coherentes, y cada excepción es deliberada y está declarada.** g
  vale 9,8 en 81 sitios; los otros valores que aparecen son: 1,6 en los problemas de la
  Luna (dicho en el enunciado), 10 en un ejercicio que dice *"Tomando g=10 m/s²"*, y 9,81
  en la lección *"Pregunta-hipótesis-evidencia"*, que **compara 10,0 con 9,81 para hablar
  de error experimental**: ahí la diferencia es el contenido de la lección. Igual con
  R=0,082 (y 0,0823 en la lección donde el alumno calcula R a partir de datos y compara) y
  N_A=6,022 (el 6,02 es el resultado redondeado a 3 cifras, correcto).

- **Las 1.721 fichas están limpias**: 0 reversos vacíos, 0 anversos vacíos, 0 anverso igual
  a reverso, 0 anversos repetidos dentro de una lección, 0 valores de `kind` que el visor
  no sepa etiquetar. Este visor no tiene sistema Leitner (solo girar, siguiente y barajar),
  así que el problema de colisión de identidad que encontré en inglés aquí no existe.
  Detalle menor: 706 fichas no traen `kind` y el visor les pone "ficha"; no lo he tocado
  porque inventar la etiqueta sería añadir datos que el autor no escribió.

- **Las figuras existen y se ven.** 702 `assets` con SVG compilado desde TikZ, en 126
  lecciones, y el visor además **genera** diagramas cuando una pieza no trae figura
  (`autoDiagram`, `autoChart`, `conceptIllustration`, `geometryIllustration`,
  `mensurationIllustration`, `geoTrigIllustration`, `algebraGraphIllustration`,
  `transformVectorIllustration`). El problema clásico de los SVG de dvisvgm (ids de glifo
  `glyph-0-0` que colisionan entre figuras de la misma página) está resuelto con
  `namespaceSvgIds()`.

- **Los test no tienen `correct` roto**: en las 1.317 preguntas, la letra marcada como
  correcta siempre existe entre las opciones. 0 opciones repetidas, 0 claves duplicadas,
  0 preguntas sin opciones.

---

## Lo que queda por hacer, por valor

1. **Los 96 criterios de relleno de los baremos**, uno a uno con la lección delante. Es lo
   que impide que el alumno se autocorrija.
2. **La longitud de los distractores en la generación del test.** 39,1 % frente a 25 % es
   mucho, y a mano no se arregla.
3. **Los 62 criterios fragmentados**, también a mano.
4. **Verificación matemática de verdad**: lo que yo no he conseguido con parsers hay que
   hacerlo leyendo. 305 lecciones con sus ejercicios y soluciones es trabajo de persona o
   de muchas pasadas con la lección entera en contexto, no de expresiones regulares.
5. Higiene de datos, invisible al alumno y por tanto lo último: 129 preguntas de examen sin
   `id` y 199 sin `type` (comprobé que el visor no usa ninguno de los dos: `exBlock` no
   toca `e.id`, y este visor no guarda las respuestas del alumno); `curriculum` es un
   diccionario en 153 lecciones de física, un texto en 4 y falta en 19; `schema_v2` existe
   en las 129 lecciones de matemáticas y es `null` en 172 de las 176 de física, así que el
   nivel vive en campos distintos en cada curso.
