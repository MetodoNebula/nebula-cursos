# Limpieza del material visible para el alumno

**Fecha:** 11 de diciembre de 2026
**Alcance:** los 92 bundles de ESO, Bachillerato y Selectividad (755 lecciones). GCSE e IB, fuera.
**Método:** barrido literal de **todos** los campos que el visor pinta de verdad, no de los que
parecen pintarse. La lista de campos invisibles se obtuvo leyendo `index.html`: hay **130 claves**
en los JSON que el visor no lee nunca (`schema_v2`, `provenance`, `internal_review`,
`student_text`, `related_exercises`, `misconception_id`, `assets[].purpose`, `assets[].tikz`…).
Lo que vive ahí no lo ve nadie y no se ha tocado.

---

## 1. Lo que un alumno leía esta mañana

### 1.1 Códigos internos en medio del texto — 210 sitios

El visor **no muestra nunca** el `id` de un bloque, ejercicio, ejemplo, test, error frecuente o
diagnóstico. `exBlock()` pinta título y enunciado, y las secciones salen en orden y sin numerar.
Así que esto, que estaba en el material, era ilegible:

> «Escribir $i^2=1$ aplicando sin pensar que 'todo cuadrado es positivo' **(MIS-02B01-2)**;
> por definición $i^2=-1$.»

> «Resolver **EX-MR06-S4**, un caso diseñado exactamente para mostrar esta trampa.»

> «Repasa **TH-01-2** y fíjate en la frase clave: «medio material hipotético».»

Arreglados los 210: donde la frase ya identificaba el item, fuera el código; donde el código era
el referente, se describe el item por su contenido o por el título del bloque, que es lo que el
alumno sí ve.

### 1.2 Números de lección que abren otra lección — 162 sitios

El índice numera con el campo `n` de `catalog.json`, no con el nombre del archivo. En las unidades
con una lección partida en dos (`02a`/`02b`, `05a`/`05b`, `11a`/`11b`) o que empiezan en `00_`,
los dos números se separan y el índice va por delante.

> Campo gravitatorio, lección 1: «y en la **lección 8** ocurrirá algo notable: la tercera ley
> quedará deducida». El autor habla de «Satélites I». El alumno abre «Conservación de la energía
> mecánica».

Reparto: campo gravitatorio 101, electromagnetismo 32, ondas 12, muestreo de CCSS 12, óptica 5.
En todos se ha puesto el **título** de la lección de destino, nunca un número: el título es lo
único que no se desajusta si mañana se parte otra lección.

Dentro de esto hay una variante que mi primer barrido no veía, porque el número **sí** coincide:
**la mitad equivocada de una lección partida.** «Lección 5» abre el índice 5, que es `05a`, pero en
nueve sitios de electromagnetismo el autor señalaba contenido que está en `05b` (el $|\Delta V|=E\,d$,
el V/m, las equipotenciales). En campo gravitatorio pasaba lo mismo con `02a`/`02b` en cuatro sitios
—pesar la Tierra y el Sol está en `02b`—. Trece en total, arreglados.

Y un caso que no era desfase sino número mal elegido: una pista de satélites remitía a «la lección 1»
por la hipótesis de masa del satélite despreciable, y esa hipótesis **no está** en la lección de
Kepler (0 apariciones de esas palabras); está en la propia lección de satélites.

Este defecto **no lo introdujo ninguna pasada reciente**: viene de que esas unidades tienen
lecciones partidas desde el origen.

### 1.3 «La opción C» en un test que baraja las opciones — 31 sitios

`viewTest()` baraja las opciones con `Math.random()` **en cada visita** y las reetiqueta A, B, C, D
por posición. Con cuatro opciones, nombrar una letra acierta una vez de cada cuatro. El alumno leía
la justificación de una opción distinta de la que estaba mirando. Reescritas las 31 describiendo la
opción por su contenido.

### 1.4 Ejercicios repetidos palabra por palabra — 8 sitios

Mismo enunciado dos veces en la misma lección (el patrón era casi siempre el ejercicio 2 y el 8:
un fallo de generación). Uno de ellos repetía un **ejemplo resuelto** cuya solución el alumno acaba
de leer. Se ha mantenido la versión con la solución mejor explicada y se han cambiado los datos del
duplicado para que sea práctica nueva del mismo procedimiento, con la aritmética comprobada una a
una.

### 1.5 Ortografía — 1.028 cadenas, barrido completo de los 92 bundles

Lecciones escritas sin acentos: «La formula del area del triangulo», «el companero confunde»,
«no existe correlacion mas que perfecta», «?Por que se equivoca?», «un problema de diagnostico»,
«?Donde aparecera ese cálculo?».

Se barrieron **los 92 bundles**, no una muestra. El método, y este es el punto: no se buscó por una
lista de palabras —eso ya se quedó corto dos veces—, sino al revés. Se saca el vocabulario completo
de la prosa visible de cada archivo (enmascarando `$…$` y los comandos LaTeX), se cruza cada forma
sin tilde con su variante acentuada en el corpus y en un diccionario español, y se revisan **los
tipos de palabra uno a uno** hasta que no queda ninguno sin decidir. Ese es el criterio de parada.

**1.028 cadenas corregidas.** Las tres lecciones peor escritas eran `eso_matematicas__foundations`
(172), `mat_estadistica_bidimensional` (193), `mat_probabilidad` de ESO (154) y
`selectividad_matematicas__mat_probabilidad` (294, el archivo con la densidad de tildes más baja de
los 92). En 60 de los 92 archivos no había nada que corregir.

Incluye **30 signos de apertura** `?` → `¿` y los interrogativos indirectos («indica **cuáles** son
aleatorios», «di **cuántos** hay», «explica **por qué**»), que ninguna búsqueda por palabra ve.

Se midió la densidad de tildes de los 92 bundles para descartar que algún archivo estuviera escrito
entero sin acentos: ninguno lo está, el problema eran lecciones concretas.

La corrección tiene una garantía comprobable, y está comprobada sobre las 1.028: si al texto de
antes y al de después se les quitan todas las tildes y eñes y se normalizan los signos de apertura,
**salen idénticos**. Ni una palabra, ni un número, ni un signo, ni una marca de markdown alterados;
dentro de `$…$`, nada. Las únicas seis excepciones son deliberadas: dos `¿` que faltaban por
completo y cuatro `º` cambiados por `°` en temperaturas.

No se tocaron los `?` que son el hueco a rellenar de una tabla (`| Fuma | 45 | 55 | ? |`) ni el
`$10+18=?$` de una pista, ni las formas que no llevan tilde aunque lo parezca: `periodo`,
`mediatriz`, `logaritmo`, `ion`, `guion`, `solo`, los demostrativos, los plurales en -ones, y los
verbos homógrafos de sustantivo, que se decidieron frase a frase («**Formula** el hidruro de calcio»
frente a «la **fórmula** del área», «Marte **orbita** el Sol» frente a «la **órbita**»).

### 1.6 Nueve tablas descuadradas

El visor partía las filas de una tabla por cada `|`, y en nueve tablas de física hay celdas con
valores absolutos (`$|v|$`, `$|F|$`, `$|a|$`): cada una de esas celdas desplazaba todas las columnas
siguientes. Arreglado **en el visor**, no en los datos: el partidor ahora respeta los tramos entre
`$…$`. Probado contra las filas reales, las nueve cuadran, y cualquier tabla futura con el mismo
patrón también.

### 1.7 Una afirmación falsa, de propina

En geometría métrica, una pista decía: «La proyección $Q$ es **la misma** que en el ejemplo WE1».
No lo es: el ejemplo usa $P(4,3,2)$ con $A(1,2,0)$ y $\vec v=(2,-1,2)$, y el ejercicio guiado usa
$P(5,-1,1)$ con $A(2,0,-1)$ y $\vec v=(1,-2,2)$. Se mantiene lo que sí es cierto (el método) y se
avisa de que los datos cambian.

---

### 1.8 Recuento

**1.509 correcciones** registradas en 48 archivos, una por una, revertibles de forma individual
desde su `.jsonl`: 1.432 `corrige`, 71 `mejora`, 6 `bloquea`. Ninguna cambia la estructura de
ningún JSON: 282 copias por agente comparadas clave a clave, tipo a tipo y longitud a longitud.

---

## 2. Lo que se comprobó y estaba bien

- **0** `$` sin cerrar en los 92 bundles (habría roto MathJax).
- **0** campos visibles vacíos; **0** fichas sin reverso; **0** entradas de glosario circulares;
  **0** resúmenes vacíos; **0** lecciones sin objetivos, sin teoría o sin práctica.
- **0** `mcq` con la clave correcta fuera de sus opciones (3.258 preguntas).
- **0** lecciones fuera de todos los `nav_groups` (desaparecerían del índice).
- **0** referencias a una unidad por su nombre que no exista en su curso.
- Las **5** frases que señalan una figura concreta sin tenerla la tienen en un bloque anterior de
  su propia lección: referencia correcta.
- 92 bundles parsean; 6 proyectos, 755 lecciones; 197 pestañas abiertas en 40 lecciones al azar en
  un Chromium real, **0 errores de página**.
- **0 cambios de estructura** introducidos por los nueve agentes: 282 copias por agente comparadas
  clave a clave, tipo a tipo y longitud a longitud contra el estado en que cada uno encontró su
  archivo.
- Las únicas 126 diferencias de estructura de toda la sesión contra la línea base son las que
  autorizaste: `schema_v2.practice.items[N].hints` pasando de 1 a 2 elementos, el «manda la más
  reciente» de las 126 piezas. Campo invisible.
- El hash combinado de los 92 bundles y el de `index.html` coinciden entre la copia verificada y tu
  disco: `1d68f241…` y `8e3880a0…`.
- Ortografía residual: **0**. De los 18 tipos de palabra que un detector aún marca, los 29 casos
  son todos legítimos, leídos uno a uno: `cuantas más` correlativo, `se lamina`, `no se explicita`,
  `la pregunta seria`, `el prefijo hidrogeno-`, `ganadas o perdidas`, `el suceso que cronometro`,
  `a dónde llego`, y fragmentos de negrita que parten una palabra (`carbón**ico**`).

---

## 3. Lo que sigue abierto, a propósito

- **Los 4 test de la normal de CCSS** guardan `options` como diccionario en vez de lista. El visor
  lo normaliza (`asOptions()`), así que el alumno no lo nota. No se toca el JSON: respeta tu regla
  de estructura.
- **26 cadenas del espejo `schema_v2`** conservan códigos internos. Es invisible y **no es copia
  literal** del texto visible, así que «sincronizarlo» significaría sobrescribir contenido distinto
  sin haberlo comparado. Queda anotado, no tocado.
- **Minutos, horas y «variable» conviven** en el mismo índice de cada curso (629 lecciones en horas,
  120 en minutos, 28 «variable»). Es legible, pero si quieres un formato único, dímelo.
- Y lo que ya habías dejado fuera: los 785 baremos, los prerrequisitos sin remediación posible, el
  campo de remediación que falta en los 334 diagnósticos de Física y Química, y el test adivinable
  por la longitud de la opción.
