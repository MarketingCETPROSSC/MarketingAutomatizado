---
name: revisar-costos
description: Revisa en Meta Ads el costo por resultado del día de todas las campañas activas, pausa la campaña, conjunto o anuncio que supere los límites por marca de `reglas/aprobacion-y-gasto.md` y deja un documento en Drive en cada revisión. La ejecuta la tarea programada cada 2 horas; usar también cuando se pida revisar costos y pausar lo caro.
---

# Revisar costos y pausar

Los límites, el gasto mínimo y el alcance están solo en `reglas/aprobacion-y-gasto.md`, sección "Pausa automática por costo". Leerlos ahí en cada ejecución; no copiarlos en otro lugar.

## 1. Traer los datos del día
- Fecha de hoy en hora de Lima.
- Conector `Meta Ads`, herramienta `ads_get_ad_entities`, solo la cuenta `593147022047303` (`CLAUDE.md`), con `date_preset: today` y `scheduled_task_run: true` cuando corre la tarea programada.
- Tres consultas, una por nivel (`level`: `campaign`, `adset`, `ad`), filtrando `effective_status` `IN` `["ACTIVE"]`. Campos: `id`, `name`, `effective_status`, `amount_spent`, `results`, `cost_per_result`; además `objective` en campañas, `campaign_id` y `optimization_goal` en conjuntos, y `adset_id` en anuncios.
- Si la respuesta trae `pagination.next_cursor`, pedir la página siguiente con los mismos parámetros hasta terminar.
- Identificar cada elemento por su `id`, nunca por su nombre: hay campañas del equipo con nombres repetidos.
- `results` con valor "Not available" cuenta como 0 resultados.
- Si una consulta falla o la cuenta no se puede consultar: no pausar nada e informarlo.

## 2. Clasificar
- Usar solo lo que esté `ACTIVE` en su propio nivel: campaña, conjunto o anuncio.
- **Marca:** sale del nombre de la campaña, sin distinguir mayúsculas:
  - "STPOL" → Stpol.
  - "SANTA FE", "SANTA-FE" o "SANTAFE" → SantaFe.
  - "CINTDEL" → Cintdel.
  - Si no hay ninguna o hay más de una, no pausar e informar.
- **Tipo:** sale del indicador de `results`. Es WhatsApp si es `actions:onsite_conversion.messaging_conversation_started_7d` (conversaciones iniciadas). Es formulario si es `actions:leadgen.other` o el objetivo es `OUTCOME_LEADS`. Cualquier otro indicador (compras por mensaje, interacciones, `mixed`) no se evalúa y se informa.

## 3. Decidir
Para cada campaña activa:
1. **Campaña:** usar su gasto y sus resultados del día. Si cumple la regla de pausa (gasto mínimo y costo mayor al límite, o 0 resultados), pausarla y no revisar sus conjuntos ni anuncios.
2. **Conjunto:** si la campaña no cumple, revisar cada conjunto activo de esa campaña con sus propios datos. Si cumple, pausarlo y no revisar sus anuncios.
3. **Anuncio:** si su conjunto no cumple, revisar cada anuncio activo. Si cumple, pausarlo.

Costo por resultado = gasto / resultados, redondeado a 2 decimales.

## 4. Pausar
- Usar `ads_update_entity` con la cuenta `593147022047303`, el `entity_id`, `entity_type` (`campaign`, `ad_set` o `ad`) y `fields` exactamente `{"status":"PAUSED"}`, sin otro campo. Así la pausa es inmediata (`is_draft: false`).
- Una acción por elemento. Comprobar con `ads_get_ad_entities` (`object_ids`) que quedó en pausa. Si falla, no repetirla a ciegas: comprobar su estado e informarlo.
- Nunca usar `ads_activate_entity` (puede deshacer la pausa), ni cambiar otros campos, presupuestos, archivar o borrar.

## 5. Informar
Terminar con un resumen breve:
- Fecha y hora de Lima de la revisión.
- Lo pausado, con nivel, nombre, marca, tipo, gasto, resultados, costo y límite.
- Lo que quedó en `REVISAR` (supera el límite pero no llega al gasto mínimo).
- Lo no evaluado y por qué.

Si no se pausó nada, decirlo en una línea. No modificar el repositorio.

## 6. Dejar registro en Drive
En **cada** revisión, aunque no se haya pausado nada o los datos hayan fallado, para que conste que se hizo:
- Crear un documento nuevo con `create_file` de Google Drive en la subcarpeta `Revisión de costos` de `Registro de tareas` (el ID está en `CLAUDE.md`), con `contentMimeType: text/plain`.
- Título: `Revisión AAAA-MM-DD HH:MM - N pausadas`, con la hora de Lima y la cantidad de elementos pausados en esta revisión (0 si ninguno).
- Si el conector `Meta Ads` no está disponible, pide volver a conectarse, da un error de permisos o de autorización, o `ads_get_ad_accounts` muestra la cuenta como no consultable: el título es `RECONECTAR META - Revisión AAAA-MM-DD HH:MM` y el contenido explica el error e indica: "Volver a conectar en Claude: Plugins → Meta Ads → Conectar."
- Contenido simple:
  - Primera línea: fecha y hora de Lima y cantidad de campañas activas recibidas de Meta.
  - Una línea por elemento pausado: nivel, nombre, marca, tipo, gasto, resultados, costo por resultado y límite. Si no hubo pausas: "No se pausó nada."
  - Si los datos fallaron: el error, y "No se pausó nada."
  - Al final: "Reactivar requiere aprobación."
- No incluir lo que quedó en `REVISAR` ni datos de personas.
- No editar, mover, compartir ni borrar archivos de Drive. Si el documento no se puede crear, decirlo en el resumen; la pausa ya hecha no se deshace.
