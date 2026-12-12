# Auditoría en profundidad: ESO y 1.º de Bachillerato

20 agentes, cada uno con 7 a 18 lecciones, estudiándolas completas y en orden de ruta y
**recalculando cada respuesta desde el enunciado** con sympy, scipy, mpmath y Fraction.

| | |
|---|---|
| Lecciones auditadas | **305** (129 de matemáticas + 176 de física y química) |
| Piezas con respuesta recalculadas | **≈7.400** |
| Correcciones aplicadas y registradas | **1.189** |
| de ellas, que **bloqueaban** el aprendizaje | **239** |
| Archivos escritos a disco | 64 (62 bundles + `catalog.json` + `index.html`) |
| Problemas de estructura, formato o integridad | **0** |

Cada agente escribió solo en sus propios archivos, con una barrera que rechaza cualquier
cambio de estructura: ni un campo añadido o quitado, ni un tipo cambiado, ni una lista de
otra longitud. Verificado después contra la copia de seguridad: mismas claves, mismos
tipos, mismas longitudes, `indent=1`, LF, sin salto final, y el catálogo con su CRLF.

---

## 1. Lo que estaba roto y ya no está

### El LaTeX destruido por los escapes de JSON

El hallazgo más grave de toda la pasada, y lo encontró un agente, no yo. Si en el JSON se
escribe un comando con **una sola barra**, el parser lo convierte en un carácter de control
más letras sueltas, y la fórmula desaparece:

| escrito en el JSON | lo que queda en el dato | lo que lee el alumno |
|---|---|---|
| `"\vec{i}"` | 0x0B + `ec{i}` | un carácter invisible y «ec{i}» |
| `"\beta"` | 0x08 + `eta` | «eta» |
| `"\frac{a}{b}"` | 0x0C + `rac{a}{b}` | «rac{a}{b}» |
| `"\neq"` | salto de línea + `eq` | «x **eq** 2» donde debía leer «x ≠ 2» |

El JSON sigue siendo válido, así que ningún validador se queja: solo se ve al pintarlo. Mi
propio `chk_tex.py` no lo detectaba. Reparados **46 comandos en 30 campos** por mí, más
**~170 `\neq`** que los agentes arreglaron en sus bloques (97 solo en una unidad de
ecuaciones, donde cada respuesta es una restricción del tipo «x ≠ 3»).

Gravedad real: varios de esos `\neq` estaban en frases que afirman **lo contrario** de lo
que demuestran. «0,75 eq 0,25» se lee como *equals*: el alumno aprende que hay asociación
estadística porque los valores son iguales, cuando el ejercicio demuestra que no lo son.

### Respuestas que contradicen a su propia solución

El patrón dominante de error numérico, y el más dañino: el campo `answer` dice una cosa y
el `full_solution` de la misma pieza dice otra. El alumno que solo mira la clave aprende el
número falso. Algunos ejemplos de los ~70 encontrados:

- Kirchhoff de dos mallas: la clave (1,74 / 0,26 / 2 A) no cumple ninguna malla; lo correcto
  es 1,61 / −0,26 / 1,35 A, **con la segunda corriente negativa**, que es justo lo que la
  lección enseña.
- Trabajo en electronvoltios con un factor 1000: «−0,8 eV» por −800 eV.
- El punto de inflexión de una logística: `t = 2ln9/0,5 ≈ 8,8` cuando es `ln9/0,5 = 4,394`
  (multiplicaron por 2 **y** dividieron por 0,5).
- Reactivo limitante: «sobran 0,333 mol de H₂» cuando el H₂ es el limitante y se agota —los
  0,333 mol son de N₂—, enseñando exactamente la idea que la lección combate.
- Un ejercicio de trilateración GPS cuyas tres circunferencias **no se cortan**: `solve`
  devuelve el conjunto vacío.

### Contenido de otra lección, y de otra asignatura

Las notas de examen de la lección de **conservación de la masa** eran de conservación de la
**energía mecánica**. Las de *Seguridad eléctrica* eran la máquina de Atwood. Las de
*Velocidad* (cinemática) eran de **cinética química**: falso amigo de la palabra
«velocidad». Los diez «errores típicos» de los ejemplos resueltos de una unidad entera de
átomo eran la **ley de Lavoisier**, irrelevante en contar protones.

Y un defecto del mismo tipo que cruza los dos cursos: **156 de 1.173 ejemplos resueltos
tenían el campo `common_mistake` idéntico al `verification`**. El visor pinta el primero
bajo el rótulo «Error típico», así que donde el alumno espera el fallo que debe evitar leía
una comprobación. Los agentes los reescribieron uno a uno con el error real de cada ejemplo.

### El monólogo del generador, publicado como solución

Textos que el alumno lee y que son las notas de trabajo de quien generó el material:

> «Hmm, rehacer con números más limpios… Los datos del ejercicio no son del todo
> consistentes… Resolviendo correctamente el sistema se obtiene la posición»

— y no la daba. Otros: «Hmm, verifiquemos:», «Un momento: con 60° respecto a la
HORIZONTAL», «(≈0,5 g, no 2,3 g; ajustar cifras si se desea otro valor)», una deliberación
entera **en inglés** («*wait let me redo… and the final is*»), y una teoría que remitía al
alumno a «**misconceptions[1]**», nombre de un campo interno.

### Convenios que se contradecían dentro de la misma lección

Lo que hace que el alumno que calcula bien crea que se equivoca él:

- **Dos convenciones de la parábola con la misma letra `p`**: la lección declara `y²=2px` con
  foco en `(p/2,0)` y remata diciendo que dar `(p,0)` «es el error del bloque»… dos párrafos
  después de escribir `x²=4py` con foco en `(0,p)`, y con tres ejercicios resueltos con `4p`.
  El foco sale bien en las dos convenciones, así que ningún script lo detecta: el alumno
  aprende la regla falsa y suspende el examen de la propia lección.
- **Dos escalas de electronegatividad a la vez, ninguna declarada**, con umbrales de 0,4 y
  1,7 encima: la teoría da HCl Δχ=0,9 (escala clásica) y tres párrafos después Cl 3,2 / H 2,2.
- **Dos convenios de signos ópticos** en la misma lección: el razonamiento de los ejemplos
  anunciaba `1/f = 1/s′ − 1/s`, mientras la teoría y los once ejercicios usaban
  `1/f = 1/d_o + 1/d_i`.
- La **constante de Coulomb** con 9×10⁹ y 8,99×10⁹ en la misma lección, y un ejemplo que
  anuncia 8,99 en el razonamiento y sustituye 9 en los pasos.
- `g` con 9,8 y 9,81 conviviendo en las mismas lecciones de cinemática vectorial.

### En el visor

- **99 piezas pintaban su etiqueta en crudo y en inglés**: un bloque marcado `core` se le
  mostraba al alumno como «core», una ficha `check` como «check». Faltaban siete etiquetas
  en la tabla del visor y seis en la de fichas. Arreglado en `index.html`, sin tocar ningún
  JSON, y comprobado en Chrome: ya pone «Idea central» y «Comprueba». Beneficia también a
  GCSE e IB, que no he auditado.
- **Dos lecciones de Selectividad que nadie podía abrir.** `nav_groups` filtra las lecciones
  por rango y no recoge las que quedan fuera, así que los «Ejercicios de selectividad (PAU)»
  de Cinética y equilibrio (nº 20) y de Química orgánica (nº 28) existían y no aparecían en
  el índice. Ya tienen su grupo, y comprobado que en todo el catálogo no queda ninguna otra.
- **Dónde acaba ESO y empieza Bachillerato.** 57 de las 129 lecciones de matemáticas son de
  1.º de Bachillerato y el índice no lo decía. Las 10 unidades mezcladas tienen las de ESO
  primero y las de Bachillerato después, contiguas, así que añadí `nav_groups` con los dos
  tramos: el mecanismo ya existía en el visor y no hubo que tocarlo.

### Los baremos

Donde estaban mal, estaban muy mal: criterios de relleno («Respuesta final correcta con
unidades.») repetidos cuatro veces en la misma pregunta, criterios cortados a mitad de
palabra por la ventana de 200 caracteres con que se generaron —uno partía la abreviatura
«n.o.» y dos de los cinco puntos se ganaban por media abreviatura—, y baremos que no
llegaban al final del problema: el de la máquina de Atwood gastaba sus seis criterios en
plantear y no tenía ninguno para resolver el sistema.

Reescritos **unos 200**, manteniendo el número de elementos y el peso de cada uno. Donde ya
eran utilizables, los agentes los dejaron: habría sido maquillaje.

---

## 2. Lo que está bien, y conviene no romper

Los resultados negativos valen tanto como los hallazgos, y aquí hay muchos:

- **Las 151 configuraciones electrónicas correctas**, incluidas Cr y Cu, y el orden de
  Moeller coincide exactamente con el generado desde cero. Y todas las excepciones
  periódicas que el material afirma **existen de verdad** (Be>B, N>O, Mg>Al, P>S, As>Se,
  AE(Cl)>AE(F)): el barrido no encontró ninguna inventada.
- **La tabla N(0,1) verificada celda a celda: 209 celdas, 0 discrepancias.**
- **Las 89 ecuaciones químicas ajustadas**, contando átomos y carga en los dos lados.
- **51 juegos de elementos de cónicas** derivados desde la ecuación: los 51 coinciden.
- **Las 43 identidades trigonométricas** verificadas a 40 dígitos sobre 29 ángulos.
- **Las 79 masas molares** dentro del redondeo escolar.
- Las 14 estructuras de Lewis con sus electrones recontados; las 22 desviaciones típicas con
  criterio consistente; las 14 soluciones extrañas descartadas que son de verdad extrañas,
  sin descartar ninguna válida; los 17 dominios correctos; los 33 juegos de asíntotas.
- El eje pureza/rendimiento de la estequiometría, que es la parte más cuidada del corpus.
- Los bloques `self_explanation` y los `TH-AUTOTEST`, que varios agentes señalan como lo
  mejor del material y no han tocado.

---

## 3. Lo que he medido mal yo

Esta pasada ha sido también un ejercicio de desmontar mis propias alarmas. Lo pongo porque
condiciona cómo leer mis cifras anteriores.

1. **Corrompí texto.** Al reparar el LaTeX incluí la regla `\n`+«u» → `\nu`, y convertí 32
   saltos de línea legítimos seguidos de palabras castellanas («un valor este último…») en
   la letra griega nu. Lo detecté al revisar mis propios cambios, **lo revertí por completo**
   —los 43 bundles de Selectividad volvieron a coincidir byte a byte con la copia— y lo rehice
   con una regla defendible: los caracteres invisibles (0x07, 0x08, 0x0B, 0x0C) no tienen uso
   legítimo y se reparan siempre; el salto, el tabulador y el retorno solo cuando detrás no
   viene una letra.

2. **Perdí 32 arreglos y los di por hechos.** Al revertir y relanzar mi script de las letras
   de opción, el fichero intermedio que leía ya estaba vacío, así que de los 44 cambios solo
   se aplicaron 12. Lo detectó un agente, que encontró las 32 explicaciones «La opción X es
   correcta» todavía en el bundle que yo había dado por corregido, y las arregló.

3. **Mi cifra de baremos descuadrados estaba inflada.** Dije «187 preguntas donde el número
   de criterios no cuadra con `marks`». **Ocho agentes me corrigieron por separado** y tienen
   razón: un criterio puede valer 2 puntos y llevarlo escrito en el texto, así que comparar
   la longitud de la lista con `marks` no mide nada. El criterio correcto es sumar los puntos
   declarados. Donde se midió bien, los baremos cuadraban.

4. **Mi verificador tenía un bug que lo hacía inútil en una de sus comprobaciones.** Las
   claves de lección llevan punto (`lesson_01.json`), así que al partir por el primer punto
   el campo quedaba mal y **ningún cambio registrado coincidía nunca**. Los «2.271 cambios
   sin registrar» eran mi error. Corregido.

5. **Abandoné el barrido aritmético automático tras tres intentos fallidos**, y los agentes
   matizaron bien esa conclusión: lo que no escala es parsear la aritmética *escrita* en
   prosa; lo que sí escala es (a) un script por tipo de objeto matemático, que derive todos
   los elementos desde cero y compare —así se verificaron las cónicas y las varianzas—, y
   (b) cruzar los números del `answer` con los del `full_solution`, que habría señalado 14 de
   los 16 errores numéricos de una de las unidades.

6. **Siete alarmas más, descartadas antes de contarlas** (detalladas en el informe anterior):
   las referencias a letras de opción con falsos positivos de unidades («Culombio (C)»), los
   2.295 «comandos LaTeX mal escritos» que eran mi lista incompleta y código TikZ, el visor
   pintando «[object Object]», las 41 ecuaciones químicas mal ajustadas que eran fórmulas de
   física (`P1V1 = P2V2`), y los 7.197 «monólogos del generador» que eran la palabra «todo».

7. **Dos avisos míos a los agentes eran falsos** y me los desmintieron con la cuenta hecha:
   un ejemplo de cinemática que yo creía mal (`½·3·16 = 24 m` es correcto) y un balance de
   calorimetría que sí cuadra al julio (30.096 J = 30.096 J).

---

## 4. Lo que queda, y necesita una decisión tuya

### El desfase de un bloque en la teoría (lo más grande que queda)

**Cinco agentes lo han reportado por separado**, y uno lo precisa: *el desfase es de un
bloque exacto*. Casi todos los `theory_blocks` arrastran al principio del cuerpo un párrafo
que pertenece al bloque **anterior**, así que el título deja de describir lo que se lee
debajo: «Cuidado con el cuadrante» abre con las propiedades del módulo; «Reflexiones» abre
con dilataciones; «Rango» abre con el intercuartílico; «Coeficiente de variación» abre con
el diagrama de caja.

Mi medición: **271 bloques de 3.738** con el primer párrafo encajando mejor en el título
anterior que en el suyo. Los agentes estiman entre 45 y 100 párrafos por bloque de
lecciones, lo que apunta a que el corpus entero lo tiene en algún grado.

**Nada de ese texto es falso: es desorden.** Por eso ninguno lo tocó, y creo que hicieron
bien: reubicar ~271 párrafos es una reescritura, no una corrección, y un agente sospecha con
razón que viene de la fusión de dos fuentes. Donde la costura se comió contenido —una
fórmula anunciada y no dada— sí lo arreglaron: el bloque «Módulo y argumento» terminaba una
viñeta en «y cumple» y nunca decía cómo se calcula el argumento.

Si quieres esa pasada, es un trabajo acotado y lo monto aparte.

### Saltos de ruta que exigen mover lecciones

Los más claros, todos con la prueba en los informes:

- **Complejos (lecciones 52-54) exige trigonometría que la ruta enseña en la 86-92.** El
  diagnóstico *bloqueante* de la 53 pregunta `cos120°` y `sin120°`, contenido de la 89. Las
  50 y 51 sí llegan preparadas, así que la unidad se puede partir sin romper nada.
- **`(a+b)(a−b)=a²−b²` está declarada bloqueante en la lección 18 y la ruta no la enseña
  hasta la 35.**
- **Las inecuaciones con valor absoluto existen como cinco líneas de teoría y ningún
  ejercicio** en 17 lecciones.
- La lección 236 (diagramas de cuerpo libre, dificultad 1) ya hace dinámica completa con
  `ΣF=ma`, plano inclinado y polea, **antes** de las lecciones de Newton y de rozamiento.

### El solape de «Fundamentos» con la unidad siguiente

Un agente lo documentó con pruebas: `mat_foundations` es un módulo de nivelación y **tres de
sus siete lecciones repiten al mismo nivel** lo que viene siete u ocho lecciones después
(misma dificultad declarada, mismo rango de dificultad de ejercicios, objetivos contenidos,
y piezas idénticas: `WE-F02-1` ≡ `WE-0102-1`, «Simplifica 18/24»). Su recomendación, que me
parece sensata: sacar Fundamentos de la ruta obligatoria y ofrecerlo como nivelación previa,
rescatando antes cuatro cosas que solo están ahí.

### Huecos de temario, que son decisiones de alcance

No son erratas: es contenido que se anuncia y no se practica. Hay que decidir si se
desarrolla o se retira la mención.

- **Markovnikov** aparece como un nombre suelto, sin regla, sin ejemplo y sin condición de uso.
- La unidad «Mol y cantidad de sustancia» **no enseña el volumen molar** (ni 22,4 L/mol, ni
  condiciones normales, ni un cálculo mol↔volumen de gas).
- El MCUA está en los objetivos, el resumen y la teoría de su lección, y **ninguna de sus 23
  piezas calcula una aceleración angular**.
- La tipificación `z=(x−x̄)/σ` se enuncia y no se usa en ningún ejercicio, test ni ficha.
- Las derivadas implícita y las razones de cambio relacionadas: un párrafo, cero ejercicios.
- No hay ni un problema de **rendimiento porcentual** en las dos unidades de química de 4.º.

### Dos arreglos de una línea en el visor

- El visor pinta `steps` y `reasoning` seguidos, y **son idénticos en 519 de los 2.675
  ejemplos resueltos**: el alumno ve la misma lista de pasos dos veces. Se corrige
  condicionando el segundo bloque a que difieran.
- Las siete lecciones de «Fundamentos» de matemáticas **no tienen ni una figura** en sus 51
  bloques, y entre ellas están «Geometría elemental» (áreas, trapecio, rombo, ángulos) y
  «Gráficas y tablas» (barras, sectores, plano cartesiano). Crear la clave `assets` donde no
  existe es un cambio de estructura, así que no se ha hecho.

### Duraciones

El catálogo declara 30 min para las lecciones de Fundamentos y los propios bundles dicen
`1 h`; y en otra unidad se declaran 55 min para lecciones de 28-36 piezas, que un agente
estima honestamente en 2-2,5 h. El número que pinta el visor sale del catálogo, así que
cambiar solo el bundle los dejaría desincronizados: hay que decidir el criterio.

---

## 5. Selectividad

**449 lecciones, y la pasada de agentes todavía no se ha hecho**: el tope es de 20 agentes
simultáneos y los 20 estaban en ESO y Bachillerato. Lo que sí he pasado yo son las
comprobaciones objetivas ya depuradas:

- **61 explicaciones de test que nombran una letra de opción** (31 en Física), que el
  barajado del visor invalida. Pendientes de arreglar.
- **46 comandos LaTeX destruidos** por escapes de JSON: arreglados.
- **785 preguntas de examen sin baremo ninguno** — 425 de las 601 de Física y 360 de las 614
  de Química, mientras Matemáticas II tiene los 568 completos. En un curso cuyo fin es
  aprobar la PAU, es justo lo que le falta al alumno para autocorregirse. Escribirlos exige
  **añadir la clave `mark_scheme`** donde no existe, y eso es la decisión que te planteé.
- Limpio: 0 `correct` roto en 1.935 preguntas, 0 fichas defectuosas en 3.824, 0 criterios de
  relleno (los baremos de Selectividad, donde existen, son de verdad).

Y una comprobación que hice y que conviene no repetir: `schema_v2` guarda 4,3 millones de
caracteres que el visor no lee, pero **los 1.906 ejercicios que contiene existen todos al
nivel 1**. Es una representación paralela, no contenido perdido. Dentro hay un
`route_visibility` que etiqueta cada ejercicio como `from_zero`, `standard`, `excellence` o
`quick_review` —el mecanismo de progresión que buscas— pero solo cubre 1.906 de 16.250
piezas y cero en ESO: encenderlo hoy mostraría a quien empieza de cero 934 piezas de 16.250.
Está a medio construir.
