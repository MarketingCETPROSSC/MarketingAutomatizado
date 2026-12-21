# NombreMarca

Estructura estándar de la ficha de una marca. Solo datos necesarios para publicar. Mantener las mismas secciones y en el mismo orden. Lo que falte se marca `POR COMPLETAR`. Precios, beneficios y textos van en la configuración de cada campaña, no aquí.

## 1. Identidad en anuncios
| Dato | Valor |
|---|---|
| Código de marca (para nombres) | |
| Nombre que se usa en anuncios | |
| Lema | |
| Autorización que se puede mencionar | |

## 2. Números de la marca (impresos en las piezas)
Se imprimen en las piezas y van en el texto de las campañas de formulario. En las campañas de asesor, el botón usa el celular del asesor; si coincide con el de la marca, es correcto.

| Número | En qué piezas aparece |
|---|---|
| | |

## 3. Asesores de venta
Cada asesor `ACTIVO` recibe una campaña por cada grupo suyo con configuración `ACTIVA`. Su celular es el destino del botón y del enlace `https://wa.me/CELULAR` del texto.

- Estado: `ACTIVO`, `INACTIVO`, `POR CONFIRMAR` (solo `ACTIVO` se usa).
- Grupos: uno o varios, separados por coma, escritos igual que la subcarpeta de Drive.
- Asesor: nombre corto que va en el nombre de la campaña, sin espacios ni tildes.
- Celular: con 51 y sin espacios.

| Asesor | Nombre completo | Celular | Grupos | Estado | Observación |
|---|---|---|---|---|---|
| | | | | POR CONFIRMAR | |

## 4. Formularios
Segunda forma de contacto, para configuraciones de formulario. Cada grupo con campaña de formulario necesita un formulario `ACTIVO`. El enlace no cambia y de él sale el ID.

- Estado: `ACTIVO`, `INACTIVO`, `POR CONFIRMAR` (solo `ACTIVO` se usa).
- Grupos: uno o varios, separados por coma, escritos igual que la subcarpeta de Drive.
- Un mismo formulario puede servir a varias marcas. Para cambiarlo en un grupo: agregar una fila con el nuevo como `ACTIVO` y quitar ese grupo de la fila anterior. Solo un formulario `ACTIVO` por grupo.

| Formulario | Enlace | ID | Grupos | Estado |
|---|---|---|---|---|
| | | | | POR CONFIRMAR |

### Formularios de TikTok
Formularios instantáneos de la cuenta de TikTok (`CLAUDE.md`). Son distintos de los de Meta. Mismas reglas: solo `ACTIVO` se usa, uno por grupo. El ID es el `page_id` de TikTok.

| Formulario | ID | Grupos | Estado |
|---|---|---|---|
| | | | POR CONFIRMAR |

## 5. Cursos
Estado: `VIGENTE`, `POR VERIFICAR` o `NO DISPONIBLE`. Los precios y beneficios van en la configuración de cada campaña.

| Curso | Grupo | Estado |
|---|---|---|
| | | POR VERIFICAR |

## 6. Carpeta de piezas en Drive
Cada subcarpeta es un grupo y se llama igual que el grupo. Para un grupo nuevo basta crear su subcarpeta; no hay que editar esta tabla. De cada grupo se usan solo los archivos directos.

| Dato | Valor |
|---|---|
| Carpeta de la marca (ID) |  |
| Grupos bloqueados | ninguno |

## 7. No decir
-

## 8. Pendientes
- [ ]
