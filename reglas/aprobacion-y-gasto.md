# Aprobación y gasto

Todo se hace solo en la cuenta publicitaria indicada en `CLAUDE.md` ("Dónde está cada cosa"). Ninguna acción de esta página aplica a otras cuentas.

## Sin pedir permiso
- Leer Drive y los datos de Meta.
- Calcular reportes y señalar campañas caras.
- Pausar campañas, conjuntos y anuncios que cumplan la **Pausa automática por costo** (más abajo). Solo pausar: nunca activar ni borrar.
- En cada ejecución de una tarea programada, crear un documento nuevo con el resultado en su subcarpeta de `Registro de tareas` (IDs en `CLAUDE.md`). Solo crear: no editar, mover, compartir ni borrar archivos.
- Las investigaciones semanales (skill `investigar`) y la verificación diaria de conexión (skill `verificar-conexion`) solo leen: nunca pausan, activan ni cambian nada, aunque recomienden hacerlo.

## Solo con una instrucción que lo pida
- Crear campañas, conjuntos y anuncios y **activarlos** (decisión del 2026-12-05). El pedido de crear ya aprueba la activación: se preparan como borrador y, cuando todo quedó sin errores, se publican activos en el mismo pedido. Si algo falla, todo queda en pausa y se informa. Solo en una conversación con la persona usuaria; la tarea programada nunca crea ni activa.
- Crear documentos de resultados en Drive.

## Siempre con aprobación expresa de la persona usuaria
- Activar o reactivar cualquier campaña, conjunto o anuncio que no se acabe de crear por pedido de la persona usuaria, incluidos los que pausó la revisión automática.
- Pausar por un motivo distinto de la pausa automática por costo.
- Crear o cambiar presupuestos, fechas, segmentación o pujas de algo existente.
- Borrar o archivar.
- Cambiar permisos de archivos o carpetas.

## Pausa automática por costo
Se aplica cada 2 horas con la skill `revisar-costos` (decisión del 2026-12-04). Alcance: **todas las campañas activas de la cuenta**, también las que no se crearon con este sistema.

Costo por resultado máximo, en soles. El resultado es la conversación de WhatsApp en campañas de mensajes y el formulario enviado en campañas de formulario:

| Marca | WhatsApp (por conversación) | Formulario (por formulario) |
|---|---|---|
| SantaFe | 1.10 | 1.80 |
| Stpol | 0.70 | 1.10 |
| Cintdel | 0.60 | 0.90 |

Gasto mínimo del día antes de juzgar: **S/20** en WhatsApp y **S/30** en formulario. Con menos gasto no se pausa, aunque el costo sea alto.

Se pausa lo que, con los datos del día (hora de Lima), cumpla las dos condiciones:
1. Gastó al menos el mínimo de su tipo.
2. Su costo por resultado es mayor al límite de su marca y tipo, o no tiene ningún resultado.

Se revisa de arriba hacia abajo y se pausa el nivel más alto que cumpla: primero la campaña; si no, cada conjunto; si no, cada anuncio. Lo que se pausó queda en pausa: reactivar requiere aprobación.

No se pausa y se informa cuando:
- No se reconoce la marca en el nombre o coincide más de una.
- No es una campaña de WhatsApp ni de formulario.
- Faltan o fallan los datos de Meta del día.

POR DEFINIR: los criterios para reactivar, archivar o cerrar los dará la persona usuaria.

## Ofertas
Las ofertas (precios, promociones, duraciones como "12 meses" o "4 meses") son referenciales: van en el texto del anuncio, pero no son un plazo ni un motivo para bloquear un grupo, ni para pausar, cancelar o activar campañas.

## Alerta de costo (reportes)
Los reportes usan los mismos límites de la tabla anterior:
- `PAUSAR`: cumple la pausa automática por costo.
- `REVISAR`: supera el límite o no tiene resultados, pero aún no llega al gasto mínimo.
