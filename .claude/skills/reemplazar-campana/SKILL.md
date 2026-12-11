---
name: reemplazar-campana
description: Crea y publica la campaña de reemplazo de cada campaña de formulario que la revisión de costos pausó, con otros flyers o texto y la misma oferta. La ejecutan dos tareas programadas iguales, a los :10 y a los :40 de cada hora; usar también cuando se pida reemplazar una campaña de formulario pausada.
---

# Reemplazar campañas de formulario pausadas

La regla está en `reglas/aprobacion-y-gasto.md`, sección "Presupuesto automático (formularios)", punto 7. Esta es la única tarea programada que puede crear y publicar campañas, y solo reemplazos de campañas de formulario.

## 1. Buscar los pendientes
- Hora de Lima.
- En la subcarpeta `Revisión de costos` (ID en `CLAUDE.md`), buscar con `search_files` los documentos de revisión de las últimas 24 horas y leerlos con `read_file_content`. Juntar sus líneas `REEMPLAZO PENDIENTE | id | nombre | marca | grupo`.
- Descartar los ya atendidos: los que tienen en la misma carpeta un documento cuyo título contiene `Reemplazo` y el `id` de la campaña pausada.
- Descartar también los que otra ejecución está atendiendo: si en Meta ya hay una campaña `Marca-Formulario-AAAAMMDD-grupo-NN` de la misma marca y grupo creada después de la pausa, el reemplazo ya existe. No crear otro.
- Comprobar en Meta (`ads_get_ad_entities`, `object_ids`) que la campaña sigue pausada. Si está activa (alguien la reactivó), no reemplazarla e informarlo.
- Si no hay pendientes, no dejar ningún documento en Drive: solo informar "Sin reemplazos pendientes" en el resumen y terminar.

## 2. Saber marca y grupo
- La marca viene de la línea pendiente.
- El grupo sale del nombre de la campaña pausada:
  - En campañas del sistema, es la parte de grupo de `Marca-Formulario-AAAAMMDD-grupo-NN`.
  - En campañas del equipo, se busca en el nombre un grupo de la marca con configuración de formulario `ACTIVA` en `config/indice.md`.
- Si no se reconoce un solo grupo, no crear e informarlo.

## 3. Elegir piezas y texto
- Seguir la skill `crear-campana` (pasos 1 a 6) para la marca y el grupo:
  - configuración de formulario `ACTIVA`;
  - formulario `ACTIVO` de la ficha;
  - carpeta de Drive;
  - revisión de piezas.
  - Si falta algo de esto, no crear e informarlo.
- Leer los anuncios de la campaña pausada (`ads_get_ad_entities`, nivel `ad`) y sacar los IDs de Drive de sus nombres (`AD01 - <ID>`).
- **Piezas:** las más recientes del grupo que no usó la campaña pausada, hasta 4. Si no hay otras, las mismas que usó. Mínimo 1.
- **Texto:**
  - Con piezas distintas, el título y el texto de la configuración.
  - Con las mismas piezas, un texto nuevo que diga lo mismo con otras palabras, siguiendo `plantillas/textos-anuncio.md` y `reglas/revision-antes-de-publicar.md`.
  - Siempre la misma oferta de la configuración: sin otras promociones, precios, plazos ni datos que no estén en ella.
  - Mantener el número de la marca y el cierre del formulario.
- No hay aprobación previa ni puntos "Revisar antes de usar" que esperar: la regla ya autoriza el reemplazo. Si un punto de "Revisar antes de usar" impide publicar sin una decisión, no crear e informarlo.

## 4. Crear y publicar
- Seguir la skill `crear-campana` pasos 8 a 12, con:
  - nombre `Marca-Formulario-AAAAMMDD-grupo-NN` y el siguiente `NN` del día;
  - presupuesto inicial del estándar de formulario (S/20).
- Publicar activo solo si la campaña, el conjunto y todos sus anuncios quedaron sin errores. Si algo falla, queda como borrador y se informa.
- La campaña nueva empieza en fase `PRUEBA`.
- No reactivar ni cambiar la campaña pausada. No usar `ads_duplicate_entity`.

## 5. Dejar registro en Drive
- **Un documento por reemplazo:**
  - Crearlo con `create_file` en `Revisión de costos`, con `contentMimeType: text/plain`.
  - Título: `Reemplazo AAAA-MM-DD HH:MM - <id pausada> - <nombre nuevo o NO CREADO>`.
  - Contenido:
    - la campaña pausada;
    - la nueva, con id, piezas y si el texto es el de la configuración o uno nuevo;
    - el texto completo si es nuevo;
    - o el motivo por el que no se creó.
- **Si no hubo pendientes:** no se crea documento (decisión del 2026-12-11, para no llenar la carpeta).
- No editar, mover, compartir ni borrar archivos de Drive.

## 6. Informar
- Resumen breve en español:
  - campañas creadas, con sus IDs;
  - las que no se crearon y por qué;
  - errores.
- La tarea programada no edita la hoja de control: lo creado queda en Meta y en el documento de Drive.
