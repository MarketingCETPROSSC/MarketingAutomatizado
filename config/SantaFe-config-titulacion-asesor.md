# SantaFe — configuración titulacion (asesor)

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `SantaFe` / `titulacion` |
| Campaña de referencia | `PAOLO-INES-SANTA-FE-TODOS-1` (`120255538596610523`) |
| Extraída de Meta | 2026-12-03 12:21 (Lima) |
| Resultado al extraer | 2 conversaciones, S/1.66, S/0.83 por conversación (iniciada el 2026-12-03 10:49; muy pocos datos) |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Titulación en 12 meses |
| Precio | Matrícula S/35 (antes S/80), pensión mensual S/65 (antes S/150) |
| Beneficio que obtiene | Título institucional, al cumplir los requisitos |
| Duración y modalidad | 12 meses, virtual y presencial |

## Revisar antes de usar
- `~~S/80~~` y `~~S/150~~` se ven probablemente con las rayitas en Facebook.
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
🎓 ¡𝗧𝗜𝗧Ú𝗟𝗔𝗧𝗘 𝗘𝗡 𝗦𝗢𝗟𝗢 𝟭𝟮 𝗠𝗘𝗦𝗘𝗦!
```

### Texto
```
🎓 ¡𝗧𝗜𝗧Ú𝗟𝗔𝗧𝗘 𝗘𝗡 𝗦𝗢𝗟𝗢 𝟭𝟮 𝗠𝗘𝗦𝗘𝗦!

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 Matrícula: Antes ~~S/80~~, 𝐚𝐡𝐨𝐫𝐚 𝐒/𝟑𝟓.
🔴 Pensión mensual: Antes ~~S/150~~, 𝐚𝐡𝐨𝐫𝐚 𝐒/𝟔𝟓.

✅ Enseñanza desde cero.
✅ Modalidad virtual y presencial.
✅ Docentes calificados.
✅ Horarios flexibles.
✅ Programas de alta demanda laboral.
✅ Obtén tu título institucional.

🚀 𝗦𝗔𝗡𝗧𝗔 𝗙𝗘, 𝗙𝗢𝗥𝗠𝗔𝗠𝗢𝗦 𝗣𝗘𝗥𝗦𝗢𝗡𝗔𝗦, 𝗖𝗢𝗡𝗦𝗧𝗥𝗨𝗜𝗠𝗢𝗦 𝗙𝗨𝗧𝗨𝗥𝗢𝗦.

📲 Solicita información e inscríbete aquí:
👉 https://wa.me/{CELULAR}
```
