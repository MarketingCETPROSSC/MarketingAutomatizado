---
name: tiktok-reemplazar-campana
description: Crea y activa en TikTok la campaña de reemplazo de cada campaña de formulario de TikTok que pausó la revisión de costos de TikTok, con otros videos, flyers o texto y la misma oferta. La ejecutan tareas programadas propias de TikTok, cada 45 minutos, 11 minutos después de cada revisión; usar también cuando se pida reemplazar una campaña de TikTok pausada. Para Meta se usa `reemplazar-campana`.
---

# Reemplazar campañas de TikTok pausadas

Es la versión TikTok de la skill `reemplazar-campana`. La regla está en `reglas/aprobacion-y-gasto.md`, "Presupuesto automático (formularios)", punto 7, y sección "TikTok". Es la única tarea programada de TikTok que crea y activa campañas, y solo reemplazos.

Solo la cuenta de TikTok de `CLAUDE.md`. No toca Meta.

## 1. Buscar los pendientes
Igual que el paso 1 de `reemplazar-campana`, pero en la subcarpeta `TikTok / Revisión de costos` (ID en `CLAUDE.md`):
- Pausas con el reemplazo `Pendiente` de las últimas 24 horas (id, nombre, marca y grupo): en los documentos del día de hoy y de ayer (`Revisión TikTok AAAA-MM-DD`) y, si los hay, en los documentos sueltos `Revisión TikTok AAAA-MM-DD HH:MM …`. El programa `documento.py leer` ([documento-del-dia.md](../tiktok-revisar-costos/documento-del-dia.md)) da los que siguen abiertos en `pendientes`.
- Descartar los que ya tienen escrito su reemplazo o un documento suelto `Reemplazo TikTok …` con ese `id`, salvo que diga `Espera pieza` (`NO CREADO - ESPERA PIEZA`): esos se reintentan durante 7 días, buscándolos en los documentos de esos días. En un reintento que sigue sin pieza no se escribe nada más.
- **Número del grupo:** contar las campañas encendidas (`ENABLE`) de esa marca y grupo (`smart_plus_campaign_get`). Crear reemplazos, del pendiente más antiguo al más nuevo, solo hasta llegar a su número (`reglas/aprobacion-y-gasto.md`, sección TikTok, "Campañas por grupo"). Los pendientes que sobran se cierran con el resultado `NO CREADO - GRUPO COMPLETO`. Una campaña en `DISABLE` o sin anuncio no cuenta como reemplazo ya hecho.
- Comprobar con `smart_plus_campaign_get` (`filtering.campaign_ids`) que la campaña sigue en `DISABLE`. Si está activa, no reemplazarla e informarlo.
- Si no hay pendientes, no escribir nada en Drive: solo "Sin reemplazos pendientes" en el resumen.

## 2. Saber marca y grupo
- La marca viene de la fila pendiente.
- El grupo:
  - En campañas del sistema, la parte de grupo de `Marca-TikTok-AAAAMMDD-grupo-NN`.
  - En campañas del equipo, se busca en el nombre de la campaña y de sus grupos de anuncios un grupo de la marca `ACTIVA` en la tabla **TikTok** de `config/indice.md` (por ejemplo, "STPOL GENERAL - 01" → `general`).
- Si no se reconoce un solo grupo, no crear e informarlo.

## 3. Elegir piezas y texto
- Seguir `tiktok-crear-campana` pasos 1 a 5: estándar sin pendientes, configuración `ACTIVA` con sección TikTok, formulario de TikTok `ACTIVO`, y piezas de la carpeta, sin revisar su contenido. Si falta algo, no crear e informarlo.
- **Piezas usadas por la pausada:** leer su anuncio (`smart_plus_ad_get`, `filtering.campaign_ids`) y sacar los IDs de Drive de su `creative_list` (`material_name` y `video_info.file_name`). En campañas del equipo sin IDs de Drive, se toma como que no usó ninguna pieza de la carpeta.
- **Uso de cada pieza:** como dice `tiktok-crear-campana` ("Cómo se cuenta el uso de una pieza"), solo en TikTok.
- **Piezas:** 3 anuncios, 2 videos y 1 carrusel de 2 flyers, completando como dice `tiktok-crear-campana`, paso 4. Dentro de cada tipo, primero las que no usó la pausada, de menos a más usadas y, si empatan, de la más reciente a la más antigua. Si no hay ninguna distinta que TikTok acepte, las mismas (**flyer repetido**, también si son videos). `NO CREADO - ESPERA PIEZA` es solo para cuando no hay ningún video ni flyer que TikTok acepte. En cada ejecución y en cada reintento se cuentan de nuevo **todos** los videos y flyers de la carpeta, no solo los nuevos: lo que diga un registro de reemplazo anterior solo sirve para descartar un archivo que TikTok rechazó (error 40002), nunca para descartar un video que no se intentó publicar.
- **Textos:**
  - Con al menos una pieza distinta, los "Textos TikTok" de la configuración.
  - Con flyer repetido, textos nuevos que digan lo mismo con otras palabras, con las reglas del estándar de TikTok (hasta 100 caracteres, sin emojis, sin número ni enlace, cierre del formulario), `plantillas/textos-anuncio.md` y `reglas/revision-antes-de-publicar.md`.
  - Siempre la misma oferta de la configuración.
- No hay aprobación previa que esperar: la regla ya autoriza el reemplazo. Si un punto de "Revisar antes de usar (TikTok)" impide publicar sin una decisión, no crear e informarlo.

## 4. Crear y activar
- Seguir `tiktok-crear-campana` pasos 7 a 12, con el nombre `Marca-TikTok-AAAAMMDD-grupo-NN` (siguiente `NN` del día) y el presupuesto inicial del estándar de TikTok.
- **Hora de inicio:** comprobarla en cada reemplazo como dice el paso 9 de `tiktok-crear-campana`. El 2026-12-26, cuatro reemplazos quedaron programados 8 horas tarde y no gastaron en ese tiempo.
- Activar solo si la campaña, el grupo y el anuncio quedaron sin errores. Si algo falla, queda en `DISABLE` y se informa.
- La campaña nueva empieza en fase `PRUEBA`.
- No reactivar ni cambiar la campaña pausada.

## 5. Dejar registro en Drive
El resultado de cada reemplazo, creado o no, en la columna **Reemplazo** de su fila, como dice [documento-del-dia.md](../tiktok-revisar-costos/documento-del-dia.md), sección "Reemplazos". Escribirla apenas termina cada reemplazo, antes de empezar el siguiente. Sin pendientes, no se escribe nada. Fuera de esa celda, no editar, mover, compartir ni borrar archivos de Drive.

## 6. Informar
Resumen breve en español: campañas creadas con sus IDs, las que no se crearon y por qué, y errores.
