# Stpol — configuración regional

Alternativa del grupo `general` con público por regiones.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Stpol` / `general` |
| Campaña de referencia | `PAOLO-CARLOS-STPOL-TODOS-2` (`120255523545690523`) |
| Extraída de Meta | 2026-12-03 10:51 (Lima) |
| Resultado al extraer | 34 conversaciones, S/19.31, S/0.57 por conversación (iniciada el 2026-12-02 16:50) |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
| Dato | Valor |
|---|---|
| Qué se promociona | Cursos de alta demanda laboral |
| Precio | Matrícula S/30 (antes S/80), pensión mensual S/45 (antes S/120) |
| Beneficio que obtiene | Aprende desde cero, horarios flexibles, docentes calificados. Documento que recibe: POR CONFIRMAR |
| Modalidad | Virtual y presencial |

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

Segmentación (Advantage+ va dentro; no enviar además el parámetro `advantage_audience`). No se ha probado creándola desde aquí.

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
  "targeting_automation": {
    "advantage_audience": 1,
    "individual_setting": {"geo": 1}
  }
}
```

Ciudades: Ayacucho y Chiclayo. Regiones: Áncash, Apurímac, Arequipa, Cajamarca, Callao, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lima, Moquegua, Pasco, Puno y Tumbes.

## Anuncios
4 anuncios, uno por pieza. La campaña de referencia tiene 1.

| Campo | Valor |
|---|---|
| link | `https://api.whatsapp.com/send` |
| call_to_action | `WHATSAPP_MESSAGE`, `app_destination: WHATSAPP` |
| Mejoras Advantage+ del anuncio | La referencia tiene varias activadas; desde aquí solo se pueden desactivar, no activar |
| status | `paused` |

### Título
```
¡Estudia con solo S/45 al mes!
```

### Texto
`{CELULAR}` se reemplaza por el celular del asesor, con 51 y sin espacios.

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
