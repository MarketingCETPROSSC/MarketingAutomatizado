---
name: cambios-proyecto
description: Paso obligatorio antes de cambiar cualquier archivo de este repositorio (reglas, configuraciones, estándares, fichas de marca, plantillas, skills, CLAUDE.md o guías). Revisa todo el proyecto, entiende su lógica y aplica el cambio de forma coherente en todos los lugares donde ese dato o regla aparece. Usar cuando se pida modificar, agregar, quitar, renombrar o reorganizar algo del repositorio, aunque parezca un cambio pequeño. No sirve para crear campañas ni reportes: para eso están `crear-campana` y `reporte-diario`.
---

# Cambios en el proyecto

Un cambio bien hecho deja el proyecto coherente: el dato queda en un solo lugar, nada lo contradice y la persona usuaria entiende por qué se hizo.

## 1. Leer el proyecto completo
Antes de proponer nada, leer en este orden:

1. `CLAUDE.md`
2. `reglas/aprobacion-y-gasto.md`, `reglas/revision-antes-de-publicar.md` y `reglas/revision-completa-de-piezas.md`
3. `config/indice.md`, `config/estandar-asesor.md`, `config/estandar-formulario.md` y las configuraciones que toque el cambio (si el cambio afecta a todas, todas)
4. Las tres fichas de `marcas/`
5. `plantillas/`
6. Las skills de `.claude/skills/`
7. `tareas-programadas.md`
8. `paraElUsuario.md` y las últimas entradas de `historialDeCambios.md`

No cambiar nada en Drive ni en Meta: esta skill solo trabaja sobre el repositorio.

## 2. Entender la lógica
Cada cosa tiene un único lugar donde se define. Los demás archivos la usan o la explican.

| Capa | Dónde | Qué define |
|---|---|---|
| Entrada | `CLAUDE.md` | Orden de lectura, nombres de campaña, dónde está cada cosa, fuentes prohibidas |
| Reglas | `reglas/` | Qué se aprueba, pausa automática por costo, ofertas referenciales, uso de las piezas, controles de los textos y revisión completa de piezas (solo a pedido) |
| Estándar | `config/estandar-*.md` | Lo común a todas las campañas de un tipo |
| Configuración | `config/Marca-config-grupo-tipo.md` | Origen, oferta, revisar, excepciones al estándar, título y texto |
| Índice | `config/indice.md` | Qué configuración está `ACTIVA` por marca y grupo |
| Ficha | `marcas/*.md` | Identidad, autorizaciones, números, asesores, formularios, cursos, carpeta, pendientes |
| Moldes | `plantillas/` | Estructura de fichas, configuraciones y textos |
| Procesos | `.claude/skills/` | Pasos para crear campañas, revisar costos y hacer reportes |
| Tareas programadas | Rutinas en la nube (fuera del repositorio); su copia, en `tareas-programadas.md` | Ejecutan con lo que está en GitHub `revisar-costos` (dos tareas, a los :00 y :30), `reemplazar-campana` (dos tareas, a los :10 y :40), `verificar-conexion` (diaria) e `investigar` (5 temas, los lunes); usan los conectores Meta Ads y Google Drive. Cada una escribe en su subcarpeta de `Registro de tareas / Facebook` (`CLAUDE.md`). TikTok tiene sus propias tareas (`tiktok-revisar-costos`, `tiktok-reemplazar-campana`, `tiktok-verificar-conexion`), con el conector TikTok for Business, en `Registro de tareas / TikTok`. Las de TikTok corren en la nube desde el 2026-12-21, leyendo la rama `main` de GitHub: revisión y reemplazo con Sonnet 5.6 (reglas finas), verificación de conexión con Haiku. Las de Meta existen en la nube pero están apagadas; la persona usuaria pidió no reactivarlas ni crearlas aún (2026-12-21) |
| Guía | `paraElUsuario.md` | Explicación para personas; no define reglas |
| Registro | `historialDeCambios.md` | Cambios de construcción, el más reciente arriba, hora de Lima |

Conceptos que se repiten en varios archivos y deben cambiar juntos:

| Concepto | Se define en | También aparece en |
|---|---|---|
| Instrucciones, horarios, modelo y conectores de cada tarea | `tareas-programadas.md` | Las tareas de la nube (cambiar los dos a la vez), `CLAUDE.md`, `paraElUsuario.md` |
| Grupo | Subcarpeta de Drive y ficha | `CLAUDE.md`, `config/indice.md`, nombres de configuración, `paraElUsuario.md` |
| Nombres de campaña, conjunto y anuncio | Skill `crear-campana` | `CLAUDE.md`, `paraElUsuario.md`, skill `reporte-diario` |
| Números de marca | Ficha, sección 2 | Regla 2, textos de configuraciones de formulario, `paraElUsuario.md` |
| Celular del asesor | Ficha, sección 3 | Regla 2, `{CELULAR}` en configuraciones y estándar de asesor |
| Formulario | Ficha, sección 4 | `config/estandar-formulario.md`, skill `crear-campana`, `plantillas/ficha-marca.md` |
| Autorizaciones (UGEL, Ministerio, R.D.R.) | Ficha, sección 1 | Regla 4, textos de configuraciones |
| Valores comunes de campaña | `config/estandar-*.md` | "Excepciones al estándar" de cada configuración, `plantillas/config-campana.md` |
| Cantidad y uso de piezas | Skill `crear-campana` | `reglas/revision-antes-de-publicar.md` ("Piezas"), estándares, `paraElUsuario.md` |
| Campañas por grupo y anuncios por campaña en TikTok | `reglas/aprobacion-y-gasto.md`, sección TikTok | `config/estandar-tiktok-formulario.md`, skills `tiktok-crear-campana` y `tiktok-reemplazar-campana`, `paraElUsuario.md` |
| Campaña activa y cuenta sin entrega en TikTok | `reglas/aprobacion-y-gasto.md`, sección TikTok | Skill `tiktok-revisar-costos`, `paraElUsuario.md` |
| Documento del día de TikTok (partes, datos y formato) | `.claude/skills/tiktok-revisar-costos/documento-del-dia.md` (y su programa `documento.py`) | Skills `tiktok-revisar-costos` y `tiktok-reemplazar-campana`, `CLAUDE.md`, `paraElUsuario.md` |
| Aprobaciones y gasto | `reglas/aprobacion-y-gasto.md` | Skills, `paraElUsuario.md` |
| Límites de costo y pausa automática | `reglas/aprobacion-y-gasto.md` | Skills `revisar-costos` y `reporte-diario`, `paraElUsuario.md` |
| Cuenta publicitaria y conector de Meta | `CLAUDE.md`, "Dónde está cada cosa" | Skills `crear-campana`, `revisar-costos` y `reporte-diario`, `plantillas/config-campana.md`, `reglas/aprobacion-y-gasto.md` |
| Reconocer la marca en nombres de Meta | Skill `revisar-costos` | Nombres de campaña de la skill `crear-campana` |
| Número de una regla de revisión | `reglas/revision-antes-de-publicar.md` (textos) y `reglas/revision-completa-de-piezas.md` (todas); mismos números en las dos | Configuraciones y estándares que la citan ("regla 9") |
| Estructura de la ficha | `plantillas/ficha-marca.md` | Las tres fichas (mismas secciones, mismo orden) |
| Cuenta de TikTok, conector e identidad | `CLAUDE.md` (cuenta) y `config/estandar-tiktok-formulario.md` (identidad, botón) | Skills `tiktok-*`, `reglas/aprobacion-y-gasto.md` (sección TikTok), `paraElUsuario.md` |
| Textos y segmentación de TikTok | Sección **TikTok** de cada configuración de formulario | `config/indice.md` (tabla TikTok), `plantillas/config-campana.md`, `plantillas/textos-anuncio.md` |
| Formularios de TikTok | Ficha, sección 4, "Formularios de TikTok" | Skills `tiktok-crear-campana` y `tiktok-reemplazar-campana`, `plantillas/ficha-marca.md` |
| Nombres de campaña de TikTok | Skill `tiktok-crear-campana` | `CLAUDE.md`, skills `tiktok-revisar-costos` y `tiktok-reemplazar-campana`, `paraElUsuario.md` |

## 3. Analizar el cambio
1. Decir qué se quiere lograr y por qué, en palabras de la persona usuaria.
2. Buscar en todo el repositorio cada palabra, valor o nombre afectado (por ejemplo, con Grep) y listar los archivos que hay que tocar.
3. Decidir dónde vive el dato. Si se repite, llevarlo a su lugar único (estándar, ficha o regla) y que los demás lo referencien.
4. Revisar si el cambio choca con una regla, una decisión anterior del historial o un dato de las fichas. Si choca, decirlo antes de seguir.
5. Ver si el cambio afecta a campañas ya creadas en Meta. El repositorio no cambia Meta: si hace falta tocar Meta, va aparte y con aprobación.

## 4. Proponer o aplicar
- **Cambio pedido de forma explícita** (qué y dónde está claro): aplicarlo.
- **Cambio de estructura, regla, estándar o criterio no indicado**, o con más de una interpretación: explicar la propuesta y su porqué, y esperar respuesta antes de editar.
- Nunca borrar archivos, configuraciones o datos de las fichas sin decir por qué y sin aprobación.
- No inventar datos: lo que falte se marca `POR COMPLETAR` o `POR CONFIRMAR`.

## 5. Aplicar con cuidado
- Cambiar todos los archivos de la lista del paso 3 en la misma tarea; no dejar uno a medias.
- Mantener el formato del proyecto: español, tablas, nombres de archivo `Marca-config-grupo-tipo.md`, estados en mayúsculas (`ACTIVA`, `ACTIVO`, `POR CONFIRMAR`…), fechas `AAAA-MM-DD`.
- Si se renumera una regla, actualizar todas las citas a su número.
- Si cambia la estructura de una ficha o configuración, cambiar también su plantilla y los archivos que ya la usan.
- No guardar contraseñas, claves, tokens ni datos de alumnos o interesados.

## 6. Verificar
- Buscar de nuevo los términos viejos: no debe quedar ninguno fuera del historial.
- Revisar que los enlaces entre archivos apunten a archivos que existen.
- Revisar en `config/indice.md` que no haya más de una `ACTIVA` por marca y grupo, y en las fichas que no haya más de un formulario `ACTIVO` por grupo.
- Revisar que las tres fichas sigan la estructura de `plantillas/ficha-marca.md`.
- Si cambió algo que la persona usuaria edita o ve, actualizar `paraElUsuario.md`.

## 7. Registrar e informar
- Agregar arriba en `historialDeCambios.md` una entrada con fecha y hora de Lima, y secciones **Nuevo**, **Modificado** o **Eliminado** según corresponda. En este equipo, Git Bash ignora `TZ=America/Lima` y devuelve UTC: obtener la hora en PowerShell con `[TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTime]::UtcNow, 'SA Pacific Standard Time')`.
- Informar en pocas líneas qué cambió, por qué y qué queda pendiente o por decidir.
- No hacer commit ni push: los hace la persona usuaria. Recordarle que la tarea programada de la nube solo usa lo que ya está en GitHub.
