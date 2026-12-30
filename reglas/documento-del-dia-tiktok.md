# Documento del día (TikTok)

Las tareas de revisión y de reemplazo de TikTok no crean un documento en cada ejecución: **editan un solo documento por día**. Pedido de la persona usuaria del 2026-12-30. Meta no cambia.

Este documento también es la memoria de las tareas: guarda el estado de cada campaña y los reemplazos pendientes. Por eso se edita solo como dice esta página.

## Cuál es
- Carpeta: `TikTok / Revisión de costos / Revisión por día` (ID en `CLAUDE.md`).
- Título exacto: `TikTok AAAA-MM-DD`, con la fecha de Lima. Si hay dos con el mismo título, usar siempre el más antiguo.
- Tiene la línea `DATOS PARA LAS TAREAS (no editar)`. Los que no la tienen son resúmenes para la persona usuaria (del 21 al 30/12): no se leen ni se editan.

## Qué contiene
1. Título y totales del día.
2. Una sección por revisión (`Revisión TikTok HH:MM · …`) y por tanda de reemplazos (`Reemplazo TikTok HH:MM · …`), la más reciente arriba. Solo lo importante, una línea por dato. Buscar "Revisión TikTok" dice cuántas hubo.
3. Al final, en letra pequeña, los datos para las tareas:
   - `CIERRE DEL DÍA ANTERIOR: <fecha>` (`sin hacer` hasta que se haga);
   - `ESTADO FORMULARIOS | HH:MM` y una línea `FILA | id | nombre | fase | subida_hecha | base | escalon | fecha | gasto_hoy | presupuesto` por campaña encendida, hasta `FIN ESTADO`. `CERRADA | id` es una campaña que ya salió de la tabla;
   - `REEMPLAZO PENDIENTE | id | nombre | marca | grupo | HH:MM`;
   - `REEMPLAZO HECHO | id pausada | resultado | nombre nuevo | HH:MM`, hasta `FIN PENDIENTES`.

## Leer
- Con `read_file_content` del conector de Google Drive (cuenta `mktstpol`). Agrega barras `\` delante de algunos signos (`subida\_hecha`): ignorarlas.
- **Estado anterior:** el más reciente, por fecha y hora, entre el documento del día (si es la primera revisión, el de ayer) y los documentos sueltos `Revisión TikTok …` o `RECONECTAR TIKTOK - Revisión …` de `TikTok / Revisión de costos`. Los sueltos son los anteriores a este cambio y los de respaldo (abajo).

## Escribir
1. Buscar el documento del día. Si no existe, crearlo con `create_file` (`contentMimeType: text/html`) y el contenido que da `python3 .claude/skills/tiktok-revisar-costos/documento_del_dia.py nuevo AAAA-MM-DD`.
2. Leerlo justo antes de escribir, para tomar los totales actuales y los `id` de sus líneas `FILA`.
3. Escribir los datos en un archivo temporal, fuera del repositorio, y ejecutar el mismo programa con `revision datos.json` o `reemplazo datos.json`. El programa no se conecta a nada: prepara la edición y se detiene si falta la fila de una campaña.
4. Pasar su resultado, sin cambiarlo, como `requests` de una sola llamada a `update_doc` del conector de Google Docs. Se aplica todo o nada, así que nunca queda a medias.
5. **Comprobar:** volver a leerlo. Debe estar una sola vez la sección nueva, con su hora; en una revisión, además `ESTADO FORMULARIOS | HH:MM` con esa hora y una `FILA` por campaña encendida; en un reemplazo, sus líneas `REEMPLAZO HECHO`.

`revision`:
```json
{"hora": "09:17",
 "contadores": {"revisiones": 12, "pausadas": 2, "cambios": 1},
 "aviso": "",
 "pausadas": ["nombre · S/10.20 · 0 formularios · sin formularios hoy"],
 "cambios": ["nombre · S/20 → S/45 · primera subida · costo S/0.90"],
 "notas": ["otras anotaciones de la revisión"],
 "cierre_de": "2026-12-30",
 "ids_en_documento": ["ids de las líneas FILA actuales"],
 "ids_cerradas": ["ids que TikTok confirma en DISABLE o borradas"],
 "filas": [{"id": "", "nombre": "", "fase": "PRUEBA", "subida_hecha": "no", "base": 20, "escalon": 0, "fecha": "2026-12-31", "gasto_hoy": 0, "presupuesto": 20}],
 "pendientes": [{"id": "", "nombre": "", "marca": "", "grupo": ""}]}
```

`reemplazo`:
```json
{"hora": "09:28",
 "contadores": {"reemplazos": 2},
 "reemplazos": [{"id_pausada": "", "nombre_pausada": "", "resultado": "CREADO", "nombre_nuevo": "", "notas": ["id nuevo, inicio, piezas"]}]}
```

- `contadores` lleva los totales que ya tiene el documento, antes de sumar esta ejecución.
- Los `id` van entre comillas. `cierre_de` se escribe solo en la revisión que hizo el cierre; en las demás no se incluye.
- `resultado`: `CREADO`, `FLAYER REPETIDO`, `NO CREADO - ESPERA PIEZA`, `NO CREADO - GRUPO COMPLETO` o `NO CREADO`.

## Si no se puede editar
Si falta el conector de Google Docs, la edición falla o la comprobación no sale bien, **no se pierde el registro**: crear un documento suelto con `create_file` (`contentMimeType: text/plain`) en `TikTok / Revisión de costos`, con el contenido completo y el título de respaldo de la skill, y decir el motivo en el resumen. La ejecución siguiente lo lee y vuelve a intentar con el documento del día. No repetir a ciegas una edición que dio error: leer primero si entró.

## Límites
- `update_doc` solo se usa en el documento del día de esa carpeta, nunca en otro archivo de Drive.
- No mover, compartir ni borrar archivos, ni cambiar lo que escribió otra ejecución, salvo los totales y los datos para las tareas.
- No incluir datos de personas.
