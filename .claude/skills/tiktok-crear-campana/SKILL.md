---
name: tiktok-crear-campana
description: Crea y activa campañas de formulario en TikTok Ads (Smart+), una por marca, grupo y formulario, para Stpol, SantaFe o Cintdel con los flyers de Drive y la configuración de formulario marcada ACTIVA en la tabla TikTok del índice. Usar cuando se pida crear o preparar campañas de TikTok. Para Meta se usa `crear-campana`.
---

# Crear y activar campañas de TikTok

Todo se hace con el conector `TikTok for Business` y solo en la cuenta de TikTok de `CLAUDE.md`. Solo campañas de formulario. Los valores salen de `config/estandar-tiktok-formulario.md`, salvo los de "Excepciones al estándar TikTok" de la configuración.

Lo creado queda en `DISABLE` (no gasta) hasta el último paso.

1. **Antes de nada:** si el estándar de TikTok tiene algo `POR DECIDIR` o `POR COMPLETAR`, no crear e informar qué falta.
2. **Configuración:** leer `reglas/aprobacion-y-gasto.md`, `reglas/revision-antes-de-publicar.md` y la tabla **TikTok** de `config/indice.md`. Para cada marca y grupo pedido, tomar la única configuración `ACTIVA`, su oferta y su sección **TikTok**. Si no hay `ACTIVA`, hay varias, o la sección **TikTok** falta o tiene `POR COMPLETAR`, no crear ese grupo e informarlo.
3. **Formulario:** en `marcas/<marca>.md`, sección "Formularios de TikTok", el único formulario `ACTIVO` del grupo (`page_id`). Si no hay uno o hay más de uno, no crear ese grupo e informarlo. Los formularios no llegan solos al asesor: avisar quién los atenderá.
4. **Piezas:** como la skill `crear-campana`, pasos 3 y 4: subcarpeta del grupo en Drive, imágenes directas por fecha de subida (`createdTime`), sin abrir ni revisar su contenido (`reglas/revision-antes-de-publicar.md`, "Piezas"), sin duplicados, las 2 más recientes que no use otra campaña de TikTok activa del grupo ni otra del mismo pedido. Videos solo si la persona usuaria lo pide.
5. **Textos:** los de "Textos TikTok" de la configuración (hasta 5). Comprobar que cada uno tenga de 1 a 100 caracteres, sin emojis, sin número ni enlace. Mostrar los puntos de "Revisar antes de usar (TikTok)" y no seguir sin una decisión sobre cada uno.
6. **Resumen y aprobación:** campañas por marca y grupo, formulario, piezas, textos, segmentación y presupuesto diario por campaña y total. Esperar aprobación, salvo que el pedido ya apruebe ese lote.
7. **Subir las imágenes:** por cada pieza, `file_image_ad_upload` vía `tool_execute` con `upload_type: UPLOAD_BY_URL`, `image_url: https://lh3.googleusercontent.com/d/<ID de Drive>` y `file_name: <campaña> - ADnn - <ID de Drive>` (debe ser único en la cuenta). El archivo debe estar compartido como "cualquier persona con el enlace". Guardar cada `image_id`. Si una falla o TikTok la rechaza, usar la siguiente más reciente y decirlo.
8. **Música del carrusel:** `file_music_get` vía `tool_execute` con `music_scene: CAROUSEL_ADS`, `search_type: SEARCH_BY_RECOMMEND` y `filtering.image_urls` con las `image_url` que devolvió la subida; usar la primera con `sources: ["SYSTEM"]` (biblioteca comercial de TikTok). Con una sola imagen, ver la fila "Formato" del estándar. Si no hay ninguna, no crear e informarlo.
9. **Crear**, en este orden, cada paso con `operation_status: DISABLE`:
   - Campaña con `smart_plus_campaign_create` (estándar, sección Campaña).
   - Grupo de anuncios con `smart_plus_adgroup_create`: estándar, segmentación de la configuración si la trae, `schedule_start_time` = ahora en UTC (`AAAA-MM-DD HH:MM:SS`).
   - Anuncio con `smart_plus_ad_create`: `ad_text_list` con los textos; `page_list: [{page_id}]` con el formulario; `ad_configuration` con `call_to_action_id`, `creative_auto_add_toggle` y `creative_auto_enhancement_strategy_list` del estándar; y un `creative_list` con un carrusel (`ad_format: CAROUSEL_ADS`, `identity_type`/`identity_id` del estándar, `image_info` con los `image_id` en el orden AD01, AD02, `music_info.music_id` y `material_name: AD01 <ID de Drive> | AD02 <ID de Drive>`).
   - Después de cada paso, revisar la respuesta. Si TikTok rechaza un valor, corregir solo ese valor y anotarlo para el estándar; si no se puede, parar.
10. No duplicar campañas existentes ni cambiar campañas existentes.
11. Si un paso falla o no se sabe si se creó, no repetirlo a ciegas: consultar primero (`smart_plus_campaign_get` con `filtering.campaign_name`).
12. **Activar al final**, sin pedir otra aprobación (el pedido de crear ya la incluye, `reglas/aprobacion-y-gasto.md`), solo si la campaña, el grupo y el anuncio quedaron sin errores: `smart_plus_ad_status_update`, `smart_plus_adgroup_status_update` y `smart_plus_campaign_status_update` con `operation_status: ENABLE`. Comprobar con `smart_plus_campaign_get` (`include_effective_status: true`) que quedaron activos o en revisión. Si algo falló, nada se activa: queda en `DISABLE` y se informa. TikTok revisa el anuncio antes de que empiece a gastar.
13. **Informar** los identificadores. TikTok es el registro de lo creado. La hoja de control todavía no tiene lugar para TikTok: no se agrega ahí hasta que la persona usuaria lo decida.

## Nombres
| Nivel | Formato | Ejemplo |
|---|---|---|
| Campaña | `Marca-TikTok-AAAAMMDD-grupo-NN` | `Stpol-TikTok-20261222-general-01` |
| Grupo de anuncios | `<campaña> - <grupo>` | `Stpol-TikTok-20261222-general-01 - general` |
| Anuncio | `<campaña> - AD` | `Stpol-TikTok-20261222-general-01 - AD` |
| Carrusel (`material_name`) | `AD01 <ID de Drive> \| AD02 <ID de Drive>` | `AD01 1t0m6BrnyHUJXeGV8xrR1dV8kwsp-pFrt \| AD02 13cqE1jcq1SX3lo55dgo6VZ50eR68Ff-X` |
| Imagen subida (`file_name`) | `<campaña> - ADnn - <ID de Drive>` | `Stpol-TikTok-20261221-general-01 - AD01 - 1t0m6BrnyHUJXeGV8xrR1dV8kwsp-pFrt` |

Fecha de Lima. `NN` es consecutivo por marca, grupo y día en TikTok. Antes de asignarlo, buscar el inicio del nombre (`Marca-TikTok-AAAAMMDD-grupo`) con `smart_plus_campaign_get`, `filtering.campaign_name`, sin filtrar por estado.

El nombre lleva la marca, así la revisión de costos la reconoce.

## Cómo se cuenta el uso de una pieza
Leer los anuncios de la cuenta con `smart_plus_ad_get` (todos los estados, todas las páginas) y contar en cuántos aparece el ID de Drive en el `material_name` de su carrusel (`creative_list`). Si TikTok no devuelve el `material_name`, contar las imágenes subidas cuyo `file_name` contiene el ID (`file_image_ad_search`).
