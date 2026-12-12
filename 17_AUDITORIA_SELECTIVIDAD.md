# Auditoría en profundidad de Selectividad

Cursos: `selectividad_fisica` (100 lecciones), `selectividad_quimica` (142),
`selectividad_matematicas` (119) y `selectividad_matematicas_ccss` (88). GCSE e IB fuera de
alcance. Método: un agente por bloque, cada uno con el encargo de hacer primero de alumno
—leer la lección entera con la solución tapada— y después de profesor, corrigiendo solo lo
que impide aprender.

## Lo primero: dónde me equivoqué

Empiezo por aquí porque condiciona cómo hay que leer el resto.

**«187 preguntas con criterios ≠ marks» era un artefacto, y ocho agentes me lo dijeron por
separado.** Comparaba cuántos criterios tiene un baremo contra los puntos de la pregunta,
y eso no mide nada: un criterio puede valer 2 puntos y decirlo en su texto, o declarar
«1 punto por cada apartado (a)-(d)» y valer 4. La prueba correcta es **sumar los puntos
declarados en el texto de los criterios**. Hecho así, en los cuatro cursos los baremos
cuadran casi sin excepción: 30 de 30 en ondas, 38 de 38 en cuántica y nuclear, 24 de 24 en
estructura atómica, 75 de 75 en integrales, 106 de 109 en límites y derivadas. Un agente
midió 53 avisos con su propio script y **44 eran falsos positivos suyos** (`$x^3$` leído
como 3 puntos, `(4.2.1)` como 4,2). Otro encontró por qué fallan los contadores: algunos
criterios declaran los puntos **con ordinales** («Para el primer punto…»), que ninguna
expresión regular suma.

Consecuencia práctica: **no se repartió nada para cuadrar ninguna lista.** Los agentes
reescribieron solo los criterios que no permitían autocorregirse, manteniendo la longitud de
cada lista y el reparto de puntos.

**«El patrón dominante es un `answer` que contradice a su `full_solution`».** Eso era cierto
en ESO y Bachillerato, y aquí no. En Selectividad el defecto típico es más difícil: `answer`
y `full_solution` **de acuerdo entre sí y los dos mal**, porque el paso intermedio está mal.
Un detector que los compare no caza ninguno. El único método que funciona es volver a
resolver desde el enunciado, y es lo que se hizo.

**El «desfase de la teoría» no existe en Selectividad.** Lo midieron nueve agentes por
separado: 0 coincidencias de párrafo en 136 bloques de un bloque, fragmento común máximo de
58 caracteres (una fórmula) entre bloques consecutivos, `body` == `content` en los 99, los
169, los 117, los 126 y los 100 bloques de los demás. Lo que hay son frases puente escritas
a propósito («El bloque anterior prometía que…»). Mi medida de 271 bloques desfasados no se
sostiene aquí.

**También corrijo dos cifras mías hacia arriba**: las preguntas de examen de Física son 602,
no 601, y las referencias a letras de opción en Física eran exactamente 31, como dije.

## Alcance real de la verificación

**Las 449 lecciones leídas completas.** Cada pieza con respuesta recalculada desde el
enunciado con `python3`, `sympy`, `scipy` y `mpmath` — no comprobando el resultado final,
sino **extrayendo todos los pasos intermedios escritos** y reevaluándolos:

| Bloque | Piezas recalculadas |
|---|---|
| Química (10 unidades) | 2.045 |
| Física (9 bundles) | 1.833 |
| Matemáticas II (13 bundles) | 2.010 |
| Matemáticas CCSS (11 bundles) | 1.460 |

Más: 841 ecuaciones redox comprobadas átomo a átomo y carga a carga (electrones incluidos),
75 ecuaciones de estequiometría, 397 configuraciones electrónicas, 20 estructuras de Lewis
con sus cargas formales, 7 ciclos de Born-Haber, 203 conversiones eV↔J↔u, 98 ecuaciones de
desintegración con balance de A y Z, 33 dB de nivel sonoro, 58 evaluaciones trigonométricas,
51 discusiones de sistemas con parámetro resolviendo `det=0` con `solve` y calculando el
rango en cada valor crítico, y todas las primitivas verificadas por `diff(primitiva) −
integrando → 0`.

**895 correcciones registradas en Selectividad: 90 que bloqueaban, 309 que corregían, 496 de
mejora.** Cada una revertible una a una desde su registro. En total, sumando la auditoría de
ESO y Bachillerato y la pasada de reordenación: **2.555 correcciones, 335 de ellas
bloqueantes.**

Verificación final sobre los 92 bundles tal como están en tu disco, hecha cargando el visor
real en un navegador: los 92 se leen como JSON válido, las 754 lecciones aparecen en el
índice, **ningún test se rompe** y no hay un solo error de página.

## Los defectos que más cuestan en un examen

**Pasos intermedios falsos con el resultado final bueno.** Es el defecto característico de
este material y el más dañino, porque el alumno que comprueba su trabajo encuentra una
contradicción y concluye que falla él.
- `m_μ/R_μ = (m_e/R_e)·(qB/v)`, que no es identidad ni es homogénea; la masa final del muón
  sí estaba bien.
- Un determinante escrito `−1` cuando vale `−11`, con la conclusión (que la matriz es
  invertible) correcta.
- Una parametrización de recta cuyo punto **no está en la recta**, con el resultado final
  bien.
- `det A = 4λ−6` cuando es `4−6λ`: coeficientes permutados, y por tanto el valor crítico
  `λ=3/2` en vez de `2/3`.
- Un factor π perdido en una función de superficie que, evaluada en el óptimo, daba 5,375 en
  vez del 3,50 que la propia solución declara como mínimo.
- `v×(v×w) = (0,0,mn⁴)` cuando es `(0,0,−mn³)`.
- Una energía cinética `+1,99·10¹⁰` dos líneas después de afirmar `E_c = −E_m` con
  `E_m = −2,00·10¹⁰`.

**Respuestas que contradicen su propio razonamiento.** Un apartado razonaba que la carga
nuclear del litio contrae más la nube y remataba «el radio del Li⁺ es **mayor**» (el mayor es
el He). Otro daba «orden creciente Al < Cl < F» en afinidad electrónica, que es falso
(Al 42,5 < F 328,2 < Cl 349,0 kJ/mol) **y contradecía a la lección 10 de su propia unidad,
que llama a eso literalmente «excepción clásica de PAU»**. Un tercero estaba marcado
Verdadero con un párrafo que demostraba en el mismo sitio que es falso.

**Aproximaciones aplicadas donde no valen.** Varios pH calculados con `x ≪ c₀` cuando
`x/c₀` era del 11,8 %, y un `common_errors` que afirmaba que la aproximación era válida.
Una raíz de cuadrática sin dividir entre 2a: pH 2,14 donde es 2,44. Un α reutilizado a otra
concentración, contradiciendo la ley de Ostwald que enseña la lección de al lado.

**Química que un recuento de átomos no detecta.** La deshidratación de but-3-en-2-ol daba
`CH₂=C=CH-CH₃`, un aleno, cuando el producto es buta-1,3-dieno: **las dos fórmulas son
C₄H₆**. Y un alcohol terciario del que se afirmaba que «no reacciona» con H₂SO₄ y calor
—que es eliminación, no oxidación—, con la química correcta colocada en `common_errors`, el
campo que el visor rotula «errores frecuentes»: el alumno leía lo verdadero bajo el rótulo
de lo que debe evitar.

**Convenios en conflicto, el defecto que ningún script ve.** Son los que más daño hacen
porque el alumno obtiene todos los signos al revés y no entiende por qué:
- **Óptica**: la lección de espejos curvos usa `s>0` para objeto real y `f=+R/2`; el banco
  PAU, una posición más adelante en la ruta, usa el cartesiano opuesto **y no lo declaraba**.
- **Born-Haber**: la autocomprobación decía «la energía reticular sale siempre negativa… si
  te sale positiva, revisa signos», mientras la lección declara U>0 y sus cinco respuestas
  son positivas — y su propio test puntúa como correcto concluir que un valor negativo es un
  error de signo. La teoría decía lo contrario de lo que el test evalúa.
- **Relatividad**: el subíndice 0 cambiaba de significado a mitad de solución (`t₀` propio,
  `d₀` contraído), y el alumno que viene de la lección donde `L₀` es la mayor **invierte la
  contracción entera**.
- **Electronegatividad**: dos escalas de Pauling conviviendo, una con dos decimales y otra
  redondeada, en una pregunta que no daba ningún dato (Δχ(O-H) = 1,24 frente a 1,4).
- **Masa relativista**: la lección enseña que está mal definida y su baremo penaliza usarla,
  y tres problemas PAU la calculan sin comentario.

**Notas de producción publicadas como contenido.** Un `common_errors` que decía «Error de
extracción: la función original se perdió en el OCR…», pintado bajo «Errores frecuentes». Un
diagnóstico cuyo único error registrado era «5 posiciones, una por cada carbono» para una
pregunta que pide *nombrar* un compuesto.

**Enunciados irresolubles.** Tres preguntas pedían «calcula» remitiendo a una figura que la
pieza no tiene. Dos tenían el mismo enunciado palabra por palabra con dos longitudes de onda
distintas. Una pide un cuadrado cuando la distancia entre lados opuestos es 6,87 y el lado
mide 3: es un rectángulo.

**LaTeX destruido por escapes de JSON.** Un comando con una sola barra se convierte en
carácter de control más letras: `\tau` quedó en TABULADOR+«au» justo en el aviso que previene
de confundir la vida media con el periodo, y un `\to` en «1/R o0».

## Lo que está bien y conviene no romper

Esto también es resultado, y es la mayor parte del material.

Los 81 problemas del banco PAU de campo gravitatorio: **81 de 81 correctos**, incluidas las
cadenas largas. Las 20 estructuras de Lewis con sus 20 sumas de carga formal cerrando. Las
397 configuraciones electrónicas sin un fallo, y **las cinco excepciones periódicas que el
material afirma existen de verdad** (Be>B, N>O, Mg>Al, P>S, As>Se). Los 198 nombres de
compuestos orgánicos, verificados reconstruyendo el grafo del esqueleto desde el nombre y
re-derivando el nombre canónico. Los recuentos de isómeros, incluido C₂₀H₄₂ → 366.319. Los
34 recuentos de polímeros y combustión. Las 41 piezas de Faraday. Los 10 sentidos de Lenz.
Las 46 integrales indefinidas con su `+C` y ninguna definida con ella. Los 24 problemas de
área partiendo el intervalo en los cortes, sin un área negativa en todo el archivo. Los 50 de
51 sistemas con parámetro, raíces dobles incluidas. Y la distinción geometría electrónica /
molecular está tratada mejor de lo que esperábamos: objetivo propio, dos columnas separadas
con su aviso, bloque de autocomprobación, un test entero y cuatro problemas PAU.

Tres piezas del material **corrigen a la clave oficial y tienen razón** (un determinante
`k²−k−18`, un área `√6`, y las erratas de las plantillas de Valencia, Andalucía y Zaragoza).

## Dos huecos que necesitan tu decisión

**1. Los 785 baremos que no existen.** Recontado con cuidado, separando tres casos que yo
estaba mezclando:

| Curso | Preguntas de examen | Con baremo | Sin la clave | `marks` nulo |
|---|---|---|---|---|
| ESO (`eso_matematicas`) | 244 | 244 | 0 | 0 |
| Bachillerato (`fq_completo`) | 200 | 200 | 0 | 0 |
| Selectividad Física | 602 | 177 | **425** | 0 |
| Selectividad Química | 614 | 254 | **360** | 0 |
| Selectividad Matemáticas II | 568 | 568 | 0 | 14 |
| Selectividad Mat. CCSS | 554 | 540 | 0 (14 con lista vacía) | 0 |

Las 785 son **todas** las preguntas de los bloques `99_…PAU` de Física y Química, que
tampoco tienen `marks`. No es un hueco disperso: es un tipo de lección entero que nunca pasó
por el generador de baremos. Crearlos exige **añadir dos claves**, y la herramienta de
edición rechaza cualquier cambio de estructura, deliberadamente. Si quieres que se escriban,
preparo los bundles con `mark_scheme: []` y `marks` presentes y los agentes los rellenan.

Lo que sí puedo hacer sin pedirte nada: **las 14 de CCSS que tienen la lista vacía** se
rellenan sin tocar la estructura. En cuanto terminen los agentes que están en esos archivos.

**2. Las 14 preguntas con `marks: null` en Matemáticas II.** El visor no pinta nada donde
debería ir la puntuación. Varios agentes me dejaron el reparto propuesto y verificado contra
el enunciado; solo falta cambiar `null` por un número, que es cambio de tipo.

## Lo que queda anotado y no se tocó, con motivo

Datos del mismo compuesto con valores distintos **en exámenes oficiales distintos** (la Ka
del HF con tres valores, el Ksp del Mg(OH)₂, cinco pares redox): cada problema es coherente
con el dato que declara su propio enunciado, y unificarlos sería falsear exámenes reales.
Un `FeBr₂(g)` que químicamente debería ser sólido y cuya corrección **invertiría dos
respuestas**: señalado, sin tocar, porque no se puede consultar el original. Dos problemas
idénticos atribuidos a dos comunidades distintas. Y un rótulo dentro de una figura con
−3,41 donde −13,6/n² da −3,40: los SVG llevan el texto como trazados de glifos, así que
corregirlo exige volver a generar la imagen y ningún agente puede hacerlo desde el JSON.
