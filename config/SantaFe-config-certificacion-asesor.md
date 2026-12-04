# SantaFe — configuración certificacion (asesor)

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `SantaFe` / `certificacion` |
| Campaña de referencia | `PAOLO-ANGEL-SANTA-FE-TODOS-3-CERTIFICATE` (`120255538492440523`) |
| Extraída de Meta | 2026-12-04 09:24 (Lima) |
| Resultado del 2026-12-03 | 9 conversaciones, S/22.11, **S/2.46** por conversación |
| Por qué se eligió | La más barata del grupo. Reemplaza a `PAOLO-INES-SANTA-FE-TODOS-3-CERTIFICATE`, que ese día costó S/8.70 |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Certificación (formación continua) |
| Precio | Matrícula S/35 (antes S/80), pensión mensual S/55 (antes S/130) |
| Beneficio que obtiene | Certificado "con respaldo del Ministerio de Educación" (texto del anuncio) |
| Duración y modalidad | Virtual y presencial. La duración no figura |

## Revisar antes de usar
- Optimiza para **compras por mensaje** (`MESSAGING_PURCHASE_CONVERSION`), no para conversaciones. Ese día también fue lo mejor del grupo, pero conviene confirmar que se quiere así.
- Se cambió "completa el formulario" por "escríbenos por WhatsApp", porque el botón abre WhatsApp (regla 9).
- "Respaldo del Ministerio de Educación": se valida con la autorización de la ficha de la marca.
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
| optimization_goal | `MESSAGING_PURCHASE_CONVERSION` |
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
  "geo_locations": {"countries": ["PE"], "location_types": ["home", "recent"]},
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
🎓 ¡𝗖𝗘𝗥𝗧𝗜𝗙Í𝗖𝗔𝗧𝗘 𝗖𝗢𝗡 𝗥𝗘𝗦𝗣𝗔𝗟𝗗𝗢 𝗗𝗘𝗟 𝗠𝗜𝗡𝗜𝗦𝗧𝗘𝗥𝗜𝗢 𝗗𝗘 𝗘𝗗𝗨𝗖𝗔𝗖𝗜Ó𝗡!
```

### Texto
```
🎓 ¡𝗖𝗘𝗥𝗧𝗜𝗙Í𝗖𝗔𝗧𝗘 𝗖𝗢𝗡 𝗥𝗘𝗦𝗣𝗔𝗟𝗗𝗢 𝗗𝗘𝗟 𝗠𝗜𝗡𝗜𝗦𝗧𝗘𝗥𝗜𝗢 𝗗𝗘 𝗘𝗗𝗨𝗖𝗔𝗖𝗜Ó𝗡!

🔥 ¡𝗚𝗥𝗔𝗡 𝗣𝗥𝗢𝗠𝗢𝗖𝗜Ó𝗡 𝗘𝗦𝗣𝗘𝗖𝗜𝗔𝗟!

✅ 𝗠𝗮𝘁𝗿í𝗰𝘂𝗹𝗮: antes S/80, ahora 𝗦/𝟯𝟱.
✅ 𝗣𝗲𝗻𝘀𝗶ó𝗻 𝗺𝗲𝗻𝘀𝘂𝗮𝗹: antes S/130, ahora 𝗦/𝟱𝟱.
✅ Modalidad 𝘃𝗶𝗿𝘁𝘂𝗮𝗹 𝘆 𝗽𝗿𝗲𝘀𝗲𝗻𝗰𝗶𝗮𝗹.
✅ Aprende desde cero.
✅ Amplía tus oportunidades laborales.

📲 ¡𝗘𝗦𝗖𝗥Í𝗕𝗘𝗡𝗢𝗦 𝗣𝗢𝗥 𝗪𝗛𝗔𝗧𝗦𝗔𝗣𝗣 y aprovecha esta gran oportunidad!

🚀 𝗦𝗔𝗡𝗧𝗔 𝗙𝗘, 𝗙𝗢𝗥𝗠𝗔𝗠𝗢𝗦 𝗣𝗘𝗥𝗦𝗢𝗡𝗔𝗦, 𝗖𝗢𝗡𝗦𝗧𝗥𝗨𝗜𝗠𝗢𝗦 𝗙𝗨𝗧𝗨𝗥𝗢𝗦.

📲 Solicita información e inscríbete aquí:
👉 https://wa.me/{CELULAR}
```
