# Stpol — configuración general (asesor)

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Stpol` / `general` |
| Campaña de referencia | `PAOLO-MILAGROS-STPOL-TODOS-02` (`120255524455890523`) |
| Extraída de Meta | 2026-12-04 09:24 (Lima) |
| Resultado del 2026-12-03 | 71 conversaciones, S/37.60, **S/0.53** por conversación |
| Por qué se eligió | La más barata del grupo con el celular correcto de su asesor. `PAOLO-RENATO-STPOL-TODOS-2` (S/0.54) usa el número de la marca |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Cursos de alta demanda laboral |
| Precio | Matrícula S/30 (antes S/80), pensión mensual S/45 (antes S/120) |
| Beneficio que obtiene | Aprende desde cero, horarios flexibles, docentes calificados. Documento que recibe: POR CONFIRMAR |
| Duración y modalidad | Virtual y presencial |

## Revisar antes de usar
- El título del original parece un saludo de chat ("¡Hola! Deseo información… ¿Te fue útil esta conversación hasta ahora?"). Propuesta: "¡Estudia con solo S/45 al mes!", que usan otras campañas del grupo.
- `~~S/80~~` y `~~S/120~~` probablemente se ven con las rayitas en Facebook.
- El original lleva un enlace `w.app`: se reemplazó por el del asesor.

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
| daily_budget | `3000` (S/30 al día por campaña) |
| optimization_goal | `CONVERSATIONS` |
| billing_event | `IMPRESSIONS` |
| Puja | `LOWEST_COST_WITHOUT_CAP` |
| destination_type | `WHATSAPP` |
| page_id | `498748840211226` |
| whatsapp_phone_number | celular del asesor |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| status | `paused` |

Segmentación (Advantage+ va dentro; no enviar además el parámetro `advantage_audience`):

```json
{
  "age_min": 18,
  "age_max": 65,
  "geo_locations": {"countries": ["PE"], "location_types": ["frequently_in", "home", "recent"]},
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"age": 1, "gender": 1}}
}
```

## Anuncios
4 anuncios, uno por pieza. La campaña de referencia tiene 1.

| Campo | Valor |
|---|---|
| Tipo | Conversación de WhatsApp |
| call_to_action | `WHATSAPP_MESSAGE`, `app_destination: WHATSAPP` |
| link | `https://api.whatsapp.com/send` |
| status | `paused` |

`{CELULAR}` es el celular del asesor con 51 y sin espacios.

### Título
```
¡Hola! Deseo información sobre los cursos que brinda STPOL. ¿Te fue útil esta conversación hasta ahora?
```

### Texto
```
🎓 ¡𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗖𝗢𝗡 𝗦𝗢𝗟𝗢 𝗦/𝟰𝟱 𝗔𝗟 𝗠𝗘𝗦!

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 Matrícula: Antes ~~S/80~~, ahora S/30.
🔴 Pensión mensual: Antes ~~S/120~~, ahora S/45.

✅ Aprende desde cero.
✅ Modalidad virtual y presencial.
✅ Docentes calificados.
✅ Horarios flexibles.
✅ Cursos con alta demanda laboral.

🚀 ¡Prepárate para tu futuro profesional con STPOL!

📲 Solicita información e inscríbete aquí:
👉 https://wa.me/{CELULAR}
```
