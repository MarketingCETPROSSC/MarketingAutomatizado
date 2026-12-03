# Índice de configuraciones

## Cómo usarlo
- Escribe `ACTIVA` en la columna **Estado** de la configuración que se debe usar. Las demás quedan como `INACTIVA`.
- Solo una `ACTIVA` por **marca y grupo**. Si un grupo no tiene ninguna, o tiene más de una, no se crean campañas de ese grupo.
- Una configuración incompleta no se usa, aunque diga `ACTIVA`.
- `ACTIVA` solo elige la configuración. No activa campañas en Meta ni autoriza gasto.
- Cada grupo activo crea una campaña por cada asesor `ACTIVO` de ese grupo.
- Cada archivo se llama `NombreMarca-config-nombreDeConfiguracion.md` y sigue `plantillas/config-campana.md`. Al crear uno nuevo, agrégalo aquí.
- Cualquier marca puede tener grupos nuevos. El nombre del grupo es el mismo en Drive, en los asesores y en este índice. `general` (todo el catálogo) es un grupo propio; no significa "todos los grupos".

## Stpol
Asesores: [marcas/stpol.md](../marcas/stpol.md)

| Estado | Grupo | Configuración | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | general | general | [Stpol-config-general.md](Stpol-config-general.md) | `PAOLO-CARLOS-STPOL-TODOS-1` | Cursos, todo el Perú, 18 a 65 años |
| INACTIVA | general | regional | [Stpol-config-regional.md](Stpol-config-regional.md) | `PAOLO-CARLOS-STPOL-TODOS-2` | Cursos, regiones seleccionadas, 22 a 65 años |

Grupos sin configuración: `presencial`, `convalidacion`.

## SantaFe
Asesores: [marcas/santa-fe.md](../marcas/santa-fe.md)

| Estado | Grupo | Configuración | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | titulacion | titulacion | [SantaFe-config-titulacion.md](SantaFe-config-titulacion.md) | por elegir | Incompleta |

Grupos sin configuración: `certificacion`, `convalidacion`.

## Cintdel
Asesores: [marcas/cintdel.md](../marcas/cintdel.md)

| Estado | Grupo | Configuración | Archivo | Campaña de referencia | Para qué |
|---|---|---|---|---|---|
| INACTIVA | general | general | [Cintdel-config-general.md](Cintdel-config-general.md) | por elegir | Incompleta |
