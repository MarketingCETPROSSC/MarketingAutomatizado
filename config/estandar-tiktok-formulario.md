# Estándar de campañas de formulario en TikTok

Datos que comparten todas las campañas de formulario de TikTok. Es la versión TikTok de [estandar-formulario.md](estandar-formulario.md): la oferta de cada grupo es la misma de su configuración de formulario (`Marca-config-grupo-formulario.md`), y lo propio de TikTok va en la sección **TikTok** de esa configuración (textos y excepciones). Si un dato está en esas excepciones, manda la configuración.

Cambiar un valor aquí lo cambia en todas las marcas y grupos de TikTok que no tengan una excepción. Avisar a la persona usuaria antes de hacerlo.

Se usa con el conector `TikTok for Business`, solo en la cuenta de TikTok de `CLAUDE.md`. Una sola campaña por formulario, sin asesor. Los formularios de TikTok no llegan solos al asesor: al crear la campaña, avisar quién los atenderá.

Las campañas son **Smart+** (Upgraded Smart+), como la campaña de formulario que ya funcionaba en la cuenta (`STPOL GENERAL - 01`, creada el 2026-12-17).

## Campaña
| Campo | Valor |
|---|---|
| Herramienta | `smart_plus_campaign_create` |
| objective_type | `LEAD_GENERATION` |
| budget_optimize_on | `false`: el presupuesto va en el grupo de anuncios, como en la campaña que ya funcionaba |
| budget_mode | `BUDGET_MODE_INFINITE` (sin tope en la campaña) |
| Estado al crear | `DISABLE`; se activa al final (skill `tiktok-crear-campana`) |

## Grupo de anuncios
| Campo | Valor |
|---|---|
| Herramienta | `smart_plus_adgroup_create` (uno por campaña) |
| promotion_type | `LEAD_GENERATION` |
| promotion_target_type | `INSTANT_PAGE` (formulario instantáneo de TikTok) |
| optimization_goal | `LEAD_GENERATION` (aceptado el 2026-12-21; TikTok lo muestra después como `LEADS`) |
| billing_event | `OCPM` |
| bid_type | `BID_TYPE_NO_BID` (entrega máxima, sin tope de costo) |
| budget_mode | `BUDGET_MODE_DYNAMIC_DAILY_BUDGET`: presupuesto diario promedio; TikTok puede gastar hasta un 25 % más un día si otro gasta menos |
| budget | `20` (S/20 al día; en TikTok el monto va en soles, no en céntimos). Aceptado el 2026-12-21. Si un monto queda bajo el mínimo de TikTok, se usa el mínimo y se informa (regla 4c) |
| schedule_type | `SCHEDULE_FROM_NOW`, con `schedule_start_time` = ahora en UTC: gasta hasta que se pause |
| Ubicaciones | Solo TikTok: `placement_type: PLACEMENT_TYPE_NORMAL`, `placements: ["PLACEMENT_TIKTOK"]` (decisión del 2026-12-21). Del 2026-12-16 al 21, la campaña que ya funcionaba tuvo todo su gasto y sus formularios en TikTok y nada en Pangle |
| Comentarios | Permitidos: `comment_disabled: false` (decisión del 2026-12-21) |
| Estado al crear | `DISABLE`; se activa al final |

Segmentación (si la configuración trae otra, esa la reemplaza completa). Perú, mayores de 18, y TikTok busca el público dentro de eso, como Advantage+ en Meta:

```json
{
  "targeting_optimization_mode": "AUTOMATIC",
  "targeting_spec": {"location_ids": ["3932488"], "spc_audience_age": "OVER_EIGHTEEN"}
}
```

`3932488` es Perú. Los departamentos tienen su propio ID (por ejemplo, Ayacucho `3947018`); se consultan con `tool_region_get` (vía `tool_execute`). En modo automático TikTok solo permite "18 o más" o "25 o más": no hay tope de 65 años.

## Anuncio
| Campo | Valor |
|---|---|
| Herramienta | `smart_plus_ad_create` (uno por grupo de anuncios) |
| Cuenta de TikTok que firma | `@instituto_stpol` (`identity_type: TT_USER`, `identity_id: 3efe55b5-e525-51ac-91ad-96b2c25a9d81`), para todas las marcas: se anuncia todo desde esa cuenta, como en Meta todas las marcas usan la misma página (decisión del 2026-12-21) |
| Formato | Carrusel (`CAROUSEL_ADS`) con 2 flyers del grupo (decisión del 2026-12-22; TikTok acepta más: 4 aceptadas el 2026-12-21). Con un solo flyer no hay recomendación de música (pide al menos 2 imágenes): buscar música por palabra (`SEARCH_BY_KEYWORD`) con las mismas condiciones de la fila siguiente; si TikTok rechaza el carrusel de una imagen, no crear e informarlo. Rechazó un flyer cuadrado (1254x1254) por su proporción, aunque la subida lo daba por válido; acepta los verticales, desde 1241x1268 (2026-12-22) |
| `material_name` del carrusel | Uno por carrusel (no por imagen): `AD01 <ID de Drive> \| AD02 <ID de Drive>`, hasta 255 caracteres. Cada imagen subida lleva además el ID de Drive en su nombre de archivo (`file_name`) |
| Música del carrusel | Obligatoria. La primera que recomiende TikTok para esas imágenes: `file_music_get` (vía `tool_execute`) con `music_scene: CAROUSEL_ADS`, `search_type: SEARCH_BY_RECOMMEND` y las URL de las imágenes subidas. Solo música con `sources: ["SYSTEM"]`: es la biblioteca de música comercial de TikTok, con licencia para anuncios dentro de TikTok. Nunca música subida por nosotros (`USER`) ni sacada de otro lugar |
| Textos (`ad_text_list`) | Los de la sección **TikTok** de la configuración: hasta 5, de 1 a 100 caracteres, sin emojis. TikTok los rota |
| Botón (`call_to_action_id`) | `7721811008695700486`: conjunto de botones solo de formulario, "Registrarse" y "Más información" (creado el 2026-12-21). No se usa el de la campaña que ya funcionaba (`7720431486230383617`), porque incluye "Visitar tienda" y "Realizar pedido ahora", que no coinciden con el formulario (regla 9) |
| Formulario (`page_list`) | El `page_id` del formulario de TikTok `ACTIVO` del grupo en la ficha de la marca. Sin uno, no se crea la campaña |
| Creatividades generadas por IA | No: `creative_auto_add_toggle: false`. Pueden mostrar textos u ofertas que no se revisaron (decisión del 2026-12-21) |
| Mejoras automáticas | Solo de imagen: `creative_auto_enhancement_strategy_list: ["IMAGE_QUALITY", "IMAGE_RESIZE"]` (decisión del 2026-12-21). Sin cambio de música (`MUSIC_REFRESH`) ni traducción y doblaje (`TRANSLATE_AND_DUB`) |
| Estado al crear | `DISABLE`; se activa al final |

Si alguna fila de este estándar vuelve a quedar sin decidir o por completar, no se crean campañas de TikTok hasta resolverla.

En los textos:
- No van números de teléfono ni enlaces: el número de la marca ya está impreso en el flyer, y la campaña de TikTok que ya funcionaba se aprobó sin ellos.
- Terminan pidiendo completar el formulario, porque el botón abre el formulario (regla 9).
- Sin emojis, que TikTok no acepta en el texto del anuncio, ni letras "negritas" de Unicode (𝗔𝗕𝗖), que también podría rechazar.

## Cómo se lee el resultado
- Formularios enviados = métrica `conversion` de `report_integrated_get`. En la campaña que ya funcionaba, `result` sale en 0 y `conversion` trae los formularios.
- Costo por formulario = `spend` / `conversion`.
- Fechas del reporte en la zona horaria de la cuenta (`America/Lima`).
