# Índice de configuraciones

## Cómo usarlo
- Escribe `ACTIVA` en la columna **Estado** de la configuración que se debe usar. Las demás quedan como `INACTIVA`.
- Solo una `ACTIVA` por **marca y grupo**. Si un grupo no tiene ninguna, o tiene más de una, no se crean campañas de ese grupo.
- Una configuración incompleta no se usa, aunque diga `ACTIVA`.
- `ACTIVA` solo elige la configuración. No activa campañas en Meta ni autoriza gasto.
- Cada grupo activo crea una campaña por cada asesor `ACTIVO` de ese grupo.
- Las configuraciones de formulario usan el formulario `ACTIVO` del grupo, registrado en la ficha de la marca.
- Cada archivo se llama `NombreMarca-config-grupo-tipo.md` y sigue `plantillas/config-campana.md`. Al crear uno nuevo, agrégalo aquí.
- Tipo `asesor`: la persona escribe al WhatsApp del asesor. Tipo `formulario`: la persona completa un formulario de Meta. Si hay más de una variante del mismo tipo, se agrega al final, por ejemplo `Stpol-config-general-asesor-regional.md`.
- Cualquier marca puede tener grupos nuevos. El nombre del grupo es el mismo en Drive, en los asesores y en este índice. `general` (todo el catálogo) es un grupo propio; no significa "todos los grupos".

## Stpol
Asesores: [marcas/stpol.md](../marcas/stpol.md)

| Estado | Grupo | Tipo | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | convalidacion | formulario | [Stpol-config-convalidacion-formulario.md](Stpol-config-convalidacion-formulario.md) | `YANI-FORMULARIO-STPOL-CONVALIDACIONES-EDUCACION` | Todo el Perú |
| INACTIVA | presencial | formulario | [Stpol-config-presencial-formulario.md](Stpol-config-presencial-formulario.md) | `YANI-FORMULARIO-STPOL-PRESENCIAL-AYACUCHO` | Ayacucho |

Grupos sin configuración: `general`.

## SantaFe
Asesores: [marcas/santa-fe.md](../marcas/santa-fe.md)

| Estado | Grupo | Tipo | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | titulacion | asesor | [SantaFe-config-titulacion-asesor.md](SantaFe-config-titulacion-asesor.md) | `PAOLO-INES-SANTA-FE-TODOS-1` | Todo el Perú, 18 a 65 años |
| INACTIVA | certificacion | asesor | [SantaFe-config-certificacion-asesor.md](SantaFe-config-certificacion-asesor.md) | `PAOLO-INES-SANTA-FE-TODOS-3-CERTIFICATE` | Regiones seleccionadas, 22 a 65 años |

Grupos sin configuración: `convalidacion`.

## Cintdel
Asesores: [marcas/cintdel.md](../marcas/cintdel.md)

| Estado | Grupo | Tipo | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | general | formulario | [Cintdel-config-general-formulario.md](Cintdel-config-general-formulario.md) | `YANI-FORMULARIO-CINTDEL` | Todo el Perú |
