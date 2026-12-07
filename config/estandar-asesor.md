# Estándar de campañas de asesor (WhatsApp)

Datos que comparten todas las configuraciones `Marca-config-grupo-asesor.md`. Cada configuración agrega su oferta, título y texto, y en **Excepciones al estándar** solo lo que cambia. Si un dato está en las excepciones, manda la configuración.

Cambiar un valor aquí lo cambia en todas las marcas y grupos que no tengan una excepción. Avisar a la persona usuaria antes de hacerlo.

Una campaña por asesor `ACTIVO` y grupo.

## Campaña
| Campo | Valor |
|---|---|
| objective | `OUTCOME_ENGAGEMENT` |
| special_ad_categories | `[]` |
| Presupuesto de campaña | ninguno: va en el conjunto |
| Estado al crear | borrador; se publica activo al final (skill `crear-campana`, paso 12) |

## Conjunto de anuncios
| Campo | Valor |
|---|---|
| daily_budget | `3000` (S/30 al día por campaña) |
| optimization_goal | `CONVERSATIONS` (conversaciones: mensajes iniciados). Siempre este en campañas de asesor; no usar `MESSAGING_PURCHASE_CONVERSION` (compras por mensaje), por decisión del 2026-12-05 |
| billing_event | `IMPRESSIONS` |
| Puja | `LOWEST_COST_WITHOUT_CAP` |
| destination_type | `WHATSAPP` |
| page_id | `498748840211226` |
| whatsapp_phone_number | celular del asesor con +51, nunca el número de la marca. Debe estar vinculado a la página |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| Estado al crear | borrador; se publica activo al final (skill `crear-campana`, paso 12) |

Segmentación (Advantage+ va dentro, en `targeting_automation`). Si la configuración trae otra segmentación, esa la reemplaza completa:

```json
{
  "age_min": 18,
  "age_max": 65,
  "geo_locations": {"countries": ["PE"], "location_types": ["home", "recent"]},
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"age": 1, "gender": 1}}
}
```

## Anuncios
Un anuncio por pieza, hasta 4 (ver la skill `crear-campana`). Todos con el mismo título, texto y botón.

| Campo | Valor |
|---|---|
| Tipo | Conversación de WhatsApp |
| call_to_action_type | `WHATSAPP_MESSAGE` |
| link_url | `https://api.whatsapp.com/send` |
| Estado al crear | borrador; se publica activo al final (skill `crear-campana`, paso 12) |

En el título y el texto de la configuración:
- `{CELULAR}` es el celular del asesor con 51 y sin espacios.
- `{CELULAR_LEGIBLE}` es el mismo, sin 51 y en grupos de tres.
- El texto invita a escribir por WhatsApp y termina con `https://wa.me/{CELULAR}`.
