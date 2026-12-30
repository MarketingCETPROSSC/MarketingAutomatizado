# Documento del día (TikTok)

Decisiones de la persona usuaria del 2026-12-30: un solo documento por día en `TikTok / Revisión de costos` (ID en `CLAUDE.md`), corto, en tablas y con letra pequeña. Lo usan las skills `tiktok-revisar-costos` y `tiktok-reemplazar-campana`.

Título exacto: `Revisión TikTok AAAA-MM-DD` (fecha de Lima). Es el único archivo de Drive que se puede editar, siempre con el conector **Google Docs** (`read_doc`, `update_doc`).

**El formato lo pone el programa `documento.py`** (en esta carpeta). La tarea solo le da los datos: nunca escribir a mano en el documento, ni calcular índices, ni cambiar letras o colores.

## Partes
| Parte | Qué tiene |
|---|---|
| Resumen | Revisiones, gasto, formularios, costo, pausas, cambios y reemplazos del día; debajo, si la cuenta entrega y el cierre de ayer |
| Revisiones de hoy | Una fila por revisión (`Revisión HH:MM`), la más reciente arriba |
| Pausas, presupuestos y reemplazos | Una fila por hecho. En las pausas, la columna **Reemplazo** dice `Pendiente` hasta que la tarea de reemplazo la completa |
| Campañas encendidas | El **estado**: una fila por campaña. Es la tabla que las skills llaman `ESTADO FORMULARIOS` |

Equivalencias con lo que dicen las skills y las tareas:
- Línea `REEMPLAZO PENDIENTE` = fila de una pausa con `Pendiente` en la columna Reemplazo.
- Línea `REEMPLAZO` = lo que se escribe en esa misma celda.
- Pausas, `PRIMERA SUBIDA`, `BAJADA PASO 1`, `BAJADA PASO 2`, `PRESUPUESTO NO APLICADO`, `ESTADO RECUPERADO` y errores = `eventos` (abajo).

## Datos de una revisión
Un archivo JSON. Armarlo con un script de Python a partir de las respuestas de TikTok guardadas en archivos, no copiando números a mano.
```json
{"fecha": "2026-12-30", "hora": "09:20",
 "gasto": 85.20, "formularios": 24, "encendidas": 48, "entregando": 48,
 "sin_entrega": false,
 "ayer": {"fecha": "2026-12-29", "gasto": 820.54, "formularios": 248},
 "eventos": [
  {"tipo": "PAUSA", "id": "1885…", "nombre": "SantaFe-TikTok-20261229-titulacion-04", "marca": "SantaFe", "grupo": "titulacion", "motivo": "S/7.78 con 1 formulario: sobre S/5"},
  {"tipo": "SUBE", "id": "1885…", "nombre": "…", "marca": "Stpol", "grupo": "general", "detalle": "S/20 → S/45", "motivo": "12 formularios a S/0.90"}],
 "estado": ["1885292362518706 | Stpol-TikTok-20261222-general-02 | CRECIMIENTO | sí | 45 | 0 | 2026-12-30 | 9.26 | 45 | 16"]}
```
- `hora`: la de inicio de la revisión. `gasto` y `formularios`: los de toda la cuenta hoy. `entregando`: campañas encendidas en `ACTIVE` o `PARTIAL_DELIVERY`.
- `ayer`: solo en la primera revisión del día (o si el documento dice `pendiente`); si no, `null`.
- `eventos`, solo lo que pasó, con el motivo en pocas palabras. `tipo`: `PAUSA`, `SUBE`, `BAJA`, `NO APLICADO`, `ERROR` (algo falló o no se pudo evaluar) o `AVISO` (por ejemplo, `ESTADO RECUPERADO`). Una `PAUSA` siempre lleva `id`, `nombre`, `marca` y `grupo`: con eso trabaja la tarea de reemplazo. Los `TOPE OMITIDO` y `TECHO` no se anotan.
- `estado`: una línea por campaña encendida **después** de las acciones (sin las pausadas), con 10 columnas: `id | nombre | fase | subida_hecha | base | escalon | fecha | gasto_hoy | presupuesto | formularios_hoy`. Tantas líneas como `encendidas`.
- Si falla la conexión con TikTok: `{"fecha", "hora", "reconectar": "el error"}`, sin lo demás.
- Sin datos de personas.

## Cómo escribir una revisión
Rutas desde la raíz del repositorio; `P` = `.claude/skills/tiktok-revisar-costos/documento.py`.

1. **Buscar** con Google Drive: `parentId = '<carpeta>' and title = 'Revisión TikTok AAAA-MM-DD'`. Si hay más de uno, usar el más antiguo e informarlo.
2. **Leer** el documento del día (o, si no existe, el del día anterior) con `read_doc` y `_save_result_to_file: true`, y pasar el archivo guardado a `python3 P leer <doc.json>`: da el `estado` anterior, los reemplazos `pendientes`, los conteos y los `errores`. El JSON es muy grande: no leerlo directamente.
3. **Si no existe el documento de hoy:** `python3 P crear <datos.json> <salida.html>` y `create_file` con `title`, `parentId` de la carpeta, `contentMimeType: text/html` y `textContent` = el contenido del archivo. Si la sesión permite pasar un texto largo por archivo, `textContent` = `sha256:<hash del archivo>:<ruta absoluta>`. Con `reconectar`, agregar a los datos el `estado` del último documento y `estado_de` con su fecha y hora.
4. **Si ya existe:** volver a leerlo justo antes de escribir, `python3 P revision <doc.json> <datos.json>` y llamar a `update_doc` **una sola vez** con exactamente lo que imprime (`documentId`, `writeControl` y `requests`, en el mismo orden y sin quitar nada).
5. **Comprobar:** volver a leer con `read_doc` y `python3 P comprobar <doc.json> <datos.json>`. Debe decir `"bien": true`.
6. **Si `update_doc` falla**, nada se escribió: volver al punto 4, hasta 3 veces. Las acciones en TikTok nunca se repiten.

Si el programa termina con `ERROR:`, corregir los datos que indica; no saltarse la comprobación.

## Reemplazos
Por cada reemplazo, en el documento donde está su fila `Pendiente` (puede ser el de ayer), leerlo y usar `python3 P reemplazo <doc.json> <datos.json>`; llamar a `update_doc` con exactamente lo que imprime y volver a leer para comprobar. No toca nada más: la revisión siguiente actualiza el conteo.
```json
{"id": "id de la pausada", "hora": "09:28", "resultado": "CREADO", "nombre": "nombre nuevo", "id_nuevo": "id nuevo", "detalle": "opcional"}
```
- `resultado`: `CREADO`, `CREADO FLAYER REPETIDO`, `NO CREADO - ESPERA PIEZA` (se reintenta 7 días), `NO CREADO - GRUPO COMPLETO` o `NO CREADO` (estos dos no se reintentan).
- `detalle`, solo si hace falta: el motivo, `INICIO TARDE` con la hora, o `rechazados:` con los ID de Drive que TikTok no aceptó.
- `pendientes` del lector son los que siguen abiertos: los `Pendiente` y los `Espera pieza`.

## Si no se puede editar
Si no está el conector Google Docs, la tarea tiene prohibido editar o `update_doc` falla 3 veces, crear un documento suelto con `create_file` en la misma carpeta. Así nunca se pierde el registro:
- Revisión: el mismo HTML de `crear`, con título `Revisión TikTok AAAA-MM-DD HH:MM - N pausadas - M cambios`.
- Reemplazo: texto simple con los datos del reemplazo, con título `Reemplazo TikTok AAAA-MM-DD HH:MM - <id pausada> - <resultado o nombre nuevo>`.
