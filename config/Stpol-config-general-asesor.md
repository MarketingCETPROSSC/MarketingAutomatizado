# Stpol — configuración general (asesor)

Usa [estandar-asesor.md](estandar-asesor.md). Aquí va solo lo propio de este grupo.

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
Referencial: va en el texto, pero no es motivo para bloquear, pausar ni cancelar.

| Dato | Valor |
|---|---|
| Qué se promociona | Cursos de alta demanda laboral |
| Precio | Matrícula S/30 (antes S/80), pensión mensual S/45 (antes S/120) |
| Beneficio que obtiene | Aprende desde cero, horarios flexibles, docentes calificados. Documento que recibe: POR CONFIRMAR |
| Duración y modalidad | Virtual y presencial |

## Revisar antes de usar
- El original escribía `~~S/80~~` y `~~S/120~~`, que en Facebook se ven con las rayitas: se quitaron (aprobado el 2026-12-04).
- El título original parecía un saludo de chat; se cambió por el que usan las demás campañas del grupo (aprobado el 2026-12-04).
- El original lleva un enlace `w.app`: se reemplazó por el del asesor.

## Excepciones al estándar
Segmentación (reemplaza la del estándar; agrega `frequently_in`):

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
¡Estudia con solo S/45 al mes!
```

## Texto
```
🎓 ¡𝗘𝗦𝗧𝗨𝗗𝗜𝗔 𝗖𝗢𝗡 𝗦𝗢𝗟𝗢 𝗦/𝟰𝟱 𝗔𝗟 𝗠𝗘𝗦!

🔥 ¡Aprovecha nuestra PROMOCIÓN ESPECIAL!

🔴 Matrícula: Antes S/80, ahora S/30.
🔴 Pensión mensual: Antes S/120, ahora S/45.

✅ Aprende desde cero.
✅ Modalidad virtual y presencial.
✅ Docentes calificados.
✅ Horarios flexibles.
✅ Cursos con alta demanda laboral.

🚀 ¡Prepárate para tu futuro profesional con STPOL!

📲 Solicita información e inscríbete aquí:
👉 https://wa.me/{CELULAR}
```
