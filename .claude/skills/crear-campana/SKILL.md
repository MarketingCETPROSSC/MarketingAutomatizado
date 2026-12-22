---
name: crear-campana
description: Crea y activa campañas de Meta Ads, una por asesor de venta y grupo, para Stpol, SantaFe o Cintdel con las piezas más recientes de Drive y la configuración marcada ACTIVA. Usar cuando se pida crear o preparar campañas.
---

# Crear y activar campañas

Todo se hace con el conector `Meta Ads` y solo en la cuenta `593147022047303` (`CLAUDE.md`). El conector trabaja en **modo borrador**: lo creado queda como borrador en el Administrador de anuncios y no gasta hasta que se publica.

1. Leer `reglas/aprobacion-y-gasto.md`, `reglas/revision-antes-de-publicar.md` y `config/indice.md`. Para cada marca y grupo pedido, tomar la única configuración `ACTIVA`, leer ese archivo y su estándar (`config/estandar-asesor.md` o `config/estandar-formulario.md`, según el tipo). Los valores salen del estándar, salvo los de "Excepciones al estándar" de la configuración, que lo reemplazan. Si no hay configuración `ACTIVA`, hay varias o tiene `POR COMPLETAR`, no crear ese grupo e informarlo.
2. Leer `marcas/<marca>.md`. Si la configuración es `asesor`, se crea una campaña por cada asesor `ACTIVO` del grupo, dentro de lo pedido. Si es `formulario`, se crea una sola campaña por formulario, sin asesores. Un asesor que no esté `ACTIVO`, no tenga celular o no pertenezca al grupo no se usa.
3. En la carpeta de Drive de la marca, abrir la subcarpeta llamada igual que el grupo. Si no existe o la persona usuaria bloqueó el grupo en la ficha, no crear ese grupo e informarlo. Listar sus imágenes directas y ordenarlas (los videos solo se usan cuando la persona usuaria lo indica en el pedido; si no, se ignoran) por fecha de subida (`createdTime`), no de modificación: esta cambia al compartir un archivo.
4. Elegir sin abrir ni revisar el contenido de las piezas (`reglas/revision-antes-de-publicar.md`, "Piezas"): solo descartar duplicados (mismo tamaño en bytes) y tomar las 2 más recientes (2 flyers por campaña, decisión del 2026-12-22). Si solo hay 1, usarla. En formulario, cada campaña del grupo lleva flyers distintos (`reglas/aprobacion-y-gasto.md`, punto 9): tomar las 2 más recientes que no use otra campaña activa del grupo ni otra del mismo pedido; si no alcanzan, decirlo en el resumen. En asesor, las mismas piezas pueden repetirse en las campañas de todos los asesores y en otros días.
5. Si no hay ninguna pieza, o falta asesor, celular, formulario (en campañas de formulario) o página: no crear; informar lo que falta. En campañas de asesor, comprobar con `ads_get_whatsapp_accounts` (página del estándar) que el celular del asesor está vinculado; si no está, no crear esa campaña y dar a la persona usuaria el enlace `page_whatsapp_settings_url` para vincularlo.
6. Tomar título y texto de la configuración y reemplazar `{CELULAR}` (con 51, sin espacios) y `{CELULAR_LEGIBLE}` (sin 51, en grupos de tres) por el celular del asesor. Mostrar los puntos de "Revisar antes de usar" y no seguir sin una decisión sobre cada uno. Comprobar que no quede `{CELULAR`, un enlace `w.app` ni el número de otra persona.
7. Mostrar el resumen (campañas por asesor y grupo, celulares, piezas, texto final, segmentación, presupuesto diario por campaña y total) y esperar aprobación, salvo que el pedido ya apruebe ese lote.
8. Preparar, en este orden y con los valores del estándar y la configuración:
   - Campaña con `ads_create_campaign`. En asesor, sin presupuesto de campaña (el presupuesto va en el conjunto). En formulario, con `campaign_daily_budget`.
   - Conjunto con `ads_create_ad_set`. Si es `asesor`, `promoted_object` lleva `page_id` y `whatsapp_phone_number` con el celular del asesor (con +51), nunca el número de la marca. Si es `formulario`, no lleva WhatsApp.
   - Por cada pieza (hasta 2), la creatividad con `ads_create_creative` y el anuncio con `ads_create_ad` y `{"creative_id":"…"}`. Si es `formulario`, la creatividad usa el `lead_gen_form_id` del formulario `ACTIVO` del grupo en la ficha (si no hay uno o hay más de uno, no crear ese grupo e informarlo; si Meta lo rechaza, no reintentar con otro: informarlo). Los formularios no llegan solos al asesor: avisar quién los atenderá.
   - Después de cada paso, revisar `active_errors`. Si hay errores, corregirlos con `ads_update_entity` antes de seguir.
9. No usar `ads_duplicate_entity` ni cambiar campañas existentes.
10. Si un paso falla o no se sabe si se creó, no repetirlo a ciegas: consultar primero (`ads_get_ad_entities` con `object_state: draft`).
11. Meta es el registro de lo creado. Informar los identificadores y agregar las campañas a la hoja de control; si no se puede actualizar, decirlo.
12. Publicar y activar al final, sin pedir otra aprobación: el pedido de crear ya la incluye (`reglas/aprobacion-y-gasto.md`). Solo si la campaña, el conjunto y todos sus anuncios quedaron sin errores: `ads_activate_entity` con la campaña como `entity_id`, `entity_type: campaign` y `publish_as_active: true`, que publica la campaña con su conjunto y anuncios. Luego comprobar con `ads_get_ad_entities` (`object_ids`) que quedaron publicados y activos; si queda pendiente, informarlo. Si algo falló, no publicar nada de esa campaña: queda como borrador y se informa. Los anuncios pasan a revisión de Meta y empiezan a gastar cuando Meta los aprueba.

No duplicar la campaña de referencia: la copia conserva el WhatsApp de su asesor.

## Nombres
| Nivel | Formato | Ejemplo |
|---|---|---|
| Campaña | `Marca-NombreAsesor-AAAAMMDD-grupo-NN` | `SantaFe-Rocio-20261203-titulacion-01` |
| Conjunto | `<campaña> - <configuración>` | `SantaFe-Rocio-20261203-titulacion-01 - titulacion` |
| Campaña de formulario | `Marca-Formulario-AAAAMMDD-grupo-NN` | `Stpol-Formulario-20261204-convalidacion-01` |
| Anuncios | `<campaña> - AD01 - <ID del archivo en Drive>` y `AD02` | `SantaFe-Rocio-20261203-titulacion-01 - AD01 - 1ZFb1wiDDFKdAByGQB0YS2VcbBcpJg7cg` |

Fecha de Lima. `NN` es consecutivo por asesor, grupo y día. Antes de asignarlo, buscar el inicio del nombre (`Marca-NombreAsesor-AAAAMMDD-grupo`) con `ads_get_ad_entities`, nivel `campaign`, filtro `name` `CONTAIN`, sin filtrar por estado; y también en los borradores (`object_state: draft`). Nombres de asesor sin espacios ni tildes.

El ID de Drive en el nombre del anuncio permite saber qué pieza usa y comparar resultados por pieza.

## Cómo llega la pieza a Meta
- **Imagen por enlace:** `image_url` con `https://lh3.googleusercontent.com/d/ID` en `ads_create_creative`; Meta la copia a la cuenta. El archivo debe estar compartido como "cualquier persona con el enlace".
- **Video (solo si la persona usuaria lo pide):** se sube con `ads_create_upload_url` y `ads_finalize_upload`, y se espera a que esté listo (`ads_get_ad_videos`). No probado.
- No activar las mejoras automáticas de Advantage+ en la creatividad (`advantage_plus_creative`), salvo pedido de la persona usuaria.
