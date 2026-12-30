---
name: tiktok-crear-campana
description: Crea y activa campañas de formulario en TikTok Ads (Smart+), una por marca, grupo y formulario, para Stpol, SantaFe o Cintdel con los videos y flyers de Drive y la configuración de formulario marcada ACTIVA en la tabla TikTok del índice. Usar cuando se pida crear o preparar campañas de TikTok. Para Meta se usa `crear-campana`.
---

# Crear y activar campañas de TikTok

Todo se hace con el conector `TikTok for Business` y solo en la cuenta de TikTok de `CLAUDE.md`. Solo campañas de formulario. Los valores salen de `config/estandar-tiktok-formulario.md`, salvo los de "Excepciones al estándar TikTok" de la configuración.

Lo creado queda en `DISABLE` (no gasta) hasta el último paso.

1. **Antes de nada:** si el estándar de TikTok tiene algo `POR DECIDIR` o `POR COMPLETAR`, no crear e informar qué falta.
2. **Configuración:** leer `reglas/aprobacion-y-gasto.md`, `reglas/revision-antes-de-publicar.md` y la tabla **TikTok** de `config/indice.md`. Para cada marca y grupo pedido, tomar la única configuración `ACTIVA`, su oferta y su sección **TikTok**. Si no hay `ACTIVA`, hay varias, o la sección **TikTok** falta o tiene `POR COMPLETAR`, no crear ese grupo e informarlo.
3. **Formulario:** en `marcas/<marca>.md`, sección "Formularios de TikTok", el único formulario `ACTIVO` del grupo (`page_id`). Si no hay uno o hay más de uno, no crear ese grupo e informarlo. Los formularios no llegan solos al asesor: avisar quién los atenderá.
4. **Piezas:** 3 anuncios por campaña, 2 videos y 1 carrusel de 2 flyers (`reglas/aprobacion-y-gasto.md`, sección TikTok, "3 anuncios por campaña").
   - Listar los videos y las imágenes directas de la subcarpeta del grupo en Drive, sin abrir ni revisar su contenido (`reglas/revision-antes-de-publicar.md`, "Piezas") y sin duplicados (mismo tamaño en bytes). De una pieza a otra, primero la que no usa ninguna campaña de TikTok encendida del grupo ni otra del mismo pedido, luego la menos usada y, si empatan, la más reciente (`createdTime`).
   - Descartar los flyers cuadrados: TikTok los rechaza. Se sabe por el ancho y alto que devuelve la subida, o por una nota de rechazo en una sección `Reemplazo TikTok` del documento del día (`reglas/documento-del-dia-tiktok.md`) o en un documento suelto `Reemplazo TikTok`.
   - Descartar los videos que TikTok no aprobó: los de un anuncio con `AD_STATUS_REVIEW_PARTIALLY_APPROVED` que siguen con 0 impresiones un día después de crearse.
   - Sin videos suficientes, completar con carruseles; sin flyers aceptables, completar con videos. Si no alcanzan las piezas libres, repetir las de otras campañas, nunca dos veces en la misma. Con menos de 3 anuncios posibles, crear con los que haya (mínimo 1) y decirlo.
   - Antes de crear, comprobar cuántas campañas encendidas tiene el grupo y no pasar de su número (misma sección, "Campañas por grupo"), salvo que la persona usuaria pida otra cantidad.
5. **Textos:** los de "Textos TikTok" de la configuración (hasta 5). Comprobar que cada uno tenga de 1 a 100 caracteres, sin emojis, sin número ni enlace. Mostrar los puntos de "Revisar antes de usar (TikTok)" y no seguir sin una decisión sobre cada uno.
6. **Resumen y aprobación:** campañas por marca y grupo, formulario, piezas, textos, segmentación y presupuesto diario por campaña y total. Esperar aprobación, salvo que el pedido ya apruebe ese lote.
7. **Preparar las piezas, antes de crear la campaña:** así no quedan campañas sin anuncio si una pieza falla. Los archivos deben estar compartidos como "cualquier persona con el enlace".
   - **Flyers:** `file_image_ad_upload` vía `tool_execute` con `upload_type: UPLOAD_BY_URL`, `image_url: https://lh3.googleusercontent.com/d/<ID de Drive>` y `file_name: <campaña> - ADnn - <ID de Drive>` (debe ser único en la cuenta; el segundo flyer del carrusel lleva otro ID). Guardar cada `image_id`. Si `width` y `height` son iguales, es cuadrado: no usarlo y tomar el siguiente.
   - **Videos ya subidos:** buscar el ID de Drive en los anuncios de la cuenta (`smart_plus_ad_get`, `video_info.file_name`) y reutilizar su `video_id` y el `web_uri` de su portada, sin volver a subirlo.
   - **Videos nuevos:** `file_video_ad_upload` vía `tool_execute` con `upload_type: UPLOAD_BY_URL`, `video_url: https://drive.usercontent.google.com/download?id=<ID de Drive>&export=download&confirm=t` y el mismo `file_name`. Después, `file_video_suggestcover_get` con el `video_id` y `poster_number: 3` (puede tardar de 30 segundos a 5 minutos en estar listo) y subir la primera portada con `file_image_ad_upload` y `file_name: Portada - <campaña> - ADnn`.
   - Si una pieza falla, o la tarea no tiene permiso para subir videos, usar la siguiente (primero otro video ya subido) y decirlo. Si no queda ninguna, no crear nada.
8. **Música de cada carrusel:** `file_music_get` vía `tool_execute` con `music_scene: CAROUSEL_ADS`, `search_type: SEARCH_BY_RECOMMEND` y `filtering.image_urls` con las `image_url` que devolvió la subida; usar la primera con `sources: ["SYSTEM"]` (biblioteca comercial de TikTok). Con una sola imagen, ver la fila "Flyers del carrusel" del estándar. Si no hay ninguna, no usar ese carrusel, completar con otra pieza e informarlo.
9. **Crear**, en este orden, cada paso con `operation_status: DISABLE`:
   - Campaña con `smart_plus_campaign_create` (estándar, sección Campaña).
   - Grupo de anuncios con `smart_plus_adgroup_create`: estándar, segmentación de la configuración si la trae, `schedule_start_time` = ahora en UTC (`AAAA-MM-DD HH:MM:SS`).
     - Sacar la hora con `date -u '+%Y-%m-%d %H:%M:%S'` justo antes de crear cada grupo. No usar la hora de Lima ni la que aparece en los `request_id` de TikTok, que va 8 horas adelantada.
     - Después de crearlo, leerlo con `smart_plus_adgroup_get` (`create_time` y `schedule_start_time`, las dos en UTC). El inicio no puede ser más de 10 minutos posterior a la creación. Si lo es, corregirlo antes de activar con `smart_plus_adgroup_update`, solo `schedule_start_time`, a 20 minutos desde ahora en UTC (TikTok no acepta menos de 15). Las tareas programadas no tienen permiso para ese cambio. Si no se puede, activar igual y anotar `INICIO TARDE | campaña | hora de inicio en Lima`.
   - Anuncios con una sola llamada a `smart_plus_ad_create`: `ad_text_list` con los textos; `page_list: [{page_id}]` con el formulario; `ad_configuration` con `call_to_action_id`, `creative_auto_add_toggle` y `creative_auto_enhancement_strategy_list` del estándar; y `creative_list` con los 3 anuncios, cada uno en su `creative_info` con `identity_type`/`identity_id` del estándar:
     - video: `ad_format: SINGLE_VIDEO`, `video_info: {video_id, file_name: "<campaña> - ADnn - <ID de Drive>"}` e `image_info: [{web_uri: <portada>}]`;
     - carrusel: `ad_format: CAROUSEL_ADS`, `image_info: [{web_uri: <image_id>}, …]`, `music_info.music_id` y `material_name: ADnn <ID de Drive> | <ID de Drive>`.
   - Si TikTok rechaza una pieza al crear el anuncio, repetir la llamada sin ella, con la siguiente. Si no queda ninguna, la campaña se queda en `DISABLE` y se informa.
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
| Video (`video_info.file_name`) | `<campaña> - ADnn - <ID de Drive>` | `Stpol-TikTok-20261222-general-02 - AD02 - 1Giq5a_tYVTH1Y20R-9sWCyyJl4RzLPj8` |
| Carrusel (`material_name`) | `ADnn <ID de Drive> \| <ID de Drive>` | `AD03 1t0m6BrnyHUJXeGV8xrR1dV8kwsp-pFrt \| 13cqE1jcq1SX3lo55dgo6VZ50eR68Ff-X` |
| Imagen subida (`file_name`) | `<campaña> - ADnn - <ID de Drive>` | `Stpol-TikTok-20261221-general-01 - AD01 - 1t0m6BrnyHUJXeGV8xrR1dV8kwsp-pFrt` |

Fecha de Lima. `NN` es consecutivo por marca, grupo y día en TikTok. Antes de asignarlo, buscar el inicio del nombre (`Marca-TikTok-AAAAMMDD-grupo`) con `smart_plus_campaign_get`, `filtering.campaign_name`, sin filtrar por estado.

El nombre lleva la marca, así la revisión de costos la reconoce.

## Cómo se cuenta el uso de una pieza
Leer los anuncios de la cuenta con `smart_plus_ad_get` (todos los estados, todas las páginas) y contar en cuántos aparece el ID de Drive en su `creative_list`: en el `material_name` de los carruseles y en el `material_name` o `video_info.file_name` de los videos. Si TikTok no devuelve el dato de un flyer, contar las imágenes subidas cuyo `file_name` contiene el ID (`file_image_ad_search`).
