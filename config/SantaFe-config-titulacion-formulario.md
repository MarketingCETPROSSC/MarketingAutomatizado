# SantaFe — configuración titulacion (formulario)

Usa [estandar-formulario.md](estandar-formulario.md). Aquí va solo lo propio de este grupo.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `SantaFe` / `titulacion` |
| Campaña de referencia | Sin campaña de formulario propia. Sale de [SantaFe-config-titulacion-asesor.md](SantaFe-config-titulacion-asesor.md) (`PAOLO-ANGEL-SANTA-FE-TODOS-2`, `120255538393910523`), como pide `reglas/aprobacion-y-gasto.md` |
| Creada | 2026-12-10 (Lima) |
| Por qué | Desde el 2026-12-10 solo se trabaja con formularios |

## Oferta
Referencial: va en el texto, pero no es motivo para bloquear, pausar ni cancelar.

| Dato | Valor |
|---|---|
| Qué se promociona | Titulación en 12 meses |
| Precio | Matrícula S/35 (antes S/80), pensión mensual S/65 (antes S/150) |
| Beneficio que obtiene | Título institucional, al cumplir los requisitos |
| Duración y modalidad | 12 meses, virtual y presencial |

## Revisar antes de usar
- El texto lleva el número de la marca impreso en los flyers de titulación (941 493 113).
- Termina con "¡Completa el formulario…!", porque el botón abre el formulario (regla 9).

## Excepciones al estándar
Segmentación (reemplaza la del estándar; la misma de la configuración de asesor, por regiones, de 22 a 65 años):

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

Ciudades: Ayacucho y Chiclayo. Regiones: Áncash, Apurímac, Arequipa, Cajamarca, Callao, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lima, Moquegua, Pasco, Puno y Tumbes.

## Título
```
¡𝗧𝗜𝗧Ú𝗟𝗔𝗧𝗘 𝗘𝗡 𝗦𝗢𝗟𝗢 𝟭𝟮 𝗠𝗘𝗦𝗘𝗦!
```

## Texto
```
🎓 ¡𝗧𝗜𝗧Ú𝗟𝗔𝗧𝗘 𝗘𝗡 𝗦𝗢𝗟𝗢 𝟭𝟮 𝗠𝗘𝗦𝗘𝗦!

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 Matrícula: Antes S/80, 𝐚𝐡𝐨𝐫𝐚 𝐒/𝟑𝟓.
🔴 Pensión mensual: Antes S/150, 𝐚𝐡𝐨𝐫𝐚 𝐒/𝟔𝟓.

✅ Enseñanza desde cero.
✅ Modalidad virtual y presencial.
✅ Docentes calificados.
✅ Horarios flexibles.
✅ Programas de alta demanda laboral.
✅ Obtén tu título institucional.

🚀 𝗦𝗔𝗡𝗧𝗔 𝗙𝗘, 𝗙𝗢𝗥𝗠𝗔𝗠𝗢𝗦 𝗣𝗘𝗥𝗦𝗢𝗡𝗔𝗦, 𝗖𝗢𝗡𝗦𝗧𝗥𝗨𝗜𝗠𝗢𝗦 𝗙𝗨𝗧𝗨𝗥𝗢𝗦.

📲 INFORMES Y MATRÍCULAS:
WhatsApp: 941 493 113
👉 https://wa.me/51941493113

📝 ¡Completa el formulario y aprovecha esta gran oportunidad!
```

## TikTok
Usa [estandar-tiktok-formulario.md](estandar-tiktok-formulario.md), con la misma oferta de arriba.

### Revisar antes de usar (TikTok)
- Textos escritos por Claude el 2026-12-21 a partir de esta configuración: confirmarlos en la primera campaña de TikTok.
- La segmentación de Meta no se puede copiar igual: TikTok no tiene radio alrededor de una ciudad ni edad mínima de 22. Se usa el departamento completo en lugar de Ayacucho (80 km) y Chiclayo (78 km, departamento de Lambayeque), y "18 o más" en lugar de 22 a 65 ("25 o más" dejaría fuera a las personas de 22 a 24).

### Excepciones al estándar TikTok
Segmentación: los mismos departamentos que en Meta.

```json
{
  "targeting_optimization_mode": "AUTOMATIC",
  "targeting_spec": {
    "location_ids": [
      "3947018", "3695753",
      "3699674", "3947421", "3947319", "3699087", "3946080", "3941583",
      "3939467", "3696417", "3938526", "3937485", "3695781", "3936451",
      "3934607", "3932834", "3931275", "3691146"
    ],
    "spc_audience_age": "OVER_EIGHTEEN"
  }
}
```

Ayacucho y Lambayeque (por Chiclayo); Áncash, Apurímac, Arequipa, Cajamarca, Callao, Cusco, Huancavelica, Huánuco, Ica, Junín, La Libertad, Lima, Moquegua, Pasco, Puno y Tumbes. IDs consultados en TikTok el 2026-12-21.

### Textos TikTok
Uno por línea, hasta 100 caracteres, sin emojis.

```
Titúlate en 12 meses en el CETPRO Los Ángeles de Santa Fe. Matrícula S/35. Completa el formulario.
Titulación en 12 meses, pensión de S/65, virtual y presencial. Santa Fe. Completa el formulario.
Obtén tu título institucional en 12 meses, cumpliendo los requisitos. Completa el formulario.
```
