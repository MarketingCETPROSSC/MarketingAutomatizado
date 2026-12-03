# SantaFe — configuración titulacion

**INCOMPLETA:** falta elegir la campaña de referencia. No crear campañas con este archivo hasta completarlo.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `SantaFe` / `titulacion` |
| Campaña de referencia | POR COMPLETAR |
| Extraída de Meta | POR COMPLETAR |

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Titulación en 12 meses |
| Precio | POR COMPLETAR. Los anuncios dicen "pensión mensual S/65"; el manual dice que S/65 es el certificado mensual y que no se pagan pensiones |
| Beneficio que obtiene | Título de Auxiliar Técnico, al cumplir los requisitos |
| Modalidad | POR COMPLETAR. Los anuncios dicen "virtual y presencial"; el manual, virtual |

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
| page_id | `498748840211226` (confirmar que es la página de esta marca) |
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
