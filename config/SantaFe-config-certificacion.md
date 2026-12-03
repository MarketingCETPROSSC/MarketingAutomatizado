# SantaFe — configuración certificacion

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `SantaFe` / `certificacion` |
| Campaña de referencia | `PAOLO-INES-SANTA-FE-TODOS-3-CERTIFICATE` (`120255538768600523`) |
| Extraída de Meta | 2026-12-03 12:21 (Lima) |
| Resultado al extraer | 0 conversaciones, S/1.74 (iniciada el 2026-12-03 11:00; muy pocos datos) |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Certificación (formación continua) |
| Precio | Matrícula S/35 (antes S/80), pensión mensual S/55 (antes S/130; en otras campañas, S/150) |
| Beneficio que obtiene | Certificado "con respaldo del Ministerio de Educación" (texto del anuncio; POR CONFIRMAR) |
| Duración y modalidad | Virtual y presencial. La duración no figura |

## Revisar antes de usar
- El texto pide "completa el formulario", pero el botón abre WhatsApp.
- El enlace final del original está vacío: se puso el del asesor.
- Confirmar "respaldo del Ministerio de Educación".
- Precio anterior: S/130 aquí y S/150 en otras campañas.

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
  "age_min": 22,
  "age_max": 65,
  "geo_locations": {
    "cities": [
      {"key": "1684492", "radius": 80, "distance_unit": "kilometer"},
      {"key": "1687693", "radius": 78, "distance_unit": "kilometer"}
    ],
    "regions": [
      {"key": "2758"}, {"key": "2759"}, {"key": "2760"}, {"key": "2762"},
      {"key": "2763"}, {"key": "2764"}, {"key": "2765"}, {"key": "2766"},
      {"key": "2767"}, {"key": "2768"}, {"key": "2769"}, {"key": "2771"},
      {"key": "2774"}, {"key": "2775"}, {"key": "2777"}, {"key": "2780"}
    ],
    "location_types": ["frequently_in", "home", "recent"]
  },
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"geo": 1}}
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

Ciudades: Ayacucho y Chiclayo. Regiones: Áncash, Apurímac, Arequipa, Cajamarca, Callao, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lima, Moquegua, Pasco, Puno y Tumbes.

### Título
```
¡𝗖𝗘𝗥𝗧𝗜𝗙Í𝗖𝗔𝗧𝗘 𝗖𝗢𝗡 𝗥𝗘𝗦𝗣𝗔𝗟𝗗𝗢 𝗗𝗘𝗟 𝗠𝗜𝗡𝗜𝗦𝗧𝗘𝗥𝗜𝗢 𝗗𝗘 𝗘𝗗𝗨𝗖𝗔𝗖𝗜Ó𝗡!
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

📝 ¡𝗖𝗢𝗠𝗣𝗟𝗘𝗧𝗔 𝗘𝗟 𝗙𝗢𝗥𝗠𝗨𝗟𝗔𝗥𝗜𝗢 y aprovecha esta gran oportunidad!

🚀 𝗦𝗔𝗡𝗧𝗔 𝗙𝗘, 𝗙𝗢𝗥𝗠𝗔𝗠𝗢𝗦 𝗣𝗘𝗥𝗦𝗢𝗡𝗔𝗦, 𝗖𝗢𝗡𝗦𝗧𝗥𝗨𝗜𝗠𝗢𝗦 𝗙𝗨𝗧𝗨𝗥𝗢𝗦.

📲 Solicita información e inscríbete aquí:
👉 https://wa.me/{CELULAR}
```
