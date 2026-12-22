---
name: reemplazar-campana
description: Crea y publica la campaña de reemplazo de cada campaña de formulario que la revisión de costos pausó, con otros flyers o texto y la misma oferta. La ejecutan dos tareas programadas iguales, a los :10 y a los :40 de cada hora; usar también cuando se pida reemplazar una campaña de formulario pausada.
---

# Reemplazar campañas de formulario pausadas

La regla está en `reglas/aprobacion-y-gasto.md`, sección "Presupuesto automático (formularios)", punto 7. Esta es la única tarea programada que puede crear y publicar campañas, y solo reemplazos de campañas de formulario.

## 1. Buscar los pendientes
- Hora de Lima.
- En la subcarpeta `Revisión de costos` (ID en `CLAUDE.md`), buscar con `search_files` los documentos de revisión de las últimas 24 horas y leerlos con `read_file_content`. Juntar sus líneas `REEMPLAZO PENDIENTE | id | nombre | marca | grupo`.
- Descartar los ya atendidos: los que tienen en la misma carpeta un documento cuyo título contiene `Reemplazo` y el `id` de la campaña pausada. **Excepción:** si el documento más reciente de ese `id` es `NO CREADO - ESPERA PIEZA`, el pendiente sigue abierto (punto siguiente).
- **Reintentos por falta de pieza:** buscar también los documentos `Reemplazo … - NO CREADO - ESPERA PIEZA` de los últimos 7 días cuyo `id` no tenga después otro documento `Reemplazo`. Cada uno vuelve a ser pendiente, aunque su revisión tenga más de 24 horas. Se intenta otra vez con las piezas que haya ahora en la carpeta del grupo (paso 3). Si sigue sin haber una pieza que se pueda usar, no dejar otro documento: solo decirlo en el resumen.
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
  - piezas de la carpeta de Drive, sin revisar su contenido.
  - Si falta algo de esto, no crear e informarlo.
- Leer los anuncios de la campaña pausada (`ads_get_ad_entities`, nivel `ad`) y sacar los IDs de Drive de sus nombres (`AD01 - <ID>`).
- **Uso de cada pieza:** para cada pieza del grupo, contar en Meta cuántos anuncios la usaron. Usar `ads_get_ad_entities` en nivel `ad`, con todos los estados, todas las páginas y `filtering` por nombre que contenga el ID de Drive: los anuncios se llaman `… - ADnn - <ID>`. No se guarda en ningún documento, porque Meta siempre tiene el dato al día.
- **Piezas:** hasta 2, y mínimo 1.
  - Primero, las que no usó la campaña pausada, ordenadas de menos a más usadas y, si empatan, de la más reciente a la más antigua. Una pieza nueva (0 usos) siempre va primero.
  - Si no hay ninguna distinta, se repiten las mismas que usó la campaña pausada (**flyer repetido**).
- **Texto:**
  - Con al menos una pieza distinta, el título y el texto de la configuración.
  - Con flyer repetido, un texto nuevo que diga lo mismo con otras palabras, siguiendo `plantillas/textos-anuncio.md` y `reglas/revision-antes-de-publicar.md`.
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
  - Título, según el caso:
    - creada con piezas distintas: `Reemplazo AAAA-MM-DD HH:MM - <id pausada> - <nombre nuevo>`;
    - creada con flyer repetido: `Reemplazo AAAA-MM-DD HH:MM - <id pausada> - FLAYER REPETIDO - <nombre nuevo>`;
    - no creada porque no hay ninguna pieza en la carpeta que se pueda usar: `Reemplazo AAAA-MM-DD HH:MM - <id pausada> - NO CREADO - ESPERA PIEZA`. Las próximas ejecuciones lo reintentan solas durante 7 días (paso 1);
    - no creada por otro motivo (falta configuración, formulario, grupo, o un error de Meta): `Reemplazo AAAA-MM-DD HH:MM - <id pausada> - NO CREADO`. Este no se reintenta.
  - Contenido:
    - la campaña pausada;
    - la nueva, con id, piezas y cuántas veces se había usado cada una, y si el texto es el de la configuración o uno nuevo;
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
