# Configuración estándar de campaña

Basada en las campañas `PAOLO-*-STPOL-TODOS` consultadas el 2026-12-03. Pendiente de aprobación como estándar.

## Estructura
1 campaña por marca → 1 conjunto de anuncios → 4 anuncios (las 4 piezas más recientes de la marca, flyers y videos juntos, ordenadas por fecha de modificación del archivo).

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
| daily_budget | `3000` (S/30 al día) |
| optimization_goal | `CONVERSATIONS` (no usar `LINK_CLICKS`) |
| billing_event | `IMPRESSIONS` |
| Puja | menor costo sin límite (`LOWEST_COST_WITHOUT_CAP`) |
| destination_type | `WHATSAPP` |
| promoted_object | `page_id` y `whatsapp_phone_number` de la marca |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| status | `paused` |

### Segmentación A (por defecto)
`{"age_min":18,"age_max":65,"geo_locations":{"countries":["PE"]}}` con `advantage_audience: true`.

### Segmentación B (regional, opcional)
22 a 65 años. Ayacucho (ciudad + 80 km), Chiclayo (ciudad + 78 km) y regiones Áncash, Apurímac, Arequipa, Cajamarca, Callao, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lima, Moquegua, Pasco, Puno y Tumbes.

## Anuncio
| Campo | Valor |
|---|---|
| Formato | imagen única o video, enlace `https://api.whatsapp.com/send` |
| call_to_action | `WHATSAPP_MESSAGE`, `app_destination: WHATSAPP` |
| Texto | según `plantillas/textos-anuncio.md` |
| status | `paused` |

## Nombres
- Campaña: `MARCA-ASESOR-PRODUCTO-AAAAMMDD`
- Conjunto: `<campaña> - CJ1`
- Anuncio: `<campaña> - AD01` … `AD04`

## Cómo llega la pieza a Meta
- **Imagen por ventana de carga** (`upload_files`, `create_ad_image`, hasta 20 por vez): probado. Necesita a una persona.
- **Imagen por enlace** `https://lh3.googleusercontent.com/d/ID` en el campo `picture`: probado una vez. El archivo debe estar compartido como "cualquier persona con el enlace".
- **Video**: se sube con `create_ad_video` por ventana de carga y necesita miniatura. No probado.
