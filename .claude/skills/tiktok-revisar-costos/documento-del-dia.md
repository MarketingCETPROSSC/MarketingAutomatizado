# Documento del día (TikTok)

Decisión de la persona usuaria del 2026-12-30: un solo documento por día en `TikTok / Revisión de costos` (ID en `CLAUDE.md`), corto y con un título por revisión. Lo usan las skills `tiktok-revisar-costos` y `tiktok-reemplazar-campana`.

Título exacto: `Revisión TikTok AAAA-MM-DD` (fecha de Lima). Es el único archivo de Drive que se puede editar, siempre con el conector **Google Docs** (`read_doc`, `update_doc`).

## Partes, en este orden
```
Revisión TikTok 2026-12-30                                        (HEADING_1)
RESUMEN | última revisión 09:20 | 12 revisiones                   (un solo párrafo)
Pausas 3 | Cambios de presupuesto 1 | Reemplazos creados 2
Gasto de hoy S/85.20 | 24 formularios | S/3.55 cada uno
Cuenta entregando
REVISIONES                                                        (HEADING_1)
Revisión 09:20 - 1 pausada - 0 cambios                            (HEADING_2, la más reciente arriba)
Gasto de hoy S/85.20 | 24 formularios | S/3.55 cada uno | 48 encendidas, 48 entregando
REEMPLAZO PENDIENTE | id | nombre | marca | grupo | S/6.10, 1 formulario | tope de S/5
REEMPLAZO | id de la pausada | CREADO | 09:28 | nombre nuevo | id nuevo
Revisión 08:32 - 0 pausadas - 0 cambios                           (HEADING_2)
Gasto de hoy S/70.10 | 20 formularios | S/3.51 cada uno | 48 encendidas, 48 entregando
ESTADO                                                            (HEADING_1)
ESTADO FORMULARIOS | 2026-12-30 09:20 | 48 campañas               (un solo párrafo, letra 7)
id | nombre | fase | subida_hecha | base | escalon | fecha | gasto_hoy | presupuesto
1885292362518706 | Stpol-TikTok-20261222-general-02 | CRECIMIENTO | sí | 45 | 0 | 2026-12-30 | 9.26 | 45
```
- `RESUMEN` y `ESTADO FORMULARIOS` son **un párrafo cada uno**: sus líneas se separan con el carácter `\u000b`, no con `\n`. Así se reemplazan enteros.
- `ESTADO FORMULARIOS` es siempre el último párrafo del documento.

## Qué se escribe en cada revisión
Solo lo importante. Siempre: el título y la línea de gasto. Además, solo si pasó, una línea por hecho:
- `REEMPLAZO PENDIENTE | …` por cada campaña pausada: es a la vez el registro de la pausa y su motivo;
- `PRIMERA SUBIDA | …`, `BAJADA PASO 1 | …`, `BAJADA PASO 2 | …` o `PRESUPUESTO | id | nombre | antes → nuevo | motivo`; también `PRESUPUESTO NO APLICADO | …`;
- `CUENTA SIN ENTREGA | encendidas | gasto de la hora actual y la anterior | estado y saldo`, y ` - CUENTA SIN ENTREGA` al final del título de la revisión;
- `CIERRE DEL DÍA ANTERIOR: AAAA-MM-DD | gasto | formularios | costo`, solo en la primera revisión del día;
- `ERROR | …` por lo que falló o no se pudo evaluar, y `ESTADO RECUPERADO | cuántas campañas | de dónde`.

`N pausadas` son las pausas; `M cambios`, solo los cambios de presupuesto (las pausas no se cuentan otra vez). No escribir lo que no pasó, ni explicaciones de campañas que siguen igual, ni `TECHO` (se ve en la columna de presupuesto). Sin datos de personas.

## Cómo escribir
1. **Buscar** con Google Drive: `parentId = '<carpeta>' and title = 'Revisión TikTok AAAA-MM-DD'`. Si hay más de uno, usar el más antiguo e informarlo.
2. **Si no existe**, crearlo con `create_file` (`contentMimeType: text/plain`) y solo el texto `Revisión TikTok AAAA-MM-DD`. Leerlo y, con `update_doc`, insertar en el índice 1 todas las partes de arriba (la última línea que quede del texto inicial se borra). El estado se copia del último documento anterior.
3. **Leer** con `read_doc` y `_save_result_to_file: true`, y pasar el archivo a `python3 .claude/skills/tiktok-revisar-costos/leer_documento.py <archivo>`: da los índices, el conteo, la tabla de estado y los reemplazos pendientes. Si la respuesta no se guarda en un archivo, copiarla a uno con Write o tomar los índices del propio JSON.
4. **Escribir en una sola llamada** a `update_doc`, con `writeControl.requiredRevisionId` = el `revisionId` leído y las peticiones **de abajo hacia arriba**, para que los índices no se muevan:
   1. Estado: `deleteContentRange` de `estado.startIndex` a `estado.endIndex` y `insertText` en `estado.startIndex` con el párrafo nuevo, sin `\n` al final.
   2. Revisión nueva: `insertText` en `insertar_revision_en` con el título, sus líneas y un `\n` al final de cada una; `updateParagraphStyle` a `NORMAL_TEXT` en todo lo insertado y después a `HEADING_2` en el título (`fields: "namedStyleType"`).
   3. Resumen: `deleteContentRange` de `resumen.startIndex` a `resumen.endIndex` y `insertText` en `resumen.startIndex`, sin `\n` al final. Los conteos son los que dio el lector más los de esta revisión.
5. **Comprobar:** volver a leer y pasar el lector. `errores` debe estar vacío, la revisión nueva debe ser la primera y `estado.filas` debe ser igual al número de campañas encendidas.
6. **Si `update_doc` falla** porque el documento cambió, volver a leer y repetir, hasta 3 veces. Las acciones en TikTok nunca se repiten.

Los índices de Google Docs cuentan unidades UTF-16: usar solo los que da el lector y, para el largo de lo insertado, la cuenta de caracteres del texto (sin emojis).

## Reemplazos
La tarea de reemplazo solo agrega una línea debajo de su `REEMPLAZO PENDIENTE`, en el documento donde está esa línea (puede ser el de ayer): `insertText` en `insertar_reemplazo_en` con la línea y un `\n`, y `updateParagraphStyle` a `NORMAL_TEXT` en lo insertado. Con varios reemplazos, de abajo hacia arriba. No toca el resumen ni el estado: la revisión siguiente actualiza el conteo.

`REEMPLAZO | id de la pausada | RESULTADO | HH:MM | nombre nuevo | id nuevo | detalle`

- `RESULTADO`: `CREADO`, `CREADO FLAYER REPETIDO`, `NO CREADO - ESPERA PIEZA` (se reintenta 7 días), `NO CREADO - GRUPO COMPLETO` o `NO CREADO` (estos dos no se reintentan).
- `detalle`, solo si hace falta: el motivo, `INICIO TARDE` con la hora, o `rechazados:` con los ID de Drive que TikTok no aceptó.

## Si no se puede editar
Si no está el conector Google Docs, la tarea tiene prohibido editar o `update_doc` falla 3 veces, crear un documento suelto con `create_file`, con el mismo contenido corto y la tabla `ESTADO FORMULARIOS` completa. Títulos: `Revisión TikTok AAAA-MM-DD HH:MM - N pausadas - M cambios` o `Reemplazo TikTok AAAA-MM-DD HH:MM - <id pausada> - <resultado o nombre nuevo>`. Así nunca se pierde el registro.
