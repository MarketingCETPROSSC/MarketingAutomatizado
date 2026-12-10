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
