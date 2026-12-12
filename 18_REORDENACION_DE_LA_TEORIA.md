# La reordenación de la teoría: qué era y dónde estaba

Esta es la pasada que aprobaste con una palabra. Lo que sigue es lo que resultó ser, que no es
lo que te describí cuando te la ofrecí.

## Lo que te dije y en qué me equivoqué

Te dije que **271 bloques de teoría de 3.738** arrastraban al principio un párrafo del bloque
anterior, y te lo ofrecí como una lista de defectos. Esa cifra no servía, y falla por los dos
lados a la vez.

**Falla por exceso**: la medí comparando las palabras del primer párrafo con el título del
bloque, y eso marca en falso dos cosas muy comunes. Los títulos que son lemas («Dos preguntas
sobre el cambio», «¿Dónde está el centro de los datos?») no comparten palabras con un cuerpo
correcto. Y los títulos con notación («Primer principio: ΔU = Q − W») tampoco: su bloque abre
hablando del calor que se reparte entre expansión y energía interna, que *es* el primer
principio, pero no comparte ni una palabra con el título.

**Falla por defecto, y mucho más grave**: la forma más frecuente del defecto no se ve
comparando con el título. En cinco de las nueve unidades de matemáticas afectadas, lo
dominante es que **el bloque trae su propio contenido en dos capas**, una breve y otra
desarrollada, con la misma definición y el mismo ejemplo cuatro líneas más abajo. Eso encaja
perfectamente con su título, así que mi medida lo daba por limpio. Un agente leyó sus 105
bloques y encontró **70 con defecto** donde yo había marcado muchos menos.

**Y me equivoqué en la dirección, dos veces.** Primero te dije que el prefijo era el resumen
del bloque anterior. Dos agentes me corrigieron diciendo que es del bloque **siguiente**, y uno
mostró una cadena limpia de cuatro eslabones en trigonometría: la cabecera de [1] es el tema de
[2], la de [2] el de [3], la de [3] el de [4]. Generalicé eso y se lo pasé a los demás como
regla. **Un tercer agente lo desmintió con las cuentas hechas**, y tenía razón: en sus tres
archivos contó 21 bloques que se repiten a sí mismos, **15 con el dueño en un bloque anterior**,
14 en uno posterior y 7 en otra lección. Me dijo, con razón, que la regla «busca el dueño hacia
adelante» le habría hecho fallar la mitad de los casos.

Así que **la dirección es mixta y no sirve como regla**. Lo que sí funciona, y es lo que hay que
usar: buscar la segunda copia **en toda la lección**, en los dos sentidos, y quedarse con la
versión que llega acompañada de su deducción o de su condición de uso. La consecuencia práctica
que te dije sigue en pie —quitar domina sobre mover, y el prefijo no va al bloque anterior— pero
no por la razón que te di.

## Dónde está el defecto y dónde no

Esto es el resultado más útil de la pasada, y es un mapa, no una estimación.

| | bloques leídos | con defecto |
|---|---|---|
| **`eso_matematicas`** | 800 | **512** |
| `fq_completo` (física y química, ESO a Bachillerato) | 1.024 | **0** |
| Selectividad (los cuatro cursos) | medido por nueve agentes | **0** |

Los ceros no son estimaciones: tres agentes leyeron a mano los 1.024 bloques de física y
química —215 de química de 4.º, 346 de física de ESO y 4.º, 463 de 1.º de Bachillerato— sin un
solo caso, y dejaron los diecisiete archivos byte a byte intactos. Lo verifiqué comparando los
ficheros. En Selectividad lo midieron nueve agentes por separado mientras auditaban contenido.

La razón de la diferencia es que **no es el mismo material**. En física y química el patrón es
uniforme y correcto: el bloque de apertura da el gancho y la definición de su propio tema, los
intermedios abren con **una frase de bisagra de una línea** que nombra lo anterior para
engancharlo —no con un resumen que repite la fórmula—, y los dos últimos son síntesis y
autotest, que recapitulan a propósito.

Dentro de matemáticas de ESO también es desigual: la unidad de fundamentos está limpia del
todo (0 de 51 bloques; es de una sola fuente y cada bloque es un párrafo largo), mientras
geometría analítica llega al 74 % y funciones al 66 %.

## Las cuatro formas

- **A — el prefijo resume otro bloque de la lección.** Se quita si ese bloque ya lo dice.
- **B — el prefijo resume su propio bloque.** Dos capas del mismo contenido. Es la más
  frecuente y solo se puede quitar. Ejemplo: un bloque definía la media como «la suma de todos
  los valores dividida entre cuántos hay, $\bar x=\sum x_i/N$» y cuatro líneas después «la
  media es la suma de todos los valores dividida entre el número de datos,
  $\bar x=\sum x_i/N$».
- **C — trae contenido único que no tiene bloque propio en ninguna parte.** Se mueve.
- **D — el intruso no está dentro de un bloque: el intruso *es* el bloque.** Bloques enteros
  marcados `provenance: ENRICHMENT`, añadidos al final de la lección, que repiten un bloque
  anterior con otro título. Esta **no se arregla**: fundirlos cambiaría el número de bloques.
  Un agente la acotó con un `grep` por los 92 bundles: está en **tres archivos** y nada más —
  `U-B1F-04` (14 bloques, el máximo), `U-4F-05` (10) y `U-4Q-03` (7). El peor caso: en una
  lección de Kirchhoff, **dos bloques con el título idéntico** diciendo lo mismo.

Y el intruso no siempre va delante: puede ir al final (en una unidad entera era *siempre* al
final) o en medio, partiendo en dos el desarrollo propio.

## A veces no era desorden

Tres hallazgos que valen por sí solos:

- En la lección de Gauss de sistemas e inecuaciones, **cinco bloques seguidos tenían texto
  ilegible**: remitían a objetos que estaban en otro bloque («De la 3.ª ecuación», «el paso
  1»).
- En funciones lineales, el alumno leía «…es perpendicular a $y=-\frac13x+5$, porque
  $3\cdot(-\frac13)=-1$. **Eso solo ocurre cuando $n=0$**». El «Eso» era la proporcionalidad
  directa, cuya frase de entrada se había comido la costura: **el alumno aprendía que la
  perpendicularidad exige $n=0$**.
- En trigonometría, el teorema del coseno **no estaba enunciado en su propio bloque**: el
  bloque decía «Aquí $C$ es el ángulo comprendido…» refiriéndose a una fórmula pegada al
  final del bloque anterior. Y en otra lección los cuerpos de dos bloques estaban
  directamente cruzados.

## Lo que se hizo

**371 cambios registrados** en doce unidades de matemáticas de ESO: unos 550 párrafos
retirados por duplicados y unos 150 movidos al bloque al que pertenecen. Cada cambio queda
registrado con el texto completo de antes y de después, así que es revertible uno a uno.

Verificación sobre los archivos resultantes: **el mismo número de bloques que al empezar**,
ninguno vacío, `body` idéntico a `content` en todos, número de `$` y de `$$` par en todos,
estructura idéntica a la copia previa, y las 754 lecciones cargando en el visor real sin un
error de página.

## Dos cosas que hay que decir

**Un agente deshizo sin darse cuenta una corrección anterior.** Al revertir sus propios
cambios restauró desde una copia de seguridad que era previa a su sesión, y con ella volvió
una errata que ya estaba arreglada: «partes por billón» para ppb, que es un falso amigo porque
el billón español es 10¹². La detecté comparando el archivo con lo que ya estaba en tu disco,
la recuperé, y arreglé la causa: la herramienta de edición daba a cada agente una copia que
podía ser anterior a su propio trabajo. Ahora cada uno tiene la suya.

**Otro agente corrigió su propia pasada al terminar.** Tras avisarle de que no todo duplicado
se puede borrar, revisó sus siete casos de dueño posterior y encontró dos en los que se había
equivocado: había quitado los tres enfoques de la probabilidad y la fórmula de $r$, cuyo
desarrollo está en una lección posterior pero que los ejercicios de su propia lección ya
necesitan. Los devolvió. Como lo hizo después de que yo subiera sus archivos, en tu disco había
quedado la versión con los dos errores: lo detecté comparando, y he vuelto a subir los dos
archivos corregidos.

**Un agente llegó a mover cuatro párrafos y los revirtió él mismo**, al encontrar en el propio
JSON la prueba de que se equivocaba: el campo `student_text` de esos bloques describía el
cuerpo tal como estaba, con los párrafos que él había movido dentro. Lo descuadrado eran tres
títulos, que no podía cambiar. Saldo neto de su pasada: cero.

## Lo que queda, y es tu decisión

- **Los 31 bloques de la forma D** en los tres archivos citados. No se arreglan reordenando.
- **Cinco figuras desplazadas**, confirmadas una a una comprobando que el bloque que desarrolla
  el tema se había quedado sin ninguna. No se pueden mover sin cambiar la longitud de una lista
  `assets`. Un agente propuso un intercambio que conservaba las longitudes, lo comprobé y **no
  arregla el defecto**: movería el problema a otro bloque.
- **Seis títulos que no corresponden a su cuerpo**, que reordenar no arregla porque el campo
  `title` está fuera de alcance. Los seis están identificados con su lección y su número de
  bloque en los informes de los agentes.
- **Tres bloques que quedaron con un solo párrafo** porque el resto pertenecía a otro bloque, y
  uno de ellos deja su lección sin ningún ejemplo de modelización. Rellenarlo sería escribir
  contenido nuevo.
