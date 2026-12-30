---
name: tiktok-revisar-costos
description: Revisa en TikTok Ads el costo por formulario del día (y el cierre de ayer) de todas las campañas de formulario activas de la cuenta de TikTok y sube, baja o pausa su presupuesto según el presupuesto automático de `reglas/aprobacion-y-gasto.md` (sección TikTok). Anota cada revisión en un solo documento de Drive por día. La ejecutan tareas programadas propias de TikTok, cada 45 minutos; usar también cuando se pida revisar costos de TikTok. Para Meta se usa `revisar-costos`.
---

# Revisar costos en TikTok

Es la versión TikTok de la skill `revisar-costos`. Las reglas están solo en `reglas/aprobacion-y-gasto.md`, secciones "Presupuesto automático (formularios)" y "TikTok". Leerlas en cada ejecución; no copiarlas en otro lugar.

Solo la cuenta de TikTok de `CLAUDE.md`, con el conector `TikTok for Business`. No toca Meta.

**Qué revisa:** todas las campañas activas de formulario (objetivo `LEAD_GENERATION`) de la cuenta, es decir, las encendidas (`ENABLE`), gasten o no (regla, sección TikTok, "Campaña activa"), del sistema (`Marca-TikTok-AAAAMMDD-grupo-NN`) y del equipo. Nunca lee los formularios recibidos (`lead_get` ni similares): solo cuenta cuántos hay.

## 1. Traer los datos del día
- Fecha y hora de hoy en hora de Lima (la cuenta de TikTok también usa `America/Lima`).
- **Campañas activas** (todas las encendidas):
  - `smart_plus_campaign_get` con `filtering.effective_statuses: ["ACTIVE", "PARTIAL_DELIVERY", "NOT_DELIVERED", "UNDER_REVIEW", "SCHEDULED"]`, `include_effective_status: true`, `page_size: 1000`; campos `campaign_id`, `campaign_name`, `objective_type`, `budget_optimize_on`, `budget`, `operation_status`, `create_time`. Quedarse con todas las de `operation_status: ENABLE`. No filtrar solo por `ACTIVE`: cuando la cuenta se para, TikTok pasa las campañas a `NOT_DELIVERED` y parecería que no hay ninguna. `PARTIAL_DELIVERY` es una campaña que gasta con solo una parte de sus anuncios aprobada: se juzga igual que las demás.
  - Las campañas que no son Smart+ (si el equipo crea alguna): `campaign_get` vía `tool_execute`, y quedarse con las de `operation_status: ENABLE` que no hayan venido ya en la consulta anterior (mismo `campaign_id`).
  - Recorrer todas las páginas (`page_info.total_page`).
  - **Comparar con la tabla `ESTADO FORMULARIOS` anterior:** si una campaña de la tabla no vino, consultarla con `filtering.campaign_ids`. Si sigue en `ENABLE`, se revisa como las demás.
- **Grupos de anuncios:** `smart_plus_adgroup_get` con `filtering.campaign_ids` = las campañas activas; campos `campaign_id`, `adgroup_id`, `adgroup_name`, `budget`, `budget_mode`, `operation_status`, `effective_status`, `optimization_goal`.
- **Gasto y formularios de hoy:** `report_integrated_get` con `report_type: BASIC`, `data_level: AUCTION_CAMPAIGN`, `dimensions: ["campaign_id"]`, `metrics: ["campaign_name","objective_type","spend","conversion","cost_per_conversion"]`, `start_date` = `end_date` = hoy, `page_size: 1000`, y `filtering` con `campaign_ids` (hasta 100 por consulta).
- **Gasto de la cuenta por hora:** `report_integrated_get` con `report_type: BASIC`, `data_level: AUCTION_ADVERTISER`, `dimensions: ["advertiser_id","stat_time_hour"]`, `metrics: ["spend"]` y `start_date` = `end_date` = hoy. Sumar la hora actual y la hora anterior completa. Entre las 00:00 y las 00:59, la hora anterior es la de las 23:00 de ayer: hacer una segunda consulta con la fecha de ayer.
- **Cuenta sin entrega:** aplicar la regla (sección TikTok, "Cuenta sin entrega") con esa suma. Solo si se cumple, consultar `advertiser_info_get` (`status` y `balance`). Si no se cumple, no consultar ni mencionar el saldo. Si falla la consulta por hora, decirlo y no afirmar que la cuenta está parada.
- Formularios = `conversion` (no `result`). Gasto = `spend`, en soles. Una campaña sin fila en el reporte tiene 0 de gasto y 0 formularios.
- Identificar cada campaña por su `campaign_id`, nunca por su nombre.
- Si una consulta falla o la cuenta no se puede consultar: no cambiar nada e informarlo.

## 2. Clasificar
- Solo campañas activas con objetivo `LEAD_GENERATION`. Las demás no se tocan y se informan.
- **Marca**, sin distinguir mayúsculas, primero en el nombre de la campaña y, si ahí no hay ninguna, en los nombres de sus grupos de anuncios:
  - "STPOL" → Stpol.
  - "SANTA FE", "SANTA-FE" o "SANTAFE" → SantaFe.
  - "CINTDEL" → Cintdel.
  - Si no hay ninguna o hay más de una, no tocarla e informar.
- Costo por formulario = gasto / formularios, redondeado a 2 decimales.
- **Presupuesto de la campaña:** si `budget_optimize_on` es `true`, está en la campaña (`budget`); si no, es la suma de los `budget` de sus grupos de anuncios encendidos (`operation_status: ENABLE`).

## 3. Presupuesto automático
Igual que el paso 4 de la skill `revisar-costos` (cierre del día anterior, estado anterior, decisiones, piso, prioridad del costo acumulado), con estos cambios:

- **Cierre del día anterior:** `report_integrated_get` con `start_date` = `end_date` = ayer y `filtering` con los `campaign_ids` activos hoy.
- **Costo acumulado:** `report_integrated_get` con `query_lifetime: true` y `filtering` con solo esa campaña; métricas `spend` y `conversion`.
- **Sin formularios desde la creación (se mira en cada revisión, junto a los topes, en todas las fases):** consultar una sola vez `report_integrated_get` con `query_lifetime: true`, `report_type: BASIC`, `data_level: AUCTION_CAMPAIGN`, `dimensions: ["campaign_id"]`, métricas `spend` y `conversion`, `page_size: 1000` y `filtering` con los `campaign_ids` activos (hasta 100 por consulta). Si una campaña suma S/10 o más con 0 formularios desde que se creó, pausarla y anotar `REEMPLAZO PENDIENTE` con el motivo `S/10 sin formularios desde la creación` y el gasto total, aunque hoy haya gastado menos de S/10. Si esta consulta falla, no pausar por este punto, informarlo y seguir con los demás.
- **Primera subida** (regla, sección TikTok): se mira en cada revisión, después del cierre, los topes y la pausa por sobre corte, y **antes** de "gastó menos de S/20 hoy" y "sin S/10 nuevos". Si el presupuesto de la campaña es S/20 o menos y cumple todas las condiciones de la regla (gasto, formularios y costo desde que se creó; gasto y costo de hoy), en cualquier fase: presupuesto a S/45, `CRECIMIENTO`, `subida_hecha` = `sí`, `base` = 45, `escalon` = 0. Los datos desde la creación salen de la consulta `query_lifetime` del punto anterior; si falla, no subir por este punto e informarlo. Mientras el presupuesto sea S/20 o menos, no se aplican las subidas de +S/25 ni +S/50 de la skill `revisar-costos`. Anotar `PRIMERA SUBIDA | id | nombre | 20 → 45 | gasto, formularios y costo de hoy | gasto, formularios y costo desde la creación | límite`.
- **Bajada desde S/45, en dos pasos** (regla, sección TikTok):
  - **Paso 1, el mismo día:** si `subida_hecha` es `sí`, el presupuesto es S/45, gastó S/20 o más hoy y su costo de hoy es malo: presupuesto = gastado hoy + S/10 (máximo S/45), `CRECIMIENTO`, `escalon` = 0 y `subida_hecha` = `bajada AAAA-MM-DD` con la fecha de hoy, sin pedir S/10 nuevos y sin escalera ni piso. Anotar `BAJADA PASO 1 | id | nombre | antes → nuevo | gasto, formularios y costo de hoy | límite`. Con la fecha de hoy en esa columna, ese día no se sube ni se baja más y no se cuenta como mala; solo se aplican los topes y la pausa por sobre corte. Copiar el valor en las revisiones siguientes.
  - **Paso 2, el día siguiente:** si `subida_hecha` es `bajada` con una fecha anterior a hoy, antes de evaluar hoy: presupuesto a S/20, `PRUEBA`, `base` = 20, `escalon` = 0 y `subida_hecha` = `no`. No hacer la primera subida en esa misma revisión. Anotar `BAJADA PASO 2 | id | nombre | antes → 20`. Si TikTok rechaza el monto, anotar `PRESUPUESTO NO APLICADO`, dejar la columna como estaba y reintentar en la revisión siguiente.
- **Estado anterior:** el más reciente, buscado como dice `reglas/documento-del-dia-tiktok.md` ("Leer"). El cierre del día anterior ya está hecho si el documento del día de hoy, o un documento suelto de hoy, tiene `CIERRE DEL DÍA ANTERIOR: <fecha de ayer>`. Misma tabla `ESTADO FORMULARIOS` y mismas columnas. Una campaña que no está en la tabla: con más de un día desde `create_time` es `CRECIMIENTO` con escalón 0; si no, `PRUEBA`.
  - **La tabla nunca se pierde:**
    - Leer siempre el estado anterior antes de escribir en el documento del día.
    - Escribir una fila por cada campaña activa, cada una en su línea y con todas sus columnas, aunque sean 48 y ninguna haya gastado. Nunca dejarla vacía, agrupar varias en una línea ni escribir "ver el documento anterior".
    - Una fila sale de la tabla solo cuando TikTok confirma que la campaña está en `DISABLE` o borrada. Que no haya venido en la consulta no basta.
    - Si la tabla más reciente está vacía, agrupada o incompleta, buscar las filas que faltan en los documentos de los días anteriores y en los sueltos, del más reciente al más antiguo (hasta 15), y anotar `TABLA RECUPERADA | título del documento usado`. Lo que no aparezca sigue la regla de "no está en la tabla".
  - **Si falta en la tabla y ya había subido:** en una campaña del sistema (`Marca-TikTok-AAAAMMDD-grupo-NN`, que siempre empieza en S/20), deducir el estado por su presupuesto actual. Con S/45: `CRECIMIENTO`, `subida_hecha` = `sí`, `base` = 45, `escalon` = 0. Con más de S/20 y menos de S/45, estaba en la bajada: si hoy gastó menos de S/20, aplicar ahora el paso 2; si gastó S/20 o más, `subida_hecha` = `bajada AAAA-MM-DD` con la fecha de hoy, para que el paso 2 se haga mañana. Anotar `ESTADO RECUPERADO | id | nombre | presupuesto | estado`. No vale para las campañas del equipo, que pueden empezar con otro presupuesto.
- **Techo de S/45 por campaña** (regla, sección TikTok): antes de aplicar cualquier aumento (+S/25, +S/50, piso o día nuevo), recortar el monto a S/45. Si el presupuesto actual ya es S/45 o más, no aumentarlo. Las bajadas, los topes y las pausas no cambian. Si una campaña buena no sube por el techo (gastó S/20 o más hoy y ya tiene S/45 o más), dejar su presupuesto igual, `escalon` = 0, y anotar `TECHO | id | nombre | presupuesto | gasto, formularios y costo de hoy`, sin contarlo como cambio: así la persona usuaria ve a cuáles podría darles más. Nunca pasar de S/45 aunque un documento anterior lo pida.
- **Mínimo de TikTok:** si un presupuesto calculado queda por debajo del mínimo diario que acepta TikTok, usar el mínimo e informarlo. Si TikTok rechaza un monto por mínimo, leer el mínimo del mensaje de error y usarlo.

## 4. Aplicar
- **Cambio de presupuesto** (montos en soles, con hasta 2 decimales; no en céntimos):
  - Presupuesto en los grupos de anuncios: `smart_plus_adgroup_budget_update` con `{advertiser_id, budget: [{adgroup_id, budget}]}` (hasta 20 grupos por llamada). Si la campaña tiene varios grupos activos, repartir en proporción a su presupuesto actual.
  - Presupuesto en la campaña: `smart_plus_campaign_update` con `campaign_id` y `budget`, sin otro campo.
  - Comprobar con `smart_plus_adgroup_get` o `smart_plus_campaign_get` que quedó el valor nuevo. Si no, anotar `PRESUPUESTO NO APLICADO | id | nombre | antes | pedido` y no contarlo como cambio hecho.
- **Pausa:** `smart_plus_campaign_status_update` con `{advertiser_id, campaign_ids: [id], operation_status: "DISABLE"}`. Si no es Smart+, `campaign_status_update` vía `tool_execute` con el mismo estado. Comprobar que quedó en `DISABLE`.
- Una acción por elemento. Si falla, no repetirla a ciegas: consultar el estado e informarlo.
- Nunca usar `ENABLE`, ni borrar (`DELETE`), ni cambiar otros campos (segmentación, puja, horario, textos).

## 5. Informar
Si la cuenta está sin entrega, el resumen empieza por eso. Resumen breve: fecha y hora de Lima; lo pausado (nombre, marca, gasto, formularios, costo y límite); los cambios de presupuesto (de cuánto a cuánto y por qué); los reemplazos pendientes; lo no evaluado y por qué.

No modificar el repositorio.

## 6. Dejar registro en Drive
En **cada** revisión, aunque no se haya cambiado nada o los datos hayan fallado, editar el documento del día siguiendo `reglas/documento-del-dia-tiktok.md` (`revision`). No crear un documento por revisión.

- **Sección nueva:** el programa pone el título `Revisión TikTok HH:MM · N pausadas · M cambios`, con la hora de Lima. Las pausas no se cuentan como cambios.
- **Contenido, solo lo importante:**
  - `pausadas`: una línea por campaña, con nombre, gasto, formularios, costo y motivo (y si fue por el cierre de ayer);
  - `cambios`: una línea por cambio de presupuesto aplicado, con nombre, antes → nuevo y motivo;
  - `notas`: las demás anotaciones del paso 3 y 4 (`TECHO`, `TOPE OMITIDO POR ACUMULADO`, `PRESUPUESTO NO APLICADO`, `TABLA RECUPERADA`, `ESTADO RECUPERADO`…), lo no evaluado y por qué. "Sin campañas de formulario activas" se escribe solo si no hay ninguna encendida, después de comparar con la tabla anterior.
- **Datos:** una fila por campaña encendida (`filas`), como dice el paso 3; `pendientes` con cada campaña pausada; y `cierre_de` con la fecha de ayer si esta revisión hizo el cierre.
- **Si la cuenta está sin entrega** (paso 1): `aviso` = `CUENTA SIN ENTREGA`; primera nota con las campañas encendidas, el gasto de la hora actual y la anterior, y el estado y saldo de la cuenta; segunda nota: "Revisar en TikTok Ads Manager el método de pago, el saldo y los avisos de la cuenta.". No afirmar la causa ni decir que hay que recargar: solo se sabe que no está gastando.
- **Si falla la conexión con TikTok** (el conector no está, pide volver a conectarse, o da error de autorización o permisos): `aviso` = `RECONECTAR TIKTOK`; una nota con el error y otra con "Volver a conectar en Claude: Conectores → TikTok for Business → Conectar."; y las filas del estado anterior sin cambios, si se pudo leer.
- **Respaldo:** si no se puede editar el documento del día, crear el documento suelto que indica la regla, con título `Revisión TikTok AAAA-MM-DD HH:MM - N pausadas - M cambios` (con `CUENTA SIN ENTREGA` después de la hora si aplica) o `RECONECTAR TIKTOK - Revisión AAAA-MM-DD HH:MM`, y el mismo contenido que en `revisar-costos`: pausas, cambios, `REEMPLAZO PENDIENTE | id | nombre | marca | grupo`, `CIERRE DEL DÍA ANTERIOR: <fecha de ayer>` y la tabla `ESTADO FORMULARIOS` completa.
- No incluir datos de personas. Reactivar requiere aprobación. Si no se puede dejar ningún registro, decirlo en el resumen; lo hecho en TikTok no se deshace.
