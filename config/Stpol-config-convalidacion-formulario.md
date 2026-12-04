# Stpol — configuración convalidacion (formulario)

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Stpol` / `convalidacion` |
| Campaña de referencia | `YANI-FORMULARIO-STPOL-CONVALIDACIONES-EDUCACION` (`120255539183890523`) |
| Extraída de Meta | 2026-12-03 12:21 (Lima) |
| Resultado del 2026-12-03 | 4 formularios, S/24.71, **S/6.18** por formulario |
| Por qué se eligió | Es la única campaña activa del grupo. Se conserva, pero es poco eficiente: conviene probar otro texto o formato |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Convalidación de experiencia laboral para auxiliares de educación |
| Precio | No figura en el anuncio |
| Beneficio que obtiene | Certificado "visado por la UGEL Huamanga", para ascensos laborales (texto del anuncio) |
| Duración y modalidad | No figura en el anuncio |

## Revisar antes de usar
- "Visado por la UGEL Huamanga" y "certificado para ascensos laborales": se validan con la autorización de la ficha de la marca.
- El original lleva el número 902 463 838 y un enlace `w.app`: se reemplazaron por los del asesor.

## Campaña
| Campo | Valor |
|---|---|
| objective | `OUTCOME_LEADS` |
| special_ad_categories | `[]` |
| Presupuesto de campaña | `daily_budget: 5000` (S/50 al día por campaña), `bid_strategy: LOWEST_COST_WITHOUT_CAP` |
| status | `paused` |

## Conjunto de anuncios
| Campo | Valor |
|---|---|
| Presupuesto del conjunto | ninguno (va en la campaña) |
| optimization_goal | `LEAD_GENERATION` |
| billing_event | `IMPRESSIONS` |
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
🎓 ¡𝗖𝗢𝗡𝗩𝗔𝗟𝗜𝗗𝗔 𝗧𝗨 𝗘𝗫𝗣𝗘𝗥𝗜𝗘𝗡𝗖𝗜𝗔 𝗟𝗔𝗕𝗢𝗥𝗔𝗟!
```

### Texto
```
🎓 ¡𝗖𝗢𝗡𝗩𝗔𝗟𝗜𝗗𝗔 𝗧𝗨 𝗘𝗫𝗣𝗘𝗥𝗜𝗘𝗡𝗖𝗜𝗔 𝗟𝗔𝗕𝗢𝗥𝗔𝗟!

📚 ¿Tienes experiencia trabajando con niños y estudiantes y aún no tienes tu certificado?

🏅 ¡Obtén tu certificado visado por la UGEL Huamanga!

✅ Certificado para ascensos laborales.
✅ Fortalece tu perfil profesional.
✅ Amplía tus oportunidades laborales.
✅ Convalida tus años de experiencia.

🚀 𝗦𝗧𝗣𝗢𝗟, 𝗧𝗨 𝗣𝗥𝗜𝗠𝗘𝗥 𝗣𝗔𝗦𝗢 𝗔 𝗟𝗔 𝗦𝗨𝗣𝗘𝗥𝗔𝗖𝗜Ó𝗡.

📲 INFORMES E INSCRIPCIONES:
WhatsApp: {CELULAR_LEGIBLE}
👉 https://wa.me/{CELULAR}
```
