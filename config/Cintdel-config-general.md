# Cintdel — configuración general

**INCOMPLETA:** faltan la campaña de referencia, la página de Facebook y los asesores. No crear campañas con este archivo hasta completarlo.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Cintdel` / `general` |
| Campaña de referencia | POR COMPLETAR |
| Extraída de Meta | POR COMPLETAR |

## Oferta
POR COMPLETAR

## Campaña
| Campo | Valor |
|---|---|
| objective | `OUTCOME_ENGAGEMENT` |
| special_ad_categories | `[]` |
| Presupuesto de campaña | ninguno (`is_adset_budget_sharing_enabled: false`) |
| status | `paused` |

## Conjunto de anuncios
Valores del estándar anterior; se reemplazan al extraer la campaña de referencia.

| Campo | Valor |
|---|---|
| daily_budget | `3000` (S/30 al día por campaña) |
| optimization_goal | `CONVERSATIONS` |
| billing_event | `IMPRESSIONS` |
| Puja | `LOWEST_COST_WITHOUT_CAP` |
| destination_type | `WHATSAPP` |
| page_id | POR COMPLETAR |
| whatsapp_phone_number | celular del asesor |
| targeting | `{"age_min":18,"age_max":65,"geo_locations":{"countries":["PE"]}}` con `advantage_audience: true` |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| status | `paused` |

## Anuncios
4 anuncios, uno por pieza. Botón `WHATSAPP_MESSAGE`, `app_destination: WHATSAPP`, link `https://api.whatsapp.com/send`, `status: paused`.

### Título
POR COMPLETAR

### Texto
POR COMPLETAR. Termina con `https://wa.me/{CELULAR}`.
