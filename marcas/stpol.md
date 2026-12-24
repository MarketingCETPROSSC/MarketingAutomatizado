# Stpol

## 1. Identidad en anuncios
| Dato | Valor |
|---|---|
| Código de marca (para nombres) | `Stpol` |
| Nombre que se usa en anuncios | STPOL Instituto Técnico Empresarial (`POR CONFIRMAR`: una pieza dice "Centro Técnico Empresarial" y dos flyers del 2026-12-03 dicen "Instituto Superior Empresarial", uno con el lema "El primer paso a tu superación") |
| Lema | Tu primer paso a la superación |
| Autorización que se puede mencionar | "Convenio con la UGEL Huamanga"; "Certificado visado por la UGEL Huamanga" y "Certificado para ascensos laborales" / "Válido para concursos y ascensos laborales" (`convalidacion`); logo del Ministerio de Educación en las piezas. Tomado de flyers y anuncios publicados al 2026-12-03. No usar en textos el convenio con "Los Ángeles de Santa Fe Instituto Superior N.° 0650-2002" que muestra un flyer: no coincide con la R.D.R. de SantaFe |

## 2. Números de la marca (impresos en las piezas)
Se imprimen en las piezas y van en el texto de las campañas de formulario. En las campañas de asesor, el botón usa el celular del asesor; si coincide con el de la marca, es correcto.

| Número | En qué piezas aparece |
|---|---|
| 51987289910 | Stpol (cursos y presencial). Es también el celular de Alex |
| 51976344774 | Certificaciones, convalidaciones y UGEL (número compartido por las marcas) |

## 3. Asesores de venta
Cada asesor `ACTIVO` recibe una campaña por cada grupo suyo con configuración `ACTIVA`. Su celular es el destino del botón y del enlace `https://wa.me/CELULAR` del texto.

- Estado: `ACTIVO`, `INACTIVO`, `POR CONFIRMAR` (solo `ACTIVO` se usa).
- Grupos: uno o varios, separados por coma, escritos igual que la subcarpeta de Drive.
- Asesor: nombre corto que va en el nombre de la campaña, sin espacios ni tildes.
- Celular: con 51 y sin espacios.

| Asesor | Nombre completo | Celular | Grupos | Estado | Observación |
|---|---|---|---|---|---|
| Alex | Alex Javier León Torres | 51987289910 | general | ACTIVO | Su celular es también el número impreso en los flyers de cursos y presencial |
| Renato | Renato Rosendo Manrique Yangua | 51979132715 | general | ACTIVO | |
| Milagros | Milagros del Carmen Mendoza Gonzales | 51959703336 | general | ACTIVO | |
| Carlos | POR COMPLETAR | 51940975802 | general | ACTIVO | |

## 4. Formularios
Segunda forma de contacto, para configuraciones de formulario. Cada grupo con campaña de formulario necesita un formulario `ACTIVO`. El enlace no cambia y de él sale el ID.

- Estado: `ACTIVO`, `INACTIVO`, `POR CONFIRMAR` (solo `ACTIVO` se usa).
- Grupos: uno o varios, separados por coma, escritos igual que la subcarpeta de Drive.

| Formulario | Enlace | ID | Grupos | Estado |
|---|---|---|---|---|
| SYSTEM STPOL PRESENCIAL | no registrado | `4777118992536847` | presencial | ACTIVO |
| SYSTEM STPOL CONVALIDACION EDUCACION | no registrado | `1493996942665697` | convalidacion | ACTIVO |
| SYSTEM STPOL VIRTUAL | no registrado | `1390534456347484` | virtual, general | ACTIVO |

SYSTEM STPOL VIRTUAL también se conoce como "STPOL TODOS" o "general" (lo usa `YANI-FORMULARIO-STPOL-TODOS`); sirve para `general` desde el 2026-12-10. El grupo `virtual` aún no tiene subcarpeta en Drive ni configuración: hasta crearlas no se hacen campañas de ese grupo. IDs entregados por la persona usuaria el 2026-12-07 (nombre y número tal como aparecen en Meta Business Suite, Formularios instantáneos). El de presencial se probó con el conector de Meta el 2026-12-07 y fue aceptado. El ID `956981943758563`, que estaba antes, fue rechazado por Meta ("must be a valid Lead Gen Data id") y se quitó. Para cambiar el formulario de un grupo: agregar una fila con el nuevo como `ACTIVO` y quitar ese grupo de la fila anterior. Solo un formulario `ACTIVO` por grupo.

### Formularios de TikTok
Formularios instantáneos de la cuenta de TikTok (`CLAUDE.md`). Son distintos de los de Meta. Mismas reglas: solo `ACTIVO` se usa, uno por grupo. El ID es el `page_id` de TikTok.

| Formulario | ID | Grupos | Estado |
|---|---|---|---|
| SYSTEM-STPOL_VIRTUAL_GENERAL_TIKTOK_001 | `7720425254132351252` | general | ACTIVO |
| SYSTEM-STPOL_PRESENCIAL_GENERAL_TIKTOK_001 | `7721791617199472914` | presencial | ACTIVO |
| SYSTEM-STPOL_CONVALIDACION_GENERAL_TIKTOK_001 | `7722476830485430529` | convalidacion | ACTIVO |

El de `general` lo confirmó la persona usuaria el 2026-12-21; es también el de la campaña de TikTok que ya funcionaba (`STPOL GENERAL - 01`). El de `presencial`, el 2026-12-22. El de `convalidacion`, el 2026-12-24.

## 5. Cursos
Estado: `VIGENTE`, `POR VERIFICAR` o `NO DISPONIBLE`. Los precios y beneficios van en la configuración de cada campaña.

| Curso | Grupo | Estado |
|---|---|---|
| Auxiliar de Educación Inicial | general, presencial, convalidacion | POR VERIFICAR |
| Auxiliar de Educación Primaria | general | POR VERIFICAR |
| Auxiliar de Educación Secundaria | general, convalidacion | POR VERIFICAR |
| Auxiliar de Enfermería | general, presencial | POR VERIFICAR |
| Auxiliar de Farmacia | general, presencial | POR VERIFICAR |
| Auxiliar de Geriatría | general | POR VERIFICAR |
| Auxiliar de Fisioterapia | general, presencial | POR VERIFICAR |
| Contabilidad | general | POR VERIFICAR |
| Administración y Marketing | general | POR VERIFICAR |
| Secretariado Ejecutivo | general | POR VERIFICAR |
| Cajero Bancario Comercial | general | POR VERIFICAR |
| Computación y Diseño Gráfico | general | POR VERIFICAR |
| Diseño Gráfico Publicitario y Web | general | POR VERIFICAR |
| Gestión Jurídica | general | POR VERIFICAR |
| Gastronomía | general, presencial | POR VERIFICAR |
| Repostería y Panadería | general, presencial | POR VERIFICAR |
| Cosmetología | general, presencial | POR VERIFICAR |

Fuente: flyers de las campañas del 2026-12-03. `general`: 7 flyers de Alex, Milagros, Carlos, Renato y del formulario `YANI-FORMULARIO-STPOL-TODOS` (algunos escriben "Cosmetología Profesional", "Cajero Bancario" o solo "Auxiliar de Educación"). `presencial`: flyer de Ayacucho. `convalidacion`: flyer "Convalida tu experiencia laboral".

## 6. Carpeta de piezas en Drive
Cada subcarpeta es un grupo y se llama igual que el grupo. Para un grupo nuevo basta crear su subcarpeta; no hay que editar esta tabla. De cada grupo se usan solo los archivos directos.

| Dato | Valor |
|---|---|
| Carpeta de la marca (ID) | `193D2b84X_yDWS8PsiUdF94Wbk8ThaXgX` |
| Grupos bloqueados | ninguno |

## 7. No decir
- Sin restricciones propias registradas; aplican las de `reglas/revision-antes-de-publicar.md`.

## 8. Pendientes
- [ ] Nombre oficial
- [ ] Documento que recibe el alumno en los cursos
- [ ] Autorización del nombre que se ve en un diploma de una pieza de convalidación
- [ ] Nombre completo de Carlos
- [ ] Los flyers de `convalidacion` imprimen 902 463 838 (celular de Mayra, asesora de SantaFe), no el número de la marca 976 344 774: comprobado en 4 de los 10 actuales el 2026-12-24. Los 10 son cuadrados y TikTok no los acepta. Falta comprobar el número en sus 3 videos
- [ ] Logo
