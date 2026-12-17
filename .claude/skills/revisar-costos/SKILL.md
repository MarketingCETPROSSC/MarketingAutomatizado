---
name: revisar-costos
description: Revisa en Meta Ads el costo por resultado del día (y el cierre de ayer) de todas las campañas de formulario activas y sube, baja o pausa su presupuesto según el presupuesto automático (la pausa de WhatsApp está suspendida). Ambas reglas están en `reglas/aprobacion-y-gasto.md`. Deja un documento en Drive en cada revisión. La ejecutan dos tareas programadas (:00 y :30); usar también cuando se pida revisar costos.
---

# Revisar costos

Las reglas están solo en `reglas/aprobacion-y-gasto.md`:
- WhatsApp: sección "Pausa automática por costo".
- Formularios: sección "Presupuesto automático (formularios)".

Leerlas ahí en cada ejecución; no copiarlas en otro lugar.

**Qué revisa:** desde el 2026-12-14, las dos tareas (:00 y :30) revisan todas las campañas de formulario activas: las del sistema (`Marca-Formulario-AAAAMMDD-grupo-NN`) y las del equipo. Las de WhatsApp no se revisan, no se cambian y no van en la tabla de estado. El paso 3 (WhatsApp) está suspendido, igual que la pausa automática por costo de las reglas.

## 1. Traer los datos del día
- Fecha y hora de hoy en hora de Lima.
- Conector `Meta Ads`, herramienta `ads_get_ad_entities`, solo la cuenta `593147022047303` (`CLAUDE.md`). Usar `date_preset: today`, y `scheduled_task_run: true` cuando corre una tarea programada.
- Tres consultas, una por nivel (`level`: `campaign`, `adset`, `ad`), filtrando `effective_status` `IN` `["ACTIVE"]`.
  - Campos: `id`, `name`, `effective_status`, `amount_spent`, `results`, `cost_per_result`, `daily_budget`, `created_time`.
  - En campañas, además `objective`. En conjuntos, además `campaign_id` y `optimization_goal`. En anuncios, además `adset_id`.
  - Si un campo no existe, consultar `ads_get_field_context` y usar el equivalente.
- Si la respuesta trae `pagination.next_cursor`, pedir la página siguiente con los mismos parámetros hasta terminar.
- Identificar cada elemento por su `id`, nunca por su nombre: hay campañas del equipo con nombres repetidos.
- `results` con valor "Not available" cuenta como 0 resultados.
- Si una consulta falla o la cuenta no se puede consultar: no cambiar nada e informarlo.

## 2. Clasificar
- Usar solo lo que esté `ACTIVE` en su propio nivel: campaña, conjunto o anuncio.
- **Marca:** sale del nombre de la campaña, sin distinguir mayúsculas:
  - "STPOL" → Stpol.
  - "SANTA FE", "SANTA-FE" o "SANTAFE" → SantaFe.
  - "CINTDEL" → Cintdel.
  - Si no hay ninguna o hay más de una, no tocarla e informar.
- **Tipo:** sale del indicador de `results`.
  - WhatsApp: `actions:onsite_conversion.messaging_conversation_started_7d` (conversaciones iniciadas).
  - Formulario: `actions:leadgen.other`, o el objetivo es `OUTCOME_LEADS`.
  - Cualquier otro indicador (compras por mensaje, interacciones, `mixed`) no se evalúa y se informa.

Costo por resultado = gasto / resultados, redondeado a 2 decimales.

## 3. WhatsApp: pausar (SUSPENDIDO)
No se ejecuta mientras la pausa automática por costo esté suspendida. Cuando se retome: Para cada campaña activa de WhatsApp:
1. **Campaña:** usar su gasto y sus resultados del día. Si cumple la regla de pausa (gasto mínimo, y costo mayor al límite o 0 resultados), pausarla y no revisar sus conjuntos ni anuncios.
2. **Conjunto:** si la campaña no cumple, revisar cada conjunto activo de esa campaña con sus propios datos. Si cumple, pausarlo y no revisar sus anuncios.
3. **Anuncio:** si su conjunto no cumple, revisar cada anuncio activo. Si cumple, pausarlo.

## 4. Formularios: presupuesto automático
Se evalúa cada campaña de formulario activa (tipo formulario del paso 2, del sistema o del equipo), a nivel de campaña. Si su marca no se reconoce, no se toca y se informa. Si no hay ninguna, el documento de Drive dice "Sin campañas de formulario activas".

**Cierre del día anterior (punto 4e de la regla), antes de evaluar hoy:**
- Se hace si el documento de revisión más reciente no tiene la línea `CIERRE DEL DÍA ANTERIOR: <fecha de ayer>`. Así lo hace la primera revisión del día que funcione, aunque las anteriores hayan fallado.
- Consultar `ads_get_ad_entities` en nivel `campaign`, con `date_preset: yesterday`, los mismos campos del paso 1, solo los `id` de las campañas de formulario activas hoy (`object_ids`).
- Pausar la campaña y anotar `REEMPLAZO PENDIENTE` (con el motivo `cierre de ayer`) si ayer:
  - costo por formulario > S/5 (con al menos 1 formulario); o
  - S/10 o más gastados con 0 formularios; o
  - S/20 o más gastados con costo > corte de su marca.
- Las dos primeras condiciones están sujetas a la **prioridad del costo acumulado** (ver abajo): si la campaña la cumple, no se pausa por ellas.
- Las que se pausan aquí ya no se evalúan con los datos de hoy. El cierre no cambia presupuestos.
- Escribir en el documento `CIERRE DEL DÍA ANTERIOR: <fecha de ayer>` y, debajo, una línea por campaña pausada por el cierre (id, nombre, marca, gasto, formularios y costo de ayer), o "ninguna".

**Leer el estado anterior:**
- Buscar en la subcarpeta `Revisión de costos` (ID en `CLAUDE.md`) el documento de revisión más reciente con `search_files` (título que empieza con `Revisión ` o `RECONECTAR META - Revisión`; no los de `Reemplazo`) y leerlo con `read_file_content`.
- Usar su tabla `ESTADO FORMULARIOS`, con estas columnas por campaña:
  - `id`
  - `fase` (`PRUEBA`, `PRUEBA-EXTRA`, `CRECIMIENTO`)
  - `subida_hecha` (sí/no)
  - `base`
  - `escalon` (0, 1 o 2)
  - `fecha`
  - `gasto_hoy`
  - `presupuesto`
- Una campaña que no está en la tabla, o si no hay documento: con más de un día desde `created_time` es `CRECIMIENTO` con escalón 0; si no, es `PRUEBA`.
- Si la `fecha` del estado no es hoy, el `gasto_hoy` anterior cuenta como 0 (día nuevo).

**Decidir** con las reglas de la sección "Presupuesto automático (formularios)":
- Bueno, malo o sobre corte, según los umbrales de la marca.
- Gasto mínimo del día: S/20 (todas las fases).
- Gasto nuevo de al menos S/10 desde la revisión anterior.
- Prueba, prueba extra, crecimiento, escalera y día nuevo.

En resumen:
- **Día nuevo y escalón 1 o 2:** en la primera revisión del día, el presupuesto pasa al 50 % o al 40 % de la base, sin bajar de S/20.
- **Tope de S/5 (se mira primero, en todas las fases):** costo por formulario de hoy > S/5, con al menos 1 formulario → pausar la campaña y anotar `REEMPLAZO PENDIENTE`, aunque no haya gastado S/20 ni S/10 nuevos. 
- **Sin formularios (también se mira primero, en todas las fases):** S/10 o más gastados hoy con 0 formularios → pausar la campaña y anotar `REEMPLAZO PENDIENTE`, aunque no haya gastado S/20 ni S/10 nuevos desde la revisión anterior.
- **Prioridad del costo acumulado (antes de aplicar cualquiera de los dos topes anteriores, también en el cierre de ayer):** consultar `ads_get_ad_entities` en nivel `campaign`, con `date_preset: maximum`, `object_ids` = solo esa campaña y los campos `amount_spent` y `results`. Costo acumulado = gasto total / formularios totales. Si tiene al menos 1 formulario y ese costo es ≤ límite de su marca, **no pausar por el tope**: anotar en el documento `TOPE OMITIDO POR ACUMULADO | id | nombre | costo de hoy | costo acumulado | límite` y seguir con las reglas de abajo (se juzga al gastar S/20). Si no lo cumple, o la consulta falla, pausar como dice el tope.
- **Gastó menos de S/20 hoy:** no se cambia nada.
- **Sobre corte (costo > corte o 0 formularios, con S/20 gastados):** pausar la campaña y anotar `REEMPLAZO PENDIENTE`.
- **Sin S/10 nuevos desde la revisión anterior:** no se cambia nada y no cuenta.
- **`PRUEBA`:**
  - bueno → +S/25 y pasa a `CRECIMIENTO`;
  - malo → pasa a `PRUEBA-EXTRA`; el presupuesto solo cambia si el piso lo exige.
- **`PRUEBA-EXTRA`:**
  - bueno → +S/25 y pasa a `CRECIMIENTO`;
  - malo → pausar y anotar `REEMPLAZO PENDIENTE`.
- **`CRECIMIENTO`:**
  - bueno → +S/50 y escalón 0;
  - malo con escalón 0 → base = presupuesto actual; nuevo = gastado hoy + 50 % de (base − gastado hoy); escalón 1;
  - malo con escalón 1 → nuevo = gastado hoy + 40 % de (base − gastado hoy); escalón 2;
  - malo con escalón 2 → pausar y anotar `REEMPLAZO PENDIENTE`.
- **Piso mientras está mala** (punto 4d de la regla): cada vez que una campaña queda mala (`PRUEBA` → `PRUEBA-EXTRA`, escalón 1 o 2) y en el día nuevo, su presupuesto es el mayor de: el calculado, S/20 y gastado hoy + S/10.
- Si queda bajo el mínimo diario de Meta, usar el mínimo e informarlo.

**Aplicar:**
- **Cambio de presupuesto:**
  - Usar `ads_update_entity` con `fields` exactamente `{"daily_budget": <céntimos>}` (S/1 = 100), sin otro campo.
  - Si el presupuesto está en la campaña, cambiarlo ahí.
  - Si está en los conjuntos, cambiar cada conjunto activo en proporción a su presupuesto.
  - Si la respuesta trae `is_draft: true` (el conector está en modo borrador), el cambio aún no está en Meta: publicarlo con `ads_activate_entity` (decisión del 2026-12-11), con `entity_id` y `object_ids` = solo el id de la campaña (o conjunto) que se acaba de cambiar y `publish_as_active: false`. Nada más: ni otras campañas, ni otros borradores, ni `publish_as_active: true`.
  - Comprobar con `ads_get_ad_entities` (`object_ids`, `object_state: live`) que el presupuesto quedó con el valor nuevo; si sigue en publicación, volver a leer hasta 3 veces. Si no quedó, anotarlo en el documento como `PRESUPUESTO NO APLICADO | id | nombre | antes | pedido` y no contarlo como cambio hecho.
- **Pausa:** `fields` exactamente `{"status":"PAUSED"}` en la campaña. Se aplica directo (`is_draft: false`): no publicar nada después. Comprobar que quedó en pausa.
- Una acción por elemento. Si falla, no repetirla a ciegas: consultar el estado e informarlo.
- `ads_activate_entity` solo para publicar el cambio de presupuesto que esta revisión acaba de hacer, como arriba. Nunca para activar o reactivar campañas, conjuntos o anuncios, ni para publicar otros borradores. No cambiar otros campos, ni archivar, ni borrar.

## 5. Informar
Terminar con un resumen breve:
- Fecha y hora de Lima de la revisión.
- Lo pausado: nivel, nombre, marca, tipo, gasto, resultados, costo y límite.
- Los cambios de presupuesto: campaña, de cuánto a cuánto y por qué.
- Los reemplazos pendientes.
- Lo que quedó en `REVISAR`: WhatsApp que supera el límite pero no llega al gasto mínimo.
- Lo no evaluado y por qué.

No modificar el repositorio.

## 6. Dejar registro en Drive
En **cada** revisión, aunque no se haya cambiado nada o los datos hayan fallado:
- Crear un documento nuevo con `create_file` en la subcarpeta `Revisión de costos` (ID en `CLAUDE.md`), con `contentMimeType: text/plain`.
- **Título:** `Revisión AAAA-MM-DD HH:MM - N pausadas - M cambios`, con la hora de Lima.
- **Si falla la conexión con Meta:** cuando el conector `Meta Ads` no está disponible, pide volver a conectarse, da un error de permisos o de autorización, o `ads_get_ad_accounts` muestra la cuenta como no consultable:
  - el título es `RECONECTAR META - Revisión AAAA-MM-DD HH:MM`;
  - el contenido explica el error e indica: "Volver a conectar en Claude: Plugins → Meta Ads → Conectar."
  - Se copia la tabla de estado anterior sin cambios, si se pudo leer.
- **Contenido:**
  - Primera línea: fecha y hora de Lima, y cantidad de campañas activas recibidas de Meta.
  - Una línea por elemento pausado: nivel, nombre, marca, tipo, gasto, resultados, costo por resultado y límite.
  - Una línea por cambio de presupuesto: id, nombre, presupuesto anterior y nuevo, costo y motivo.
  - Una línea por reemplazo: `REEMPLAZO PENDIENTE | id | nombre | marca | grupo si se reconoce`.
  - La línea `CIERRE DEL DÍA ANTERIOR: <fecha de ayer>`, con lo que se hizo o "ninguna". La llevan todas las revisiones del día y se copia de la anterior, para que el cierre no se repita.
  - Si no hubo cambios: "Sin cambios."
  - La tabla `ESTADO FORMULARIOS` actualizada, con todas las campañas de formulario activas, una por línea, separadas por `|`, con las columnas del paso 4.
  - Al final: "Reactivar requiere aprobación."
- No incluir datos de personas.
- No editar, mover, compartir ni borrar archivos de Drive. Si el documento no se puede crear, decirlo en el resumen; lo hecho en Meta no se deshace.
