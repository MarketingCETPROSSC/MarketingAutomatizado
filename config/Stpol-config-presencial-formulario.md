# Stpol — configuración presencial (formulario)

Usa [estandar-formulario.md](estandar-formulario.md). Aquí va solo lo propio de este grupo.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Stpol` / `presencial` |
| Campaña de referencia | `YANI-FORMULARIO-STPOL-PRESENCIAL-AYACUCHO` (`120255537628440523`) |
| Extraída de Meta | 2026-12-03 12:21 (Lima) |
| Resultado del 2026-12-03 | 11 formularios, S/31.10, **S/2.83** por formulario |
| Por qué se eligió | Es la única campaña del grupo. Se conserva |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
Referencial: va en el texto, pero no es motivo para bloquear, pausar ni cancelar.

| Dato | Valor |
|---|---|
| Qué se promociona | Cursos presenciales en Ayacucho |
| Precio | Pago único de S/80 por todo el curso |
| Beneficio que obtiene | Aprende desde cero, horarios flexibles. Documento que recibe: POR CONFIRMAR |
| Duración y modalidad | 4 meses, 100% presencial, sede Ayacucho |

## Revisar antes de usar
- El texto lleva el número de la marca para este grupo (987 289 910).
- Se agregó al final "¡Completa el formulario…!", porque el botón abre el formulario (regla 9).

## Excepciones al estándar
Segmentación (reemplaza la del estándar). Solo la región Ayacucho: la ubicación no se amplía, porque las clases son presenciales en la sede de Ayacucho (decisión del 2026-12-07; por ahora solo Stpol tiene grupo presencial):

```json
{
  "age_min": 18,
  "age_max": 65,
  "geo_locations": {"regions": [{"key": "2761"}], "location_types": ["home", "recent"]},
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"age": 1, "gender": 1}}
}
```

## Título
```
🎓 ¡𝗔𝗬𝗔𝗖𝗨𝗖𝗛𝗢, 𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗣𝗢𝗥 𝗦𝗢𝗟𝗢 𝗦/𝟴𝟬!
```

## Texto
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

🚀 𝗦𝗧𝗣𝗢𝗟, 𝗧𝗨 𝗣𝗥𝗜𝗠𝗘𝗥 𝗣𝗔𝗦𝗢 𝗔 𝗟𝗔 𝗦𝗨𝗣𝗘𝗥𝗔𝗖𝗜Ó𝗡.

📲 INFORMES Y MATRÍCULAS:
WhatsApp: 987 289 910
👉 https://wa.me/51987289910

📝 ¡Completa el formulario y aprovecha esta gran oportunidad!
```

## TikTok
Usa [estandar-tiktok-formulario.md](estandar-tiktok-formulario.md), con la misma oferta de arriba.

### Revisar antes de usar (TikTok)
- Textos escritos por Claude el 2026-12-21 a partir de esta configuración: confirmarlos en la primera campaña de TikTok.

### Excepciones al estándar TikTok
Segmentación: solo el departamento de Ayacucho, como en Meta (las clases son presenciales en la sede).

```json
{
  "targeting_optimization_mode": "AUTOMATIC",
  "targeting_spec": {"location_ids": ["3947018"], "spc_audience_age": "OVER_EIGHTEEN"}
}
```

### Textos TikTok
Uno por línea, hasta 100 caracteres, sin emojis.

```
Ayacucho: estudia en STPOL con un pago único de S/80 por todo el curso. Completa el formulario.
Cursos 100% presenciales de 4 meses en la sede Ayacucho de STPOL. Completa el formulario.
Aprende desde cero en Ayacucho, con horarios flexibles. STPOL. Completa el formulario.
```
