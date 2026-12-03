# Stpol — configuración presencial

**INCOMPLETA:** falta el ID del formulario. No crear campañas con este archivo hasta completarlo.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Stpol` / `presencial` |
| Campaña de referencia | `YANI-FORMULARIO-STPOL-PRESENCIAL-AYACUCHO` (`120255537628440523`) |
| Extraída de Meta | 2026-12-03 12:21 (Lima) |
| Resultado al extraer | 3 formularios, S/5.41, S/1.80 por formulario (iniciada el 2026-12-03 10:54) |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Cursos presenciales en Ayacucho |
| Precio | Pago único de S/80 por todo el curso |
| Beneficio que obtiene | Aprende desde cero, horarios flexibles. Documento que recibe: POR CONFIRMAR |
| Duración y modalidad | 4 meses, 100% presencial, sede Ayacucho |

## Revisar antes de usar
- El cierre dice "SPOL" en lugar de "STPOL".
- El original lleva el número de la marca 987 289 910 y un enlace `w.app`: se reemplazaron por los del asesor.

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
  "geo_locations": {"regions": [{"key": "2761"}], "location_types": ["home", "recent"]},
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"age": 1, "gender": 1, "geo": 1}}
}
```

## Anuncios
4 anuncios, uno por pieza. La campaña de referencia tiene 1.

| Campo | Valor |
|---|---|
| Tipo | Formulario dentro de Meta |
| call_to_action | `SIGN_UP`, con `lead_gen_form_id` |
| lead_gen_form_id | POR COMPLETAR (no se puede leer desde aquí) |
| link | `http://fb.me/` |
| status | `paused` |

`{CELULAR}` es el celular del asesor con 51 y sin espacios. `{CELULAR_LEGIBLE}` es el mismo, sin 51 y en grupos de tres.

Región: Ayacucho. Advantage+ puede ampliar también la ubicación (`geo: 1`): para una oferta presencial conviene decidir si se permite.

### Título
```
🎓 ¡𝗔𝗬𝗔𝗖𝗨𝗖𝗛𝗢, 𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗣𝗢𝗥 𝗦𝗢𝗟𝗢 𝗦/𝟴𝟬!
```

### Texto
```
🎓 ¡𝗔𝗬𝗔𝗖𝗨𝗖𝗛𝗢, 𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗣𝗢𝗥 𝗦𝗢𝗟𝗢 𝗦/𝟴𝟬!

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 𝗣𝗔𝗚𝗢 Ú𝗡𝗜𝗖𝗢: 𝗦/𝟴𝟬 𝗣𝗢𝗥 𝗧𝗢𝗗𝗢 𝗘𝗟 𝗖𝗨𝗥𝗦𝗢.

📅 Duración: 4 meses.

✅ Aprende desde cero.
✅ Modalidad 100% presencial.
✅ Docentes calificados.
✅ Horarios flexibles.
✅ Cursos con alta demanda laboral.

📍 Sede Ayacucho.

🚀 𝗦𝗣𝗢𝗟, 𝗧𝗨 𝗣𝗥𝗜𝗠𝗘𝗥 𝗣𝗔𝗦𝗢 𝗔 𝗟𝗔 𝗦𝗨𝗣𝗘𝗥𝗔𝗖𝗜Ó𝗡.

📲 INFORMES Y MATRÍCULAS:
WhatsApp: {CELULAR_LEGIBLE}
👉 https://wa.me/{CELULAR}
```
