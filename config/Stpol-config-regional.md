# Stpol — configuración regional

## Estructura
1 campaña por asesor → 1 conjunto de anuncios → 4 anuncios (las 4 piezas más recientes de la marca, flyers y videos juntos, por fecha de modificación del archivo).

## Nombres
- Campaña: `Stpol-NombreAsesor-AAAAMMDD` (ejemplo: `Stpol-Carlos-20261203`)
- Conjunto: `<campaña> - CJ1`
- Anuncios: `<campaña> - AD01` … `AD04`
- Si el mismo asesor necesita otra campaña el mismo día, agregar `-2`, `-3`.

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
| daily_budget | `3000` (S/30 al día por asesor) |
| optimization_goal | `CONVERSATIONS` |
| billing_event | `IMPRESSIONS` |
| Puja | menor costo sin límite (`LOWEST_COST_WITHOUT_CAP`) |
| destination_type | `WHATSAPP` |
| page_id | `498748840211226` |
| whatsapp_phone_number | celular del asesor en `marcas/stpol.md` |
| targeting | ver abajo |
| advantage_audience | `true` (la ubicación se envía como sugerencia: `individual_setting: {"geo": 1}`) |
| Fecha de fin | sin fecha: gasta hasta que se pause |
| status | `paused` |

## Segmentación
Copiada de campañas `PAOLO-*-STPOL-TODOS` consultadas el 2026-12-03. No se ha probado creándola desde aquí.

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
  }
}
```

Ciudades: Ayacucho y Chiclayo. Regiones: Áncash, Apurímac, Arequipa, Cajamarca, Callao, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lima, Moquegua, Pasco, Puno y Tumbes.

Con `advantage_audience: true`, Meta solo admite `age_min` entre 18 y 25 y fija `age_max` en 65.

## Anuncio
| Campo | Valor |
|---|---|
| Formato | imagen única o video, enlace `https://api.whatsapp.com/send` |
| call_to_action | `WHATSAPP_MESSAGE`, `app_destination: WHATSAPP` |
| Texto | según `plantillas/textos-anuncio.md` |
| status | `paused` |
