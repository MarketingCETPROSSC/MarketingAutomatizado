# Índice de configuraciones

## Cómo usarlo
- Escribe `ACTIVA` en la columna **Estado** de la configuración que se debe usar. Las demás quedan como `INACTIVA`.
- Solo una `ACTIVA` por **marca y grupo**. Si un grupo no tiene ninguna, o tiene más de una, no se crean campañas de ese grupo.
- Una configuración incompleta no se usa, aunque diga `ACTIVA`.
- `ACTIVA` solo elige la configuración. No activa campañas en Meta ni autoriza gasto.
- Si la configuración `ACTIVA` es `asesor`, se crea una campaña por cada asesor `ACTIVO` del grupo. Si es `formulario`, una sola campaña por formulario.
- Las configuraciones de formulario usan el formulario `ACTIVO` del grupo, registrado en la ficha de la marca.
- Cada archivo se llama `NombreMarca-config-grupo-tipo.md` y sigue `plantillas/config-campana.md`. Al crear uno nuevo, agrégalo aquí.
- Lo que se repite está en [estandar-asesor.md](estandar-asesor.md) y [estandar-formulario.md](estandar-formulario.md). Cada configuración solo lleva su oferta, título, texto y sus excepciones.
- Tipo `asesor`: la persona escribe al WhatsApp del asesor. Tipo `formulario`: la persona completa un formulario de Meta. Si hay más de una variante del mismo tipo, se agrega al final, por ejemplo `Stpol-config-general-asesor-regional.md`.
- Cualquier marca puede tener grupos nuevos. El nombre del grupo es el mismo en Drive, en los asesores y en este índice. `general` (todo el catálogo) es un grupo propio; no significa "todos los grupos".

Referencias elegidas con los resultados del 2026-12-03.

Desde el 2026-12-10 solo se trabaja con formularios: las configuraciones de asesor (WhatsApp) quedan `INACTIVA` y no se crean ni activan campañas de WhatsApp (decisión de la persona usuaria).

## Stpol
Asesores: [marcas/stpol.md](../marcas/stpol.md)

| Estado | Grupo | Tipo | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | general | asesor | [Stpol-config-general-asesor.md](Stpol-config-general-asesor.md) | `PAOLO-MILAGROS-STPOL-TODOS-02` | Todo el Perú, 18 a 65 años. S/0.53 por conversación |
| ACTIVA | general | formulario | [Stpol-config-general-formulario.md](Stpol-config-general-formulario.md) | `YANI-FORMULARIO-STPOL-TODOS` | Todo el Perú, 18 a 65 años. Formulario SYSTEM STPOL VIRTUAL. Creada el 2026-12-10 |
| ACTIVA | convalidacion | formulario | [Stpol-config-convalidacion-formulario.md](Stpol-config-convalidacion-formulario.md) | `YANI-FORMULARIO-STPOL-CONVALIDACIONES-EDUCACION` | Todo el Perú. S/6.18 por formulario (poco eficiente). Formulario SYSTEM STPOL CONVALIDACION EDUCACION. Su carpeta de Drive tiene 1 pieza (2026-12-14). Primera campaña del sistema: `Stpol-Formulario-20261217-convalidacion-01` |
| ACTIVA | presencial | formulario | [Stpol-config-presencial-formulario.md](Stpol-config-presencial-formulario.md) | `YANI-FORMULARIO-STPOL-PRESENCIAL-AYACUCHO` | Ayacucho. S/2.83 por formulario. Probada el 2026-12-07 |

## SantaFe
Asesores: [marcas/santa-fe.md](../marcas/santa-fe.md)

| Estado | Grupo | Tipo | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | titulacion | asesor | [SantaFe-config-titulacion-asesor.md](SantaFe-config-titulacion-asesor.md) | `PAOLO-ANGEL-SANTA-FE-TODOS-2` | Regiones seleccionadas, 22 a 65 años. S/1.15 por conversación |
| INACTIVA | certificacion | asesor | [SantaFe-config-certificacion-asesor.md](SantaFe-config-certificacion-asesor.md) | `PAOLO-ANGEL-SANTA-FE-TODOS-3-CERTIFICATE` | Todo el Perú, 18 a 65 años. S/2.46 por conversación |
| ACTIVA | titulacion | formulario | [SantaFe-config-titulacion-formulario.md](SantaFe-config-titulacion-formulario.md) | Sale de la configuración de asesor de titulación | Regiones seleccionadas, 22 a 65 años. Creada el 2026-12-10 |
| ACTIVA | certificacion | formulario | [SantaFe-config-certificacion-formulario.md](SantaFe-config-certificacion-formulario.md) | Sale de la configuración de asesor de certificación | Todo el Perú, 18 a 65 años. Creada el 2026-12-10 |
| ACTIVA | convalidacion | formulario | [SantaFe-config-convalidacion-formulario.md](SantaFe-config-convalidacion-formulario.md) | `YANI-FORMULARIO-SANTA FE-CONVALIDACIONES - TITULACIONES` | Todo el Perú. S/2.85 por formulario. Formulario SYSTEM SANTA FE CONVALIDACION TITULACION. Activa desde el 2026-12-14 |

## Cintdel
Asesores: [marcas/cintdel.md](../marcas/cintdel.md)

| Estado | Grupo | Tipo | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | general | asesor | [Cintdel-config-general-asesor.md](Cintdel-config-general-asesor.md) | `YANI-SUSAN-CINTDEL-TODOS` | Todo el Perú. S/3.90 por conversación |
| ACTIVA | general | formulario | [Cintdel-config-general-formulario.md](Cintdel-config-general-formulario.md) | `YANI-FORMULARIO-CINTDEL` | Todo el Perú. S/2.82 por formulario |
