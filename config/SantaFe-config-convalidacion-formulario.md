# SantaFe — configuración convalidacion (formulario)

**GRUPO BLOQUEADO** en la ficha de SantaFe hasta confirmar la oferta de 4 meses. No crear campañas con este archivo mientras siga así.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `SantaFe` / `convalidacion` |
| Campaña de referencia | `YANI-FORMULARIO-SANTA FE-CONVALIDACIONES - TITULACIONES` (`120255539424020523`) |
| Extraída de Meta | 2026-12-04 09:24 (Lima) |
| Resultado del 2026-12-03 | 9 formularios, S/25.65, **S/2.85** por formulario |
| Por qué se eligió | Es la única campaña del grupo |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Titulación por experiencia laboral |
| Precio | No figura en el anuncio |
| Beneficio que obtiene | Título institucional, "sujeto al cumplimiento de los requisitos" (texto del anuncio) |
| Duración y modalidad | 4 meses según el anuncio (POR CONFIRMAR). La modalidad no figura |

## Revisar antes de usar
- La oferta de 4 meses está por confirmar (ver pendientes de la ficha).
- "Prepárate para ascensos laborales": confirmar que corresponde a esta oferta.
- El original lleva el número 902 463 838, que también aparece en campañas de convalidación de Stpol, y un enlace `walink.co`: se reemplazaron.
- El presupuesto va en el conjunto (S/40), no en la campaña como en las otras configuraciones de formulario.

## Campaña
| Campo | Valor |
|---|---|
| objective | `OUTCOME_LEADS` |
| special_ad_categories | `[]` |
| Presupuesto de campaña | ninguno (`is_adset_budget_sharing_enabled: false`) |
| status | `paused` |

## Conjunto de anuncios
| Campo | Valor |
|---|---|
| daily_budget | `4000` (S/40 al día por campaña) |
| optimization_goal | `LEAD_GENERATION` |
| billing_event | `IMPRESSIONS` |
| Puja | `LOWEST_COST_WITHOUT_CAP` |
| destination_type | `ON_AD` |
| page_id | `498748840211226` |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| status | `paused` |

Segmentación (Advantage+ va dentro; no enviar además el parámetro `advantage_audience`):

```json
{
  "age_min": 18,
  "age_max": 65,
  "geo_locations": {"countries": ["PE"], "location_types": ["home", "recent"]},
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"age": 1, "gender": 1}}
}
```

## Anuncios
4 anuncios, uno por pieza. La campaña de referencia tiene 1.

| Campo | Valor |
|---|---|
| Tipo | Formulario dentro de Meta |
| call_to_action | `SIGN_UP`, con `lead_gen_form_id` |
| lead_gen_form_id | El del formulario `ACTIVO` del grupo en la ficha de la marca |
| link | `http://fb.me/` |
| status | `paused` |

`{CELULAR}` es el celular del asesor con 51 y sin espacios. `{CELULAR_LEGIBLE}` es el mismo, sin 51 y en grupos de tres.

### Título
```
🎓 ¡TITÚLATE EN SOLO 4 MESES!
```

### Texto
```
🎓 ¡𝗧𝗜𝗧Ú𝗟𝗔𝗧𝗘 𝗣𝗢𝗥 𝗘𝗫𝗣𝗘𝗥𝗜𝗘𝗡𝗖𝗜𝗔 𝗟𝗔𝗕𝗢𝗥𝗔𝗟!

🔥 ¡Obtén tu título institucional en solo 4 meses!

✅ Convalida tu experiencia laboral.
✅ Fortalece tu perfil profesional.
✅ Amplía tus oportunidades laborales.
✅ Prepárate para ascensos laborales.

🎓 Titulación sujeta al cumplimiento de los requisitos.

🚀 𝗦𝗔𝗡𝗧𝗔 𝗙𝗘, 𝗙𝗢𝗥𝗠𝗔𝗠𝗢𝗦 𝗣𝗘𝗥𝗦𝗢𝗡𝗔𝗦, 𝗖𝗢𝗡𝗦𝗧𝗥𝗨𝗜𝗠𝗢𝗦 𝗙𝗨𝗧𝗨𝗥𝗢𝗦.

📲 INFORMES E INSCRIPCIONES:
WhatsApp: {CELULAR_LEGIBLE}
👉 https://wa.me/{CELULAR}
```
