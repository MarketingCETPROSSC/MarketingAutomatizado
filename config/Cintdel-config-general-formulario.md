# Cintdel — configuración general (formulario)

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Cintdel` / `general` |
| Campaña de referencia | `YANI-FORMULARIO-CINTDEL` (`120255538907570523`) |
| Extraída de Meta | 2026-12-03 12:21 (Lima) |
| Resultado del 2026-12-03 | 10 formularios, S/28.17, **S/2.82** por formulario |
| Por qué se eligió | Más barata que la otra campaña del grupo, `YANI-SUSAN-CINTDEL-TODOS` (WhatsApp, S/3.89 por conversación). Se conserva |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Cursos con certificación en corto tiempo |
| Precio | Promoción: inscripción S/20 (pago único), primer certificado S/30, primera pensión S/30. Regular: matrícula S/50, pensión S/120 |
| Beneficio que obtiene | Certificado. El anuncio dice "Convenio con UGEL Huamanga" |
| Duración y modalidad | Virtual. La duración no figura |

## Revisar antes de usar
- "Convenio con UGEL Huamanga": se valida con la autorización de la ficha de la marca.
- Anuncia solo la primera pensión y el primer certificado: confirmar cuánto se paga después.
- El original lleva el número 941 092 442: se reemplazó por el del asesor.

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
🎓 ¡CERTIFÍCATE EN CORTO TIEMPO!
```

### Texto
```
🎓 ¡𝗖𝗘𝗥𝗧𝗜𝗙Í𝗖𝗔𝗧𝗘 𝗘𝗡 𝗖𝗢𝗥𝗧𝗢 𝗧𝗜𝗘𝗠𝗣𝗢!

🏅 Convenio con UGEL Huamanga.

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 Matrícula regular: S/50.
🔴 Pensión regular: S/120.

🎉 𝗣𝗥𝗢𝗠𝗢𝗖𝗜Ó𝗡 𝗗𝗘 𝗛𝗢𝗬:

✅ Inscripción: S/20 (pago único).
✅ Primer certificado: S/30.
✅ Primera pensión: S/30.

📚 Aprende desde cero.
💻 Modalidad virtual.
👨‍🏫 Docentes calificados.
⏰ Horarios flexibles.
🎓 Cursos con alta demanda laboral.

🚀 ¡Amplía tus oportunidades profesionales con CINTDEL!

📲 INFORMES E INSCRIPCIONES:
WhatsApp: {CELULAR_LEGIBLE}
👉 https://wa.me/{CELULAR}

📝 ¡Completa el formulario y aprovecha esta gran oportunidad!
```
