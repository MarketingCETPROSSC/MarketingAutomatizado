---
name: crear-campana
description: Crea y activa campañas de Meta Ads, una por asesor de venta y grupo, para Stpol, SantaFe o Cintdel con las piezas más recientes de Drive y la configuración marcada ACTIVA. Usar cuando se pida crear o preparar campañas.
---

# Crear y activar campañas

1. Leer `reglas/` y `config/indice.md`. Para cada marca y grupo pedido, tomar la única configuración `ACTIVA`, leer ese archivo y su estándar (`config/estandar-asesor.md` o `config/estandar-formulario.md`, según el tipo). Los valores salen del estándar, salvo los de "Excepciones al estándar" de la configuración, que lo reemplazan. Si no hay configuración `ACTIVA`, hay varias o tiene `POR COMPLETAR`, no crear ese grupo e informarlo.
2. Leer `marcas/<marca>.md`. Si la configuración es `asesor`, se crea una campaña por cada asesor `ACTIVO` del grupo, dentro de lo pedido. Si es `formulario`, se crea una sola campaña por formulario, sin asesores. Un asesor que no esté `ACTIVO`, no tenga celular o no pertenezca al grupo no se usa.
3. En la carpeta de Drive de la marca, abrir la subcarpeta llamada igual que el grupo. Si no existe o la persona usuaria bloqueó el grupo en la ficha, no crear ese grupo e informarlo. Listar todas sus imágenes y videos directos y ordenarlos por fecha de subida (`createdTime`), no de modificación: esta cambia al compartir un archivo.
4. Leer el contenido de cada candidata y descartar duplicados. Tomar las 4 más recientes que pasen la revisión; si se descarta una, decirlo. Si hay menos de 4, usar las que haya. Las mismas piezas pueden repetirse en las campañas de todos los asesores y en otros días.
5. Si no hay ninguna pieza, o falta asesor, celular, formulario (en campañas de formulario) o página: no crear; informar lo que falta.
6. Tomar título y texto de la configuración y reemplazar `{CELULAR}` (con 51, sin espacios) y `{CELULAR_LEGIBLE}` (sin 51, en grupos de tres) por el celular del asesor. Mostrar los puntos de "Revisar antes de usar" y no seguir sin una decisión sobre cada uno. Comprobar que no quede `{CELULAR`, un enlace `w.app` ni el número de otra persona.
7. Mostrar el resumen (campañas por asesor y grupo, celulares, piezas, texto final, segmentación, presupuesto diario por campaña y total) y esperar aprobación, salvo que el pedido ya apruebe ese lote.
8. Crear campaña, conjunto y un anuncio por pieza (hasta 4) con `status: paused`. El tipo está al final del nombre del archivo. Si es `asesor`, en `whatsapp_phone_number` va el celular del asesor, nunca el número de la marca. Si es `formulario`, el conjunto no lleva WhatsApp y cada anuncio usa el ID del formulario `ACTIVO` del grupo en la ficha de la marca (si no hay uno o hay más de uno, no crear ese grupo e informarlo; si Meta rechaza el ID, no reintentar con otro: informarlo); los formularios no llegan solos al asesor, así que avisar quién los atenderá.
9. Si una acción pide `confirmation_token`, no confirmarla sin aprobación, salvo la activación del paso 12.
10. Si un paso falla o no se sabe si se creó, no repetirlo a ciegas: consultar primero.
11. Meta es el registro de lo creado. Informar los identificadores y agregar las campañas a la hoja de control; si no se puede actualizar, decirlo.
12. Activar al final, sin pedir otra aprobación: el pedido de crear ya la incluye (`reglas/aprobacion-y-gasto.md`). Solo si la campaña, el conjunto y todos sus anuncios se crearon sin errores: `enable_campaign`, `enable_adset` y `enable_ad` de cada uno. Cada vista previa con `confirmation_token` se confirma solo si nombra exactamente lo recién creado y el cambio de pausa a activo; si muestra otra cosa, no confirmar e informar. Si algo falló, no activar nada de esa campaña. Los anuncios quedan en revisión de Meta y empiezan a gastar cuando Meta los aprueba.

No duplicar la campaña de referencia: la copia conserva el WhatsApp de su asesor.

## Nombres
| Nivel | Formato | Ejemplo |
|---|---|---|
| Campaña | `Marca-NombreAsesor-AAAAMMDD-grupo-NN` | `SantaFe-Rocio-20261203-titulacion-01` |
| Conjunto | `<campaña> - <configuración>` | `SantaFe-Rocio-20261203-titulacion-01 - titulacion` |
| Campaña de formulario | `Marca-Formulario-AAAAMMDD-grupo-NN` | `Stpol-Formulario-20261204-convalidacion-01` |
| Anuncios | `<campaña> - AD01 - <ID del archivo en Drive>` … hasta `AD04` | `SantaFe-Rocio-20261203-titulacion-01 - AD01 - 1ZFb1wiDDFKdAByGQB0YS2VcbBcpJg7cg` |

Fecha de Lima. `NN` es consecutivo por asesor, grupo y día; antes de asignarlo, consultar en Meta los nombres de anuncio (`ad_name`) con la opción `include_objects_without_insights: true`, que incluye los que están en pausa y sin gasto. En esa consulta el campo `campaign` puede venir vacío y el filtro puede no aplicarse: buscar en `ad_name`, que empieza con el nombre de la campaña. Nombres de asesor sin espacios ni tildes.

El ID de Drive en el nombre del anuncio permite saber qué pieza usa y comparar resultados por pieza.

## Cómo llega la pieza a Meta
Cada pieza se sube una sola vez y se reutiliza en las campañas de todos los asesores del grupo.

- **Imagen por ventana de carga** (`upload_files`, `create_ad_image`, hasta 20 por vez): probado. Necesita a una persona.
- **Imagen por enlace** `https://lh3.googleusercontent.com/d/ID` en el campo `picture`: probado una vez. El archivo debe estar compartido como "cualquier persona con el enlace".
- **Video**: se sube con `create_ad_video` por ventana de carga y necesita miniatura. No probado.
