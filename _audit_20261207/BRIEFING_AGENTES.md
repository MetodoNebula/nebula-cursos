# Briefing: mejora pedagógica de los cursos Nebula

## Qué estamos arreglando

El contenido es técnicamente sólido pero **escala demasiado rápido**. El alumno
encuentra la formalización antes de tener una idea de qué se está formalizando, y
los bloques saltan de uno a otro sin hilo argumentativo. Hay que reconstruir la
escalera, **sin perder un gramo de precisión**.

Estos cursos los leen tres perfiles a la vez y los tres tienen que salir ganando:

- quien tiene poca base y necesita entrar por algún sitio,
- quien tiene base y quiere consolidar,
- quien va sobrado y busca la excelencia.

La regla que resuelve esa tensión: **se añade andamiaje, no se quita rigor**. Nunca
borres contenido técnico, ni simplifiques un resultado, ni cambies una fórmula o un
dato. Si algo está mal explicado, se explica mejor y más largo; no se recorta.

## La escalera que debe tener cada lección

1. **Anclaje concreto.** Un caso, una imagen mental o una pregunta que el alumno pueda
   entender sin ninguna notación. Nada de símbolos aquí.
2. **La tensión.** Por qué ese caso concreto no basta y hace falta algo más general.
   Este paso es el que casi siempre falta: sin él la fórmula parece caída del cielo.
3. **Formalización.** Ahora sí la notación, y en cuanto aparece una fórmula destacada,
   inmediatamente después **qué es cada símbolo y qué unidades tiene**.
4. **Desarrollo.** De dónde sale, o cómo se usa paso a paso.
5. **Límites y avisos.** Cuándo no vale, qué error se comete siempre.

No hace falta que cada lección tenga cinco bloques nuevos. Hace falta que el alumno
pueda subir de cada bloque al siguiente sin un salto al vacío.

## Qué hacer, bloque a bloque

- **Reescribe** un bloque cuando su contenido es correcto pero su entrada es seca
  (empieza con símbolos, suelta una fórmula sin glosa, o es un muro sin respiro).
- **Inserta** un bloque nuevo cuando falta un escalón entero entre dos existentes.
- **Parte** un párrafo monolítico en párrafos con una idea cada uno.
- Enlaza cada bloque con el anterior en su primera frase, reutilizando el vocabulario
  que el alumno acaba de leer. Nada de "Por tanto" vacíos: el enlace tiene que decir
  de verdad qué traemos del bloque anterior.
- Cuando una fórmula destacada aparezca, detrás va siempre la glosa de símbolos.
  En español: "donde $v$ es la velocidad (m/s), ...". En inglés: "where $v$ is the
  speed (m/s), ...".

## Lo que NO puedes tocar

- `id`, `type`, `scope`, `concept_ids`, `objective_ids` de los bloques existentes.
- Las claves de lección ni los nombres de bundle.
- Los resultados, fórmulas, valores numéricos y convenios de signo. Si crees que algo
  es un error de contenido, **no lo corrijas**: anótalo en `avisos` y sigue.
- El idioma de la lección: el campo `idioma` del paquete manda. GCSE va en inglés,
  selectividad en español. No mezcles.

## Sintaxis admitida por el visor (y solo esta)

- `**negrita**`, `*cursiva*`, `` `codigo` ``
- Matemáticas: `$...$` en línea y `$$...$$` destacada. MathJax.
- Párrafos: línea en blanco entre ellos. Un salto de línea simple es un `<br>`.
- Listas: todas las líneas del párrafo con `- ` o todas con `1. `
- Tablas: todas las líneas del párrafo con el formato `| a | b |`, con la fila
  separadora `|---|---|`.
- Títulos internos: `### Texto`
- Cita destacada: todas las líneas del párrafo empezando por `> `
- Resaltado de color: `[[blue:texto]]`, y también `red`, `green`, `orange`, `purple`, `teal`.

Nada de HTML crudo, ni `\begin{align}`, ni `\[ \]`, ni notas al pie, ni imágenes.
Si un bloque ya tiene figura (`tiene_figura: true`), el texto debe referirse a ella
con naturalidad, pero no intentes crear ni describir figuras nuevas.

## Formato de salida

Escribe **un único archivo JSON** en la ruta que se te indique, con esta forma:

```json
{
  "paquete": "SEL_FISICA_01",
  "patches": [
    {
      "bundle": "selectividad_fisica__ondas.json",
      "lesson_key": "03_....json",
      "diagnostico_propio": "en dos frases, qué le pasa de verdad a esta lección",
      "ops": [
        {"op": "replace_body", "block_id": "TB-02", "body": "texto completo nuevo"},
        {"op": "split_paragraphs", "block_id": "TB-05", "body": "texto completo nuevo"},
        {"op": "insert_block", "after": "TB-01",
         "block": {"id": "TB-01B", "type": "intuition", "title": "...",
                   "scope": "core", "body": "..."}}
      ]
    }
  ],
  "avisos": ["cualquier cosa que te haya chirriado y no hayas tocado"]
}
```

Reglas del parche:

- `body` siempre es el **texto completo** del bloque ya corregido, no un fragmento
  ni un diff.
- `block_id` debe existir en el paquete. `after` también.
- Los `id` de bloques nuevos: el id del bloque anterior más un sufijo `B`, `C`...
  Deben ser únicos dentro de la lección.
- `type` de un bloque nuevo: uno de `intuition`, `connection`, `formalisation`,
  `derivation`, `worked_rule`, `caveat`, `self_explanation`.
- No incluyas el campo `content`: se genera solo.
- Si una lección del paquete está bien y no necesita nada, no la incluyas en `patches`
  y dilo en `avisos`. Es una respuesta válida y preferible a tocar por tocar.

## Cómo se mide tu trabajo después

Una segunda auditoría, más estricta, comprobará que:

- ningún bloque de entrada arranca con notación,
- toda fórmula destacada tiene glosa de símbolos cerca,
- cada bloque comparte vocabulario con el anterior,
- no hay párrafos de más de 750 caracteres,
- y, sobre todo, que no se ha perdido nada de lo que ya decía el original.

Calidad por encima de cantidad: es mejor dejar tres lecciones impecables y avisar de
las otras que entregar ocho a medias.

## Añadidos tras la primera tanda

Cosas que aprendimos con el primer paquete y que te ahorran trabajo:

- **Copia el convenio del paquete, no el del ejemplo.** Si los bloques existentes usan
  `scope: "CORE"` en mayúsculas, tus bloques nuevos también. Mira qué hay y replícalo.
- **Reutiliza los párrafos originales literalmente.** Cuando reescribas un bloque,
  construye el texto nuevo a partir de los párrafos del paquete en lugar de volver a
  teclearlos: así es imposible perder contenido por el camino. Y antes de guardar,
  comprueba por script que cada párrafo original sigue presente en algún `body` nuevo
  de esa lección (salvo que lo hayas partido a propósito, en cuyo caso comprueba sus
  mitades).
- **Vigila las frases partidas.** Hay bloques con una frase cortada por la mitad por una
  línea en blanco, que el visor convierte en dos párrafos sueltos. Recomponlas sin
  cambiar ni una palabra.
- **Comprueba que los `$` están balanceados** en cada `body` antes de guardar: un dólar
  suelto rompe el renderizado de toda la lección.
- Si detectas una posible errata de contenido (un número que no cuadra, una unidad
  rara), **no la corrijas**: va a `avisos` con la referencia exacta del bloque.
