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
Se aplica cada hora, a los :30, con la skill `revisar-costos` (decisión del 2026-12-04; cada hora desde el 2026-12-07). La tarea programada está desactivada hasta que la persona usuaria indique el inicio de la automatización. Alcance: **todas las campañas activas de la cuenta**, también las que no se crearon con este sistema.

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

## Presupuesto automático (formularios) — DEFINIDO, NO DESPLEGADO
Definido el 2026-12-07 con la persona usuaria (reunión del equipo; flujo final confirmado ese mismo día). **No se aplica todavía**: ninguna skill ni tarea programada lo ejecuta hasta que la persona usuaria indique el inicio de la automatización. Mientras tanto sigue valiendo "Crear o cambiar presupuestos… siempre con aprobación expresa".

Alcance: solo campañas de **formulario**, de todas las marcas y de toda la cuenta (también las del equipo). WhatsApp no cambia de presupuesto solo.

Umbrales por marca, en soles por formulario (corte = límite × 1.5, decisión del 2026-12-07):

| Marca | Límite (hasta aquí sube) | Corte (sobre esto, pausa directa) |
|---|---|---|
| SantaFe | 1.80 | 2.70 |
| Stpol | 1.10 | 1.65 |
| Cintdel | 0.90 | 1.35 |

- **Bueno:** costo ≤ límite.
- **Malo:** límite < costo ≤ corte.
- **Sobre corte:** costo > corte, o sin ningún formulario.

Cómo funciona, revisando cada 30 minutos con los datos de hoy (hora de Lima):

1. **Prueba:** la campaña nueva empieza con S/50 al día (presupuesto inicial del estándar de formulario). No se decide nada hasta que gaste los S/50. En esa primera evaluación:
   - bueno → sube +S/25 (50 % del inicial) y pasa a crecimiento;
   - malo → tiene una revisión más, sin cambiar el presupuesto. Si en ella es bueno, sube y pasa a crecimiento; si no, se pausa y se crea un reemplazo (punto 7);
   - sobre corte → se pausa y se crea un reemplazo.
2. **Crecimiento** (cada revisión):
   - bueno → sube +S/50 (100 % del inicial);
   - malo → bajada en escalera, siempre sobre el presupuesto que tenía antes de la primera revisión mala:
     - 1.ª mala → queda en el 50 % (ejemplo: S/100 → S/50);
     - 2.ª mala seguida → queda en el 40 % (S/100 → S/40);
     - 3.ª mala seguida → se pausa y se crea un reemplazo;
   - sobre corte → se pausa y se crea un reemplazo.
3. **Si mejora** después de una bajada (vuelve a ser bueno), la escalera se reinicia y sigue la revisión normal: sube +S/50 desde el presupuesto que tenga en ese momento.
4. **Día nuevo:** los datos se reinician a medianoche. Hasta que la campaña gaste S/50 ese día, se mantiene su presupuesto y su lugar en la escalera.
5. **Campañas que ya existen** al desplegar la regla: si llevan más de un día activas, entran directamente en crecimiento.
6. **Sin topes** de presupuesto por campaña ni total (decisión del 2026-12-07): el control del gasto lo hace el costo por resultado, con las bajadas y pausas de los puntos 1 y 2.
7. **Reemplazo:** una tercera tarea programada crea la campaña de reemplazo de la que se pausó (skill `crear-campana`): otros flyers del grupo si los hay; si no, los mismos flyers con otro texto. Se usan las piezas que haya (mínimo 1). Siempre con la misma oferta de la configuración: sin otras promociones ni datos que no estén en ella. Es la única tarea programada que podrá crear y publicar campañas; al desplegarla se cambia también "Solo con una instrucción que lo pida".
8. **Tareas programadas:** dos tareas, una a los :00 y otra a los :30 de cada hora, hacen esta revisión. Cada una deja su documento en la subcarpeta `Revisión de costos`, con cada cambio de presupuesto, pausa y reemplazo.
9. **Tres campañas por grupo**, que compiten entre ellas: cada una con flyers distintos y un texto distinto, sin perder el enfoque de la configuración (plantilla de textos de la persona usuaria).
10. **Relación con la pausa automática por costo:** al desplegarse, para las campañas de formulario esta regla reemplaza a la pausa automática por costo (que juzga con S/30 y pausa al pasar el límite). WhatsApp sigue con la pausa automática.

Las configuraciones de formulario se sacan de las configuraciones de WhatsApp de los asesores (decisión del 2026-12-07).

## Ofertas
Las ofertas (precios, promociones, duraciones como "12 meses" o "4 meses") son referenciales: van en el texto del anuncio, pero no son un plazo ni un motivo para bloquear un grupo, ni para pausar, cancelar o activar campañas.

## Alerta de costo (reportes)
Los reportes usan los mismos límites de la tabla anterior:
- `PAUSAR`: cumple la pausa automática por costo.
- `REVISAR`: supera el límite o no tiene resultados, pero aún no llega al gasto mínimo.
