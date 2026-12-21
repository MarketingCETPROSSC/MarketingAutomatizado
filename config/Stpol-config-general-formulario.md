# Stpol — configuración general (formulario)

Usa [estandar-formulario.md](estandar-formulario.md). Aquí va solo lo propio de este grupo.

## Origen
| Dato | Valor |
|---|---|
| Marca y grupo | `Stpol` / `general` |
| Campaña de referencia | `YANI-FORMULARIO-STPOL-TODOS` (`120255523791100523`), formulario SYSTEM STPOL VIRTUAL (`1390534456347484`) |
| Extraída de Meta | 2026-12-10 (Lima) |
| Resultado | No medido al crear esta configuración |
| Por qué se eligió | Es la campaña de formulario de todo el catálogo, indicada por la persona usuaria el 2026-12-10 |

Este archivo es una copia fija: si la campaña de referencia cambia en Meta, este archivo no cambia solo.

## Oferta
Referencial: va en el texto, pero no es motivo para bloquear, pausar ni cancelar.

| Dato | Valor |
|---|---|
| Qué se promociona | Cursos de formación laboral de alta demanda |
| Precio | Matrícula S/30 (antes S/80), pensión mensual S/45 (antes S/120) |
| Beneficio que obtiene | Aprende desde cero, horarios flexibles, docentes calificados. Documento que recibe: POR CONFIRMAR |
| Duración y modalidad | Virtual y presencial |

## Revisar antes de usar
- El original decía "SPOL": se corrigió a STPOL (regla 10).
- El original lleva un enlace `w.app`: se reemplazó por el número de la marca (987 289 910).
- Se agregó al final "¡Completa el formulario…!", porque el botón abre el formulario (regla 9).

## Excepciones al estándar
Segmentación (reemplaza la del estándar; agrega `frequently_in`, como la configuración de asesor de este grupo):

```json
{
  "age_min": 18,
  "age_max": 65,
  "geo_locations": {"countries": ["PE"], "location_types": ["frequently_in", "home", "recent"]},
  "targeting_automation": {"advantage_audience": 1, "individual_setting": {"age": 1, "gender": 1}}
}
```

## Título
```
🎓 ¡𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗖𝗢𝗡 𝗦𝗢𝗟𝗢 𝗦/𝟰𝟱 𝗔𝗟 𝗠𝗘𝗦!
```

## Texto
```
🎓 ¡𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗖𝗢𝗡 𝗦𝗢𝗟𝗢 𝗦/𝟰𝟱 𝗔𝗟 𝗠𝗘𝗦!

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 Matrícula: Antes S/80, 𝐚𝐡𝐨𝐫𝐚 𝐒/𝟑𝟎.
🔴 Pensión mensual: Antes S/120, 𝐚𝐡𝐨𝐫𝐚 𝐒/𝟒𝟓.

✅ Aprende desde cero.
✅ Modalidad virtual y presencial.
✅ Docentes calificados.
✅ Horarios flexibles.
✅ Cursos con alta demanda laboral.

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
- La campaña de TikTok que ya funcionaba (`STPOL GENERAL - 01`, `1884862870516785`) llevaba "¡Estudia en STPOL Virtual! Pensión S/45. Solicita información y conoce nuestras promociones." y, al 2026-12-21, tenía 94 formularios a S/1.42.

### Excepciones al estándar TikTok
Ninguna.

### Textos TikTok
Uno por línea, hasta 100 caracteres, sin emojis.

```
Estudia en STPOL con matrícula de S/30 y pensión de solo S/45 al mes. Completa el formulario.
Cursos de alta demanda laboral, virtual y presencial, en STPOL. Completa el formulario.
Aprende desde cero con docentes calificados y horarios flexibles en STPOL. Completa el formulario.
```
