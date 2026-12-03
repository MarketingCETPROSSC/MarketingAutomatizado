# SantaFe — configuración estandar

## Estructura
1 campaña por asesor → 1 conjunto de anuncios → 4 anuncios (las 4 piezas más recientes de la marca, flyers y videos juntos, por fecha de modificación del archivo).

## Nombres
- Campaña: `SantaFe-NombreAsesor-AAAAMMDD` (ejemplo: `SantaFe-Rocio-20261203`)
- Conjunto: `<campaña> - CJ1`
- Anuncios: `<campaña> - AD01` … `AD04`
- Si el mismo asesor necesita otra campaña el mismo día, agregar `-2`, `-3`.

## Campaña
| Campo | Valor |
|---|---|
| objective | `OUTCOME_ENGAGEMENT` |
| special_ad_categories | `[]` |
| Presupuesto de campaña | ninguno (`is_adset_budget_sharing_enabled: false`) |
| status | `paused` |

## Conjunto de anuncios
| Campo | Valor |
|---|---|
| daily_budget | `3000` (S/30 al día por asesor) |
| optimization_goal | `CONVERSATIONS` |
| billing_event | `IMPRESSIONS` |
| Puja | menor costo sin límite (`LOWEST_COST_WITHOUT_CAP`) |
| destination_type | `WHATSAPP` |
| page_id | `498748840211226` (confirmar que es la página correcta para esta marca) |
| whatsapp_phone_number | celular del asesor en `marcas/santa-fe.md` |
| targeting | `{"age_min":18,"age_max":65,"geo_locations":{"countries":["PE"]}}` |
| advantage_audience | `true` |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| status | `paused` |

## Anuncio
| Campo | Valor |
|---|---|
| Formato | imagen única o video, enlace `https://api.whatsapp.com/send` |
| call_to_action | `WHATSAPP_MESSAGE`, `app_destination: WHATSAPP` |
| Texto | según `plantillas/textos-anuncio.md` |
| status | `paused` |
