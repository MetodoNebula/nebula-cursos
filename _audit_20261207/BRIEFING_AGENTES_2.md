# Briefing segunda tanda — criterio endurecido

Lee primero `BRIEFING_AGENTES.md` entero: todo lo que dice sigue vigente (la
escalera, qué no se puede tocar, la sintaxis del visor, el formato del parche,
los añadidos del final). Esto son las diferencias de esta segunda tanda.

## En qué se diferencia este lote

Las lecciones de la primera tanda estaban claramente rotas. Estas no: ya pasaron
el primer filtro y lo que queda son acabados finos. El listón ahora es más alto y
el diagnóstico que traes en el paquete usa estos nombres:

- **ENTRADA_SECA** — los primeros 220 caracteres de un bloque van cargados de
  notación. El alumno abre el bloque y lo primero que ve son símbolos.
- **SALTO_SIN_ENLACE** — ese bloque no comparte vocabulario con el anterior y no
  empieza enlazando. El hilo se corta ahí.
- **FORMULA_SIN_GLOSA** — hay una fórmula destacada y cerca no se dice qué es
  cada símbolo ni en qué unidades va.
- **ARRANQUE_FRIO** — la lección entera abre con notación.
- **PARRAFO_LARGO** — más de 750 caracteres sin respiro.
- **MURO** — bloque largo y casi todo notación.

## La trampa de esta tanda: no rellenar

Como el listón es alto, muchas marcas van a ser falsos positivos. Casos típicos
que **no hay que tocar**:

- un bloque `TH-AUTOTEST`, que tiene formato fijo y suele estar bien;
- un bloque que es deliberadamente una tabla o un formulario de consulta;
- un bloque cuyo enlace con el anterior es conceptual aunque no repita palabras;
- una fórmula cuyos símbolos se acaban de glosar en el bloque de al lado.

Si una marca no se sostiene, **déjala y explícalo en `avisos`**. Una lección que
no necesitaba nada y se queda como está es un buen resultado. Añadir una frase de
enlace vacía del tipo «Por tanto, continuemos» para callar al auditor empeora el
texto: eso es exactamente lo que no queremos.

El criterio para intervenir es uno solo: **¿se sube mejor por aquí después del
cambio?** Si la respuesta no es un sí claro, no toques el bloque.

## Dos cosas prácticas

- Trabaja en un **directorio de scratch propio** (`$HOME/<tu_paquete>/`). En la
  primera tanda varios agentes compartieron `$HOME/work` y se pisaron los scripts.
- Tus paquetes están en `_audit_20261207/packets2/` y tu parche va a
  `_audit_20261207/patches2/`.
