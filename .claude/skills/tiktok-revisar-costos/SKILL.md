---
name: tiktok-revisar-costos
description: Revisa en TikTok Ads el costo por formulario del día (y el cierre de ayer) de todas las campañas de formulario activas de la cuenta de TikTok y sube, baja o pausa su presupuesto según el presupuesto automático de `reglas/aprobacion-y-gasto.md` (sección TikTok). Deja un documento en Drive en cada revisión. La ejecutan tareas programadas propias de TikTok, cada 45 minutos; usar también cuando se pida revisar costos de TikTok. Para Meta se usa `revisar-costos`.
---

# Revisar costos en TikTok

Es la versión TikTok de la skill `revisar-costos`. Las reglas están solo en `reglas/aprobacion-y-gasto.md`, secciones "Presupuesto automático (formularios)" y "TikTok". Leerlas en cada ejecución; no copiarlas en otro lugar.

Solo la cuenta de TikTok de `CLAUDE.md`, con el conector `TikTok for Business`. No toca Meta.

**Qué revisa:** todas las campañas activas de formulario (objetivo `LEAD_GENERATION`) de la cuenta, del sistema (`Marca-TikTok-AAAAMMDD-grupo-NN`) y del equipo. Nunca lee los formularios recibidos (`lead_get` ni similares): solo cuenta cuántos hay.

## 1. Traer los datos del día
- Fecha y hora de hoy en hora de Lima (la cuenta de TikTok también usa `America/Lima`).
- **Campañas activas:**
  - `smart_plus_campaign_get` con `filtering.effective_statuses: ["ACTIVE", "PARTIAL_DELIVERY"]`, `include_effective_status: true`, `page_size: 1000`; campos `campaign_id`, `campaign_name`, `objective_type`, `budget_optimize_on`, `budget`, `operation_status`, `create_time`. `PARTIAL_DELIVERY` es una campaña que gasta con solo una parte de sus anuncios aprobada: se juzga igual que las demás.
  - Las campañas que no son Smart+ (si el equipo crea alguna): `campaign_get` vía `tool_execute`, y quedarse con las de `operation_status: ENABLE` que estén entregando.
  - Recorrer todas las páginas (`page_info.total_page`).
- **Grupos de anuncios:** `smart_plus_adgroup_get` con `filtering.campaign_ids` = las campañas activas; campos `campaign_id`, `adgroup_id`, `adgroup_name`, `budget`, `budget_mode`, `operation_status`, `effective_status`, `optimization_goal`.
- **Gasto y formularios de hoy:** `report_integrated_get` con `report_type: BASIC`, `data_level: AUCTION_CAMPAIGN`, `dimensions: ["campaign_id"]`, `metrics: ["campaign_name","objective_type","spend","conversion","cost_per_conversion"]`, `start_date` = `end_date` = hoy, `page_size: 1000`, y `filtering` con `campaign_ids` (hasta 100 por consulta).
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
- **Presupuesto de la campaña:** si `budget_optimize_on` es `true`, está en la campaña (`budget`); si no, es la suma de los `budget` de sus grupos de anuncios activos.

## 3. Presupuesto automático
Igual que el paso 4 de la skill `revisar-costos` (cierre del día anterior, estado anterior, decisiones, piso, prioridad del costo acumulado), con estos cambios:

- **Cierre del día anterior:** `report_integrated_get` con `start_date` = `end_date` = ayer y `filtering` con los `campaign_ids` activos hoy.
- **Costo acumulado:** `report_integrated_get` con `query_lifetime: true` y `filtering` con solo esa campaña; métricas `spend` y `conversion`.
- **Sin formularios desde la creación (se mira en cada revisión, junto a los topes, en todas las fases):** consultar una sola vez `report_integrated_get` con `query_lifetime: true`, `report_type: BASIC`, `data_level: AUCTION_CAMPAIGN`, `dimensions: ["campaign_id"]`, métricas `spend` y `conversion`, `page_size: 1000` y `filtering` con los `campaign_ids` activos (hasta 100 por consulta). Si una campaña suma S/10 o más con 0 formularios desde que se creó, pausarla y anotar `REEMPLAZO PENDIENTE` con el motivo `S/10 sin formularios desde la creación` y el gasto total, aunque hoy haya gastado menos de S/10. Si esta consulta falla, no pausar por este punto, informarlo y seguir con los demás.
- **Primera subida** (regla, sección TikTok): se mira en cada revisión, después del cierre, los topes y la pausa por sobre corte, y **antes** de "gastó menos de S/20 hoy" y "sin S/10 nuevos". Si el presupuesto de la campaña es S/20 o menos y cumple todas las condiciones de la regla (gasto, formularios y costo desde que se creó; gasto y costo de hoy), en cualquier fase: presupuesto a S/45, `CRECIMIENTO`, `subida_hecha` = `sí`, `base` = 45, `escalon` = 0. Los datos desde la creación salen de la consulta `query_lifetime` del punto anterior; si falla, no subir por este punto e informarlo. Mientras el presupuesto sea S/20 o menos, no se aplican las subidas de +S/25 ni +S/50 de la skill `revisar-costos`. Anotar `PRIMERA SUBIDA | id | nombre | 20 → 45 | gasto, formularios y costo de hoy | gasto, formularios y costo desde la creación | límite`.
- **Bajada desde S/45, en dos pasos** (regla, sección TikTok):
  - **Paso 1, el mismo día:** si `subida_hecha` es `sí`, el presupuesto es S/45, gastó S/20 o más hoy y su costo de hoy es malo: presupuesto = gastado hoy + S/10 (máximo S/45), `CRECIMIENTO`, `escalon` = 0 y `subida_hecha` = `bajada AAAA-MM-DD` con la fecha de hoy, sin pedir S/10 nuevos y sin escalera ni piso. Anotar `BAJADA PASO 1 | id | nombre | antes → nuevo | gasto, formularios y costo de hoy | límite`. Con la fecha de hoy en esa columna, ese día no se sube ni se baja más y no se cuenta como mala; solo se aplican los topes y la pausa por sobre corte. Copiar el valor en las revisiones siguientes.
  - **Paso 2, el día siguiente:** si `subida_hecha` es `bajada` con una fecha anterior a hoy, antes de evaluar hoy: presupuesto a S/20, `PRUEBA`, `base` = 20, `escalon` = 0 y `subida_hecha` = `no`. No hacer la primera subida en esa misma revisión. Anotar `BAJADA PASO 2 | id | nombre | antes → 20`. Si TikTok rechaza el monto, anotar `PRESUPUESTO NO APLICADO`, dejar la columna como estaba y reintentar en la revisión siguiente.
- **Estado anterior:** el documento de revisión más reciente en la subcarpeta `TikTok / Revisión de costos` (ID en `CLAUDE.md`), título que empieza con `Revisión TikTok ` o `RECONECTAR TIKTOK - Revisión`; no los de `Reemplazo`. Misma tabla `ESTADO FORMULARIOS` y mismas columnas. Una campaña que no está en la tabla: con más de un día desde `create_time` es `CRECIMIENTO` con escalón 0; si no, `PRUEBA`.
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
Resumen breve: fecha y hora de Lima; lo pausado (nombre, marca, gasto, formularios, costo y límite); los cambios de presupuesto (de cuánto a cuánto y por qué); los reemplazos pendientes; lo no evaluado y por qué.

No modificar el repositorio.

## 6. Dejar registro en Drive
En **cada** revisión, aunque no se haya cambiado nada o los datos hayan fallado:
- Crear un documento nuevo con `create_file` en la subcarpeta `TikTok / Revisión de costos` (ID en `CLAUDE.md`), con `contentMimeType: text/plain`.
- **Título:** `Revisión TikTok AAAA-MM-DD HH:MM - N pausadas - M cambios`, con la hora de Lima.
- **Si falla la conexión con TikTok** (el conector no está, pide volver a conectarse, o da error de autorización o permisos):
  - título `RECONECTAR TIKTOK - Revisión AAAA-MM-DD HH:MM`;
  - el contenido explica el error e indica: "Volver a conectar en Claude: Conectores → TikTok for Business → Conectar.";
  - se copia la tabla de estado anterior sin cambios, si se pudo leer.
- **Contenido:** igual que en `revisar-costos` (primera línea con fecha, hora y campañas activas recibidas; pausas; cambios; `REEMPLAZO PENDIENTE | id | nombre | marca | grupo si se reconoce`; `CIERRE DEL DÍA ANTERIOR: <fecha de ayer>`; "Sin cambios." si no hubo; tabla `ESTADO FORMULARIOS`; y al final "Reactivar requiere aprobación.").
- No incluir datos de personas.
- No editar, mover, compartir ni borrar archivos de Drive. Si el documento no se puede crear, decirlo en el resumen; lo hecho en TikTok no se deshace.
