# Estándar de campañas de formulario (formulario de Meta)

Datos que comparten todas las configuraciones `Marca-config-grupo-formulario.md`. Cada configuración agrega su oferta, título y texto, y en **Excepciones al estándar** solo lo que cambia. Si un dato está en las excepciones, manda la configuración.

Cambiar un valor aquí lo cambia en todas las marcas y grupos que no tengan una excepción. Avisar a la persona usuaria antes de hacerlo.

Una sola campaña por formulario, sin asesor. Los formularios no llegan solos al asesor: al crear la campaña, avisar quién los atenderá.

## Campaña
| Campo | Valor |
|---|---|
| objective | `OUTCOME_LEADS` |
| special_ad_categories | `[]` |
| Presupuesto de campaña | `daily_budget: 2000` (S/20 al día por campaña, desde el 2026-12-11), `bid_strategy: LOWEST_COST_WITHOUT_CAP` |
| Estado al crear | borrador; se publica activo al final (skill `crear-campana`, paso 12) |

## Conjunto de anuncios
| Campo | Valor |
|---|---|
| Presupuesto del conjunto | ninguno (va en la campaña) |
| optimization_goal | `LEAD_GENERATION` |
| billing_event | `IMPRESSIONS` |
| destination_type | `ON_AD` |
| page_id | `498748840211226` |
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
Un anuncio por pieza, hasta 2 (ver la skill `crear-campana`). Todos con el mismo título, texto y botón.

| Campo | Valor |
|---|---|
| Tipo | Formulario dentro de Meta |
| call_to_action_type | `SIGN_UP`, con `lead_gen_form_id` |
| lead_gen_form_id | El del formulario `ACTIVO` del grupo en la ficha de la marca (cada marca tiene los suyos). Sin uno, no se crea la campaña |
| link_url | no se envía: el conector pone el enlace de formularios |
| Estado al crear | borrador; se publica activo al final (skill `crear-campana`, paso 12) |

En el texto de la configuración:
- Va escrito el número de la marca para el grupo (sección 2 de la ficha), no el de un asesor.
- Termina con `📝 ¡Completa el formulario y aprovecha esta gran oportunidad!`, porque el botón abre el formulario (regla 9).
