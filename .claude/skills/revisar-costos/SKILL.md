---
name: revisar-costos
description: Revisa en Meta Ads el costo por resultado del día de todas las campañas activas, pausa la campaña, conjunto o anuncio que supere los límites por marca de `reglas/aprobacion-y-gasto.md` y, si pausó algo, deja un documento en Drive. La ejecuta la tarea programada cada 2 horas; usar también cuando se pida revisar costos y pausar lo caro.
---

# Revisar costos y pausar

Los límites, el gasto mínimo y el alcance están solo en `reglas/aprobacion-y-gasto.md`, sección "Pausa automática por costo". Leerlos ahí en cada ejecución; no copiarlos en otro lugar.

## 1. Traer los datos del día
- Fecha de hoy en hora de Lima.
- Windsor.ai, conector `facebook`, cuenta `593147022047303`, solo la fecha de hoy.
- Campos: `campaign_id`, `campaign`, `campaign_effective_status`, `adset_id`, `adset_name`, `adset_effective_status`, `ad_id`, `ad_name`, `effective_status`, `campaign_objective`, `adsset_optimization_goal`, `spend`, `actions_onsite_conversion_messaging_conversation_started_7d` y `actions_onsite_conversion_lead_grouped`.
- Si la consulta falla, queda pendiente o no trae filas de hoy: no pausar nada e informarlo.

## 2. Clasificar
- Usar solo lo que esté `ACTIVE` en su propio nivel: campaña, conjunto o anuncio.
- **Marca:** sale del nombre de la campaña, sin distinguir mayúsculas:
  - "STPOL" → Stpol.
  - "SANTA FE", "SANTA-FE" o "SANTAFE" → SantaFe.
  - "CINTDEL" → Cintdel.
  - Si no hay ninguna o hay más de una, no pausar e informar.
- **Tipo:** es formulario si `adsset_optimization_goal` es `LEAD_GENERATION` o el objetivo es `OUTCOME_LEADS`; su resultado es `actions_onsite_conversion_lead_grouped`. Es WhatsApp si el objetivo es `OUTCOME_ENGAGEMENT`; su resultado es `actions_onsite_conversion_messaging_conversation_started_7d`, también cuando optimiza para compras por mensaje. Cualquier otro tipo no se evalúa.

## 3. Decidir
Para cada campaña activa:
1. **Campaña:** sumar su gasto y sus resultados. Si cumple la regla de pausa (gasto mínimo y costo mayor al límite, o 0 resultados), pausarla y no revisar sus conjuntos ni anuncios.
2. **Conjunto:** si la campaña no cumple, revisar cada conjunto activo con sus propias sumas. Si cumple, pausarlo y no revisar sus anuncios.
3. **Anuncio:** si su conjunto no cumple, revisar cada anuncio activo. Si cumple, pausarlo.

Costo por resultado = gasto / resultados, redondeado a 2 decimales.

## 4. Pausar
- Usar `execute_action` de Windsor con `pause_campaign` (`campaign_id`), `pause_adset` (`adset_id`) o `pause_ad` (`ad_id`).
- Una acción por elemento. Si una falla, no repetirla a ciegas: comprobar su estado e informarlo.
- Nunca usar `enable_*`, `archive_*`, `delete_*` ni acciones de presupuesto.

## 5. Informar
Terminar con un resumen breve:
- Fecha y hora de Lima de la revisión.
- Lo pausado, con nivel, nombre, marca, tipo, gasto, resultados, costo y límite.
- Lo que quedó en `REVISAR` (supera el límite pero no llega al gasto mínimo).
- Lo no evaluado y por qué.

Si no se pausó nada, decirlo en una línea. No modificar el repositorio.

## 6. Dejar registro en Drive
Solo si se pausó al menos un elemento:
- Crear un documento nuevo con `create_file` de Google Drive en la carpeta `Registro de tareas` (el ID está en `CLAUDE.md`, "Dónde está cada cosa"), con `contentMimeType: text/plain`.
- Título: `Pausas AAAA-MM-DD HH:MM`, con la hora de Lima de la revisión.
- Contenido simple, una línea por elemento pausado: nivel, nombre, marca, tipo, gasto, resultados, costo por resultado y límite. Al final, una línea: "Reactivar requiere aprobación."
- No incluir lo que quedó en `REVISAR` ni datos de personas.
- No editar, mover, compartir ni borrar archivos de Drive. Si el documento no se puede crear, decirlo en el resumen; la pausa ya hecha no se deshace.

Si no se pausó nada, no crear ningún documento.
