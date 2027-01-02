# Historial de cambios (temporal)

## 2026-12-19 — Autorización de rostros en piezas actuales

### Modificado
- `reglas/revision-antes-de-publicar.md`: la persona usuaria confirmó que las personas que aparecen en las piezas actuales de las marcas cuentan con autorización documentada y privada. No se incorporan documentos ni datos privados al repositorio. Las piezas nuevas requieren comprobación.
- `paraElUsuario.md`: se actualizó la explicación de esta confirmación.


Registra los cambios hechos **durante la construcción** de la estructura. No registra el uso (campañas, reportes ni activaciones). Las skills no lo leen ni lo escriben. Se eliminará al terminar la construcción.

Hora de Lima.

## 2027-01-02 08:50 — Cambio de cuenta de Claude: tareas guardadas en el repositorio

Pedido de la persona usuaria: que otra cuenta de Claude pueda crear las tareas y seguir la automatización al decirle "nueva cuenta de claude".

### Nuevo
- `tareas-programadas.md`: instrucciones, horarios, modelos y conectores de las 9 tareas de TikTok (copiadas de las activas), pasos del cambio de cuenta y lista de las tareas de Facebook apagadas.

### Modificado
- `CLAUDE.md`: qué hacer ante "nueva cuenta de claude" y dónde están las tareas.
- Skill `cambios-proyecto`: las tareas y `tareas-programadas.md` cambian juntos.
- `paraElUsuario.md`: sección "Si cambias de cuenta de Claude".

## 2026-12-30 10:22 — TikTok: el documento del día, en tablas

Pedido de la persona usuaria: que sea agradable a la vista, en tablas y con letra más pequeña, también los datos que usan las tareas.

### Nuevo
- `.claude/skills/tiktok-revisar-costos/documento.py`: lee el documento, crea el del día y prepara cada edición ya con formato; comprueba que quedó bien.

### Modificado
- `documento-del-dia.md`: cuatro tablas (resumen, revisiones, pausas y reemplazos, campañas encendidas), datos que entrega la tarea y pasos. La tarea ya no calcula índices ni escribe a mano.
- El estado de las campañas pasa a la tabla **Campañas encendidas**, con los formularios de hoy.
- Skills `tiktok-revisar-costos`, `tiktok-reemplazar-campana`, `tiktok-crear-campana` y `cambios-proyecto`, `CLAUDE.md`, `paraElUsuario.md` y `reglas/aprobacion-y-gasto.md`: mismas referencias.

### Eliminado
- `leer_documento.py`: lo reemplaza `documento.py`.

## 2026-12-30 09:56 — TikTok: un solo documento por día

Pedido de la persona usuaria: menos documentos y solo lo importante. Meta no cambia.

### Nuevo
- `.claude/skills/tiktok-revisar-costos/documento-del-dia.md`: partes del documento `Revisión TikTok AAAA-MM-DD`, qué se escribe y cómo se edita con Google Docs.
- `.claude/skills/tiktok-revisar-costos/leer_documento.py`: lector que da los índices, los conteos, el estado y los reemplazos pendientes.

### Modificado
- Skills `tiktok-revisar-costos` y `tiktok-reemplazar-campana`: escriben en el documento del día. Si no pueden editar, crean un documento suelto.
- Estado de una campaña del sistema que falta en la tabla: con S/20 o menos es `PRUEBA`, aunque tenga más de un día. Motivo: el 2026-12-30 se borraron los documentos anteriores y el estado se dedujo del presupuesto en TikTok.
- `reglas/aprobacion-y-gasto.md`: excepción para editar solo ese documento. `CLAUDE.md`, `paraElUsuario.md`, `tiktok-crear-campana` y `cambios-proyecto`: mismas referencias.
- Tareas de revisión y reemplazo de TikTok: se crean de nuevo, con Google Docs y Sonnet 5.6; las anteriores se detienen.
- `CLAUDE.md`: nuevo ID de `TikTok / Revisión de costos` (la carpeta anterior se borró y la persona usuaria creó otra).

## 2026-12-28 13:05 — TikTok: la revisión detecta la cuenta parada y no pierde su tabla

Cinco correcciones aprobadas por la persona usuaria, después de comparar los documentos del 26 al 28/12 con los datos de TikTok. Meta no cambia.

### Modificado
- `reglas/aprobacion-y-gasto.md` (sección TikTok) y skill `tiktok-revisar-costos`:
  - **Campaña activa** = encendida (`ENABLE`), gaste o no. Antes solo se pedían `ACTIVE` y `PARTIAL_DELIVERY`: el 27/12, con la cuenta parada, los documentos decían "sin campañas activas" con 20 encendidas.
  - **Cuenta sin entrega:** aviso en el título del documento cuando la cuenta gasta menos de S/1 entre la hora actual y la anterior. Simulado con el gasto por hora del 22 al 28/12: habría avisado de las tres paradas (23, 24 y 26/12) y ninguna vez por error.
  - **Saldo:** solo se mira y se menciona si la cuenta está sin entrega. El 28/12 los documentos decían "ninguna campaña puede gastar hasta recargar" y la cuenta ya gastaba con el saldo en 0.
  - **Tabla `ESTADO FORMULARIOS`:** una fila por campaña encendida, siempre. Una fila sale solo si TikTok confirma `DISABLE` o borrada, y si falta se recupera de documentos anteriores. El 27/12 se vació y `Stpol-TikTok-20261222-general-04` volvió de `CRECIMIENTO` a `PRUEBA`.
- Skills `tiktok-crear-campana` y `tiktok-reemplazar-campana`: la hora de inicio se saca con `date -u` y se comprueba después de crear. El 26/12, los cuatro reemplazos de las 15:28 quedaron programados para las 23:31, 8 horas tarde.
- `paraElUsuario.md`: qué hacer si aparece `CUENTA SIN ENTREGA`.
- Skill `cambios-proyecto`: fila nueva en la tabla de conceptos.

### Pendiente
- Decidir si el gasto mínimo para juzgar el costo en TikTok baja de S/20 a S/10: con S/20 de presupuesto, una campaña cara puede seguir encendida varios días sin llegar a juzgarse.

## 2026-12-28 10:55 — TikTok: más campañas por grupo

### Modificado
- `reglas/aprobacion-y-gasto.md` (sección TikTok, "Campañas por grupo") y `paraElUsuario.md`: 10 campañas en Stpol `general`, Stpol `presencial`, SantaFe `titulacion` y SantaFe `certificacion`; 3 en Stpol `convalidacion` y SantaFe `convalidacion`; 2 en Cintdel `general` y los demás (antes 4 y 2). Total: Stpol 23, SantaFe 23, Cintdel 2.
- Motivo: la persona usuaria quiere completar cada grupo hasta ese número. La tarea de reemplazo solo repone campañas pausadas hasta el número del grupo; completar los grupos se hace con `tiktok-crear-campana`, a pedido.

## 2026-12-24 13:23 — TikTok: techo de S/45 por campaña

**Nuevo** (decisión de la persona usuaria; Meta no cambia)
- `reglas/aprobacion-y-gasto.md` (sección TikTok) y skill `tiktok-revisar-costos`: la revisión nunca sube una campaña de TikTok por encima de S/45 al día, ni con +S/25, +S/50 ni con el piso. Las que ya tenían más no se bajan por el techo, pero tampoco suben. Las bajadas, topes y pausas no cambian. Una campaña buena frenada por el techo se anota como `TECHO`, para que la persona usuaria decida si le da más.
- Motivo: desde S/45 una campaña puede gastar S/10 entre dos revisiones, y sin techo subía S/50 cada vez sin límite. En una simulación de una semana, sin techo una campaña llegó a gastar S/192 en un día (supuesto prudente); con techo de S/45, S/47. Se comparó con un techo de S/100: casi los mismos leads y el doble de riesgo.
- `paraElUsuario.md`: lo mismo, explicado.

**Pendiente**
- Después de una o dos semanas con S/45 funcionando, decidir si el techo sube a S/100. En ese caso, extender también la bajada en dos pasos, que hoy solo actúa desde S/45.

## 2026-12-24 12:00 — TikTok: primera subida de presupuesto y bajada en dos pasos

**Nuevo** (decisión de la persona usuaria; Meta no cambia; corregido el mismo día, antes de subirlo a GitHub)
- `reglas/aprobacion-y-gasto.md` (sección TikTok) y skill `tiktok-revisar-costos`:
  - **Primera subida:** de S/20 a S/45 si, desde que se creó, la campaña gastó S/10 o más, tiene 5 formularios o más y costo dentro del límite, y si hoy gastó S/5 o más con costo dentro del límite. No pide S/20 en el día ni S/10 de gasto nuevo.
  - **Bajada desde S/45, en dos pasos:** con S/20 o más gastados hoy y costo entre el límite y el corte, ese día baja a lo gastado + S/10 y al día siguiente vuelve a S/20, sin escalera ni piso.
  - Motivo: con S/20 repartidos en el día, ninguna campaña buena juntaba S/10 entre dos revisiones, así que no subía. `Stpol-TikTok-20261222-general-03` cerró el 22 con S/20.09 a S/0.96 por formulario y siguió en S/20. El control de hoy evita subir en un mal día: el 24, `Stpol-TikTok-20261222-general-02` tenía S/0.92 acumulado, pero S/2.24 ese día.
- Skill `tiktok-revisar-costos`, "Estado anterior": si una campaña del sistema falta en la tabla, su estado se deduce por su presupuesto (S/45: ya subió; entre S/20 y S/45: estaba en la bajada). Motivo: el 24 a las 10:02 faltó `Stpol-TikTok-20261222-general-02`; si le pasa a una en S/45, la tarea olvidaría que subió y no la bajaría.
- `paraElUsuario.md`: lo mismo, explicado.

**Pendiente**
- En Meta la regla es la misma de antes y tiene el mismo problema (el 2026-12-15 hubo campañas buenas con más de S/20 que no subieron). No se cambia hasta que la persona usuaria lo decida.

## 2026-12-24 10:36 — TikTok: los reemplazos cuentan todas las piezas de la carpeta

**Modificado**
- Skill `tiktok-reemplazar-campana`: en cada ejecución y reintento se cuentan de nuevo todos los videos y flyers de la carpeta, no solo los nuevos. Motivo: a las 10:13 la tarea no creó las 2 campañas de SantaFe `certificacion` porque solo buscó archivos nuevos, aunque había 5 videos.

## 2026-12-24 10:31 — TikTok: formularios de convalidación

**Modificado** (IDs entregados por la persona usuaria; los dos comprobados como publicados en la cuenta de TikTok)
- `marcas/stpol.md` y `marcas/santa-fe.md`: formulario de TikTok `ACTIVO` para `convalidacion`. Los siete grupos ya tienen el suyo.
- `marcas/stpol.md`, pendientes: los flyers actuales de `convalidacion` siguen con el celular de Mayra.
- `paraElUsuario.md`: ya no dice que falten formularios.

## 2026-12-24 10:12 — TikTok: las tareas de reemplazo pueden subir videos nuevos

**Modificado** (decisión de la persona usuaria)
- Las cuatro tareas `tiktok-reemplazar-campana` de la nube: ahora pueden subir a TikTok los videos nuevos de la carpeta del grupo en Drive y obtener su portada (`file_video_ad_upload`, `file_video_ad_info_get`, `file_video_ad_search` y `file_video_suggestcover_get`). Horario, modelo y demás límites no cambian. Resuelve el pendiente de la entrada de las 09:31.

## 2026-12-24 09:31 — TikTok: 3 anuncios por campaña, con videos, y nuevo número de campañas

**Modificado** (decisión de la persona usuaria; Meta no cambia)
- `reglas/aprobacion-y-gasto.md` (sección TikTok): 4 campañas por grupo en Stpol `general`, Stpol `presencial` y SantaFe `titulacion`; 2 en SantaFe `certificacion`, Cintdel `general` y los demás. Cada campaña nueva lleva 3 anuncios: 2 videos y 1 carrusel de 2 flyers, completando con lo que haya. Los videos ya no necesitan un pedido.
- `config/estandar-tiktok-formulario.md` y skill `tiktok-crear-campana`: cómo se sube o reutiliza un video y su portada, los 3 anuncios en un solo `creative_list` y las piezas preparadas antes de crear la campaña. Motivo: quedaron tres campañas sin anuncio porque TikTok rechazó los flyers cuadrados después de crearlas.
- Skill `tiktok-reemplazar-campana`: usa videos y no pasa del número del grupo (`NO CREADO - GRUPO COMPLETO`). Una campaña en pausa o sin anuncio ya no cuenta como reemplazo hecho. Motivo: SantaFe `certificacion` se quedó sin campañas porque sus flyers son cuadrados y el reemplazo no podía usar sus videos.
- Skill `tiktok-revisar-costos`: también revisa las campañas en `PARTIAL_DELIVERY` (solo una parte de sus anuncios aprobada). `Stpol-TikTok-20261222-general-02` gastaba sin control de costos por ese motivo, y con 3 anuncios puede pasar más veces.
- `paraElUsuario.md` y skill `cambios-proyecto`: lo mismo, explicado y ubicado.

**Pendiente**
- Las tareas de reemplazo en la nube no tienen permiso para subir videos nuevos; sí pueden reutilizar los ya subidos a TikTok.
- Cintdel `general` no tiene videos ni flyers verticales.

## 2026-12-24 09:14 — TikTok: S/10 sin formularios desde la creación

**Modificado** (decisión de la persona usuaria)
- `reglas/aprobacion-y-gasto.md` (sección TikTok), skill `tiktok-revisar-costos` y `paraElUsuario.md`: una campaña de TikTok se pausa y se reemplaza cuando suma S/10 o más sin ningún formulario desde que se creó, y no solo en el día. Motivo: el conteo volvía a cero a medianoche y una campaña podía seguir activa con más de S/10 gastados y ningún resultado. Se mantiene la pausa por S/10 en el día. Meta no cambia.

## 2026-12-22 11:18 — Revisión completa de piezas, solo a pedido

**Nuevo**
- `reglas/revision-completa-de-piezas.md`: todas las reglas para revisar flyers y videos. Se usa solo cuando la persona usuaria lo pide y para ese pedido; las tareas programadas nunca la usan.

**Modificado**
- `reglas/revision-antes-de-publicar.md`: queda con el uso de las piezas tal cual y los controles de los textos, con los mismos números.
- `CLAUDE.md`, `paraElUsuario.md` y skills `crear-campana`, `tiktok-crear-campana` y `cambios-proyecto`: citan el documento que corresponde.

## 2026-12-22 11:13 — Las piezas ya no se revisan por dentro

**Modificado** (decisión de la persona usuaria)
- Las tareas publican lo que hay en la carpeta del grupo: eligen lo más reciente y distinto, sin abrir los flyers ni revisar los videos. El contenido y la autorización de rostros los comprueba quien sube la pieza. Motivo: ahorrar tiempo y tokens.
- `reglas/revision-antes-de-publicar.md`: sección "Piezas"; los controles conservan su número y se aplican a los textos. Siguen los duplicados, ahora solo por tamaño en bytes.
- Skills `crear-campana`, `reemplazar-campana`, `tiktok-crear-campana`, `tiktok-reemplazar-campana` y `cambios-proyecto`, y `paraElUsuario.md`. Si la plataforma rechaza una pieza, se usa la siguiente.
- `reglas/aprobacion-y-gasto.md` (punto 7): la espera de pieza ya no depende de una revisión.

## 2026-12-22 11:00 — TikTok: formularios de cuatro grupos

**Modificado**
- `marcas/stpol.md`, `marcas/santa-fe.md` y `marcas/cintdel.md`: formularios de TikTok `ACTIVO` entregados por la persona usuaria para Stpol `presencial`, SantaFe `titulacion` y `certificacion`, y Cintdel `general`. Faltan los de `convalidacion` (Stpol y SantaFe).
- `config/estandar-tiktok-formulario.md`: TikTok rechaza los flyers cuadrados en el carrusel.
- `paraElUsuario.md`: qué grupos esperan formulario.

## 2026-12-22 08:15 — 2 flyers por campaña

**Modificado** (decisión de la persona usuaria)
- Cada campaña lleva 2 flyers en vez de hasta 4. En Meta, 2 anuncios (uno por flyer); en TikTok, un anuncio con un carrusel de 2. Motivo: con S/20 diarios, 4 anuncios reciben muy poco gasto cada uno, y así alcanzan más flyers para las otras campañas del grupo y los reemplazos. Si solo hay 1 flyer, se mantiene lo de antes.
- Skills `crear-campana`, `reemplazar-campana`, `tiktok-crear-campana` y `tiktok-reemplazar-campana`; los tres estándares; `reglas/aprobacion-y-gasto.md` (punto 7) y `paraElUsuario.md`.
- Skills `crear-campana` y `tiktok-crear-campana`: al elegir piezas de formulario se aplica el punto 9 de `reglas/aprobacion-y-gasto.md` (flyers distintos en cada campaña del grupo), que esos pasos no mencionaban.
- Las campañas ya creadas no cambian.

## 2026-12-21 12:53 — TikTok: revisión y reemplazo cada 45 minutos

**Modificado**
- Pedido de la persona usuaria: la revisión y el reemplazo de TikTok corren cada 45 minutos, no cada 30. Una tarea en la nube corre como mucho una vez por hora, así que ahora son cuatro tareas de revisión (:02 y :47 de una hora, :32 de la siguiente y :17 de la otra, y se repite cada 3 horas) y cuatro de reemplazo, 11 minutos después de cada revisión. Las dos de cada tipo que ya existían se reprogramaron y se crearon dos más de cada una. Ninguna coincide con los minutos de Meta.
- `reglas/aprobacion-y-gasto.md` (sección TikTok, horario), `CLAUDE.md`, `paraElUsuario.md` y las descripciones de las skills `tiktok-revisar-costos` y `tiktok-reemplazar-campana`.

## 2026-12-21 12:47 — TikTok: tareas en la nube

**Nuevo**
- Cinco tareas de TikTok en la nube (fuera del repositorio), con los conectores TikTok for Business y Google Drive: `tiktok-revisar-costos-05` y `-35` y `tiktok-reemplazar-campana-15` y `-45` con Sonnet, y `tiktok-verificar-conexion-diaria` (8:05 de Lima) con Haiku.

**Modificado**
- `CLAUDE.md`, `paraElUsuario.md` y skill `cambios-proyecto`: las tareas de TikTok ya existen. Las de Meta siguen en la nube pero apagadas: la persona usuaria pidió no crearlas ni reactivarlas todavía. Esto corrige la entrada de las 12:41, que daba por decidido pasar Meta a la nube.

## 2026-12-21 12:41 — TikTok: lo aprendido en la primera campaña; tareas a la nube

**Modificado**
- `config/estandar-tiktok-formulario.md`: TikTok aceptó `LEAD_GENERATION`, S/20 diarios y un carrusel de 4 flyers. El `material_name` es uno por carrusel (`AD01 <ID> | AD02 <ID> …`), no por imagen. Música solo de la biblioteca comercial de TikTok (`sources: SYSTEM`), con licencia para anuncios en TikTok. Con un solo flyer no hay música recomendada: se busca por palabra.
- Skills `tiktok-crear-campana` y `tiktok-reemplazar-campana`: el mismo ajuste del `material_name`, más la música y la `ad_configuration` completa.
- Skill `cambios-proyecto`: decisión de la persona usuaria: Meta y TikTok corren en la nube leyendo `main`, con Sonnet en revisión y reemplazo y Haiku en la verificación de conexión. Al crear las de la nube se apagan las tareas locales de Meta.

## 2026-12-21 12:31 — TikTok: decisiones del estándar y primer formulario

**Modificado** (decisiones de la persona usuaria)
- `config/estandar-tiktok-formulario.md`: solo ubicación TikTok; comentarios permitidos; sin creatividades por IA; mejoras solo de imagen (`IMAGE_QUALITY`, `IMAGE_RESIZE`); sin traducción ni doblaje; botón `7721811008695700486` ("Registrarse" y "Más información"), creado en TikTok para esto. Ya no tiene nada por decidir.
- `marcas/stpol.md`: formulario de TikTok `7720425254132351252` (general) pasa a `ACTIVO`.
- `paraElUsuario.md`: decisiones y qué grupo está listo.

## 2026-12-21 12:18 — TikTok: estructura para formularios, separada de Meta

**Nuevo** (pedido de la persona usuaria: duplicar la automatización de Meta para TikTok, con tareas separadas, mismos límites, mismos flyers, solo formularios, una sola cuenta de TikTok para todas las marcas)
- `config/estandar-tiktok-formulario.md`: estándar de TikTok (Smart+, `LEAD_GENERATION`, formulario instantáneo, S/20 diarios dinámicos en el grupo de anuncios, Perú 18+ automático, cuenta `@instituto_stpol`, carrusel con música). Ubicaciones, comentarios y mejoras automáticas quedan `POR DECIDIR`; el botón, `POR COMPLETAR`.
- Sección **TikTok** en las 7 configuraciones de formulario `ACTIVA`: textos de hasta 100 caracteres sin emojis ni número, y segmentación con IDs de TikTok en Stpol presencial (Ayacucho) y SantaFe titulación (departamentos).
- Tabla **TikTok** en `config/indice.md`; "Formularios de TikTok" en las tres fichas y en `plantillas/ficha-marca.md` (Stpol general `7720425254132351252` `POR CONFIRMAR`; los demás `POR COMPLETAR`).
- Sección **TikTok** en `reglas/aprobacion-y-gasto.md`: mismas reglas; formularios = `conversion`; marca por nombre de campaña o, si no, del grupo de anuncios; presupuesto en el grupo de anuncios; revisión :05/:35 y reemplazo :15/:45; nunca leer los formularios recibidos.
- Skills `tiktok-crear-campana`, `tiktok-revisar-costos`, `tiktok-reemplazar-campana` y `tiktok-verificar-conexion`.
- Drive: `Registro de tareas` dividido en `Facebook` y `TikTok`. Las 8 subcarpetas de Meta se movieron a `Facebook` (conservan su ID, las tareas de Meta siguen igual); `Reporte-Area` queda en la raíz (Drive no permite moverla con el conector). En `TikTok`: `Revisión de costos` y `Conexión TikTok`.

**Modificado**
- `CLAUDE.md`: cuenta de TikTok, nombres de TikTok, estándar de TikTok en el orden de lectura y tablas de `Registro de tareas` (Facebook y TikTok).
- `plantillas/config-campana.md` y `plantillas/textos-anuncio.md`: cómo escribir la sección y los textos de TikTok.
- `paraElUsuario.md` y skill `cambios-proyecto`: TikTok y la nueva estructura de Drive.

## 2026-12-17 12:55 — Prioridad del costo acumulado sobre los topes

**Nuevo** (decisión de la persona usuaria: "se prioriza el costo por resultado", opción A)
- `reglas/aprobacion-y-gasto.md` (tope, sin formularios y punto 4e), `.claude/skills/revisar-costos/SKILL.md` y `paraElUsuario.md`: antes de pausar por el tope de S/5 o por S/10 sin formularios, se mira el costo por formulario acumulado desde la creación de la campaña. Si es ≤ límite de su marca, no se pausa por el tope y se juzga normal al gastar S/20. El corte, la escalera y el cierre por sobre corte no cambian. Motivo: el 2026-12-17 se pausó `Stpol-Formulario-20261210-general-01` (120 resultados) por S/4.09 con 1 formulario en la mañana.

## 2026-12-17 12:16 — Sin formularios vuelve a S/10

**Modificado** (decisión de la persona usuaria: "mejor cambiale a 10 como estaba")
- `reglas/aprobacion-y-gasto.md`, `.claude/skills/revisar-costos/SKILL.md` y `paraElUsuario.md`: la pausa de una campaña sin formularios vuelve a S/10 gastados en el día. Con esto, los dos topes quedan como estaban antes de las 09:57 (S/5 por formulario y S/10 sin formularios).

## 2026-12-17 10:53 — Tope por formulario vuelve a S/5

**Modificado** (decisión de la persona usuaria: "3.5 mejor ponle a 5")
- `reglas/aprobacion-y-gasto.md`, `.claude/skills/revisar-costos/SKILL.md` y `paraElUsuario.md`: el tope de costo por formulario vuelve a S/5. Sigue en S/5 la pausa de una campaña sin formularios (cambio de las 09:57).

## 2026-12-17 09:57 — Topes de formulario más bajos

**Modificado** (decisión de la persona usuaria: "el tope de 5 soles bajale a 3.50 y el tope de 10 soles bajale a 5")
- `reglas/aprobacion-y-gasto.md` (tope y sin formularios, punto 4e), `.claude/skills/revisar-costos/SKILL.md` (cierre de ayer y resumen) y `paraElUsuario.md`: el tope de costo por formulario pasa de S/5 a S/3.50, y la pausa de una campaña sin formularios pasa de S/10 a S/5 gastados en el día. No cambian el gasto nuevo de S/10 entre revisiones (4b) ni el piso de +S/10 (4d).

## 2026-12-14 11:11 — Cinco campañas en Stpol general

**Modificado** (decisión de la persona usuaria: "vamos a mantener 5 formularios en stpol general")
- `reglas/aprobacion-y-gasto.md` (punto 9) y `paraElUsuario.md`: Stpol `general` mantiene cinco campañas de formulario; los demás grupos siguen con tres.

## 2026-12-14 10:50 — SantaFe convalidación activa, con el estándar

**Modificado** (decisión de la persona usuaria)
- `config/indice.md`: `SantaFe-config-convalidacion-formulario.md` pasa a `ACTIVA`.
- `config/SantaFe-config-convalidacion-formulario.md`: se quita la excepción de presupuesto (S/40 en el conjunto). Usa el estándar de formulario: S/20 en la campaña.
- `paraElUsuario.md`: grupos con formulario activo.

## 2026-12-14 10:37 — Formulario de SantaFe convalidación

**Modificado** (datos de la persona usuaria)
- `marcas/santa-fe.md`: formulario `SYSTEM SANTA FE CONVALIDACION TITULACION` (`1839212350697045`), `ACTIVO` para `convalidacion`. Pendiente del número de Mayra en los flyers, resuelto: los flyers actuales imprimen 976 344 774.
- `config/SantaFe-config-convalidacion-formulario.md`: nota de "Revisar antes de usar" actualizada. La configuración sigue `INACTIVA` hasta que la persona usuaria decida activarla. Su excepción de presupuesto (S/40 en el conjunto) no coincide con el estándar actual (S/20 en la campaña).

## 2026-12-14 09:42 — Pausa con S/10 gastados sin formularios

**Modificado** (decisión de la persona usuaria)
- `reglas/aprobacion-y-gasto.md` (presupuesto automático y punto 4e), skill `revisar-costos` y `paraElUsuario.md`: una campaña sin formularios se pausa y se reemplaza al gastar S/10 o más en el día, en cualquier revisión y fase. Hace 11 minutos se había quitado la pausa por S/5 sin formularios, lo que la dejaba gastar hasta S/20; este es el punto medio. El tope de S/5 sigue solo para el costo por resultado.

## 2026-12-14 09:31 — El tope de S/5 solo mira el costo por resultado

**Modificado** (decisión de la persona usuaria: "lo que nos importa son los costos por resultado")
- `reglas/aprobacion-y-gasto.md` (tope de S/5 y punto 4e), skill `revisar-costos` y `paraElUsuario.md`: ya no se pausa por gastar más de S/5 sin formularios. El tope solo se aplica cuando hay al menos 1 formulario y el costo pasa de S/5. Una campaña sin formularios se pausa al llegar a S/20 gastados (sobre corte), como antes.

## 2026-12-14 09:19 — Todos los formularios activos y cierre del día anterior

Motivo: el 2026-12-13, desde las 08:30, las tareas se cortaron porque se agotó el límite de uso semanal de Claude, y volvieron el 2026-12-14 a las 06:00. Varias campañas de formulario pasaron el tope de S/5 o el corte (por ejemplo, Stpol-Formulario-20261213-presencial-01 con S/13.83 por formulario). A medianoche los datos se reiniciaron y la revisión, que solo mira el día de hoy, ya no las juzgaba.

**Modificado** (decisiones de la persona usuaria)
- `reglas/aprobacion-y-gasto.md`:
  - Alcance del presupuesto automático: todas las campañas de formulario activas, del sistema y del equipo (antes, solo las del sistema, decisión del 2026-12-07).
  - Nuevo punto 4e, **cierre del día anterior**: la primera revisión del día que funcione pausa y manda a reemplazo lo que ayer pasó el tope de S/5, o gastó S/20 o más sobre el corte o sin formularios.
  - Texto de la suspensión de WhatsApp ajustado.
- Skill `revisar-costos`: el mismo alcance y el paso del cierre. El cierre se marca en el documento con `CIERRE DEL DÍA ANTERIOR: <fecha>`, para no repetirlo.
- `CLAUDE.md` y `paraElUsuario.md`: lo mismo.
- Tareas en la nube de los :00 y :30: instrucciones con el nuevo alcance (antes limitaban al formato `Marca-Formulario-…`).

## 2026-12-12 09:43 — Nombres permitidos en piezas, flyer repetido y reintento por falta de pieza

Motivo: los tres reemplazos de Cintdel general del 2026-12-11 no se crearon porque su única pieza muestra un certificado con el nombre de una persona. Cintdel quedó sin campañas de formulario activas.

**Modificado** (decisiones de la persona usuaria)
- `reglas/revision-antes-de-publicar.md`, regla 6: se permiten los nombres de personas, porque la persona que aparece ya lo confirmó, y los certificados, diplomas o constancias que emite la marca. Siguen prohibidos los documentos de identidad, números de documento, direcciones y firmas. Los rostros siguen necesitando autorización.
- Skill `reemplazar-campana`:
  - Elige las piezas por uso: primero las nuevas y las menos usadas, contadas en Meta por el ID de Drive del nombre del anuncio. No se usa un documento aparte.
  - Si repite las piezas de la campaña pausada, el título del documento lleva `FLAYER REPETIDO`.
  - Si ninguna pieza pasa la revisión, el título dice `NO CREADO - ESPERA PIEZA`. Las tareas de :10 y :40 lo reintentan durante 7 días, apenas haya una pieza válida. Los demás `NO CREADO` no se reintentan.
- `reglas/aprobacion-y-gasto.md`, punto 7, y `paraElUsuario.md`: lo mismo.

## 2026-12-11 11:47 — Reporte de áreas (Deysi y Aníbal)

**Nuevo** (pedido de la persona usuaria, a partir de su procedimiento de informes)
- Skill `reporte-areas`: cada día a las 9:00 crea `Reporte Deysi`, `Reporte Aníbal` y `Reporte general` en `Registro de tareas / Reporte-Area`, **por grupo** (no por asesor). Usa el consumo diario de Meta, los PDF de pagos de `Descargas De Meta ads` (encabezado y bloques por campaña, leídos con Drive) y el documento `Pagos BCP`. El acumulado va desde el día 1 del mes. El día 1 crea además el cierre del mes anterior (`Cierre Deysi`, `Cierre Aníbal`, `Cierre general`).
- `.claude/skills/reporte-areas/asignacion.md`: grupo y equipo de cada campaña (decisiones de la persona usuaria del 2026-12-11). Aníbal solo tiene SantaFe convalidación y Stpol convalidación; todos los demás grupos son de Deysi. SantaFe titulación también se llama "santa fe virtual" o "santa fe general". Ana María no está activa.
- Sin base histórica anterior al control diario: no hace falta conciliar los pagos del 01 al 05/12.
- `Pagos BCP`: una línea por cargo, `AAAA-MM-DD | monto BCP`. Se une a los PDF por la fecha de pago (formato elegido por la persona usuaria).
- La carpeta de comprobantes de pago de la persona usuaria, dentro de `Reporte-Area`, no se abre ni se lista (`CLAUDE.md` y skill).
- Horario: la tarea revisa a las 9, 11, 13, 15, 17 y 19 h (`0 0,14,16,18,20,22 * * *` UTC). Crea los reportes una vez al día, cuando hay un PDF subido hoy o `Pagos BCP` cambió hoy. Si no, espera a la siguiente revisión; a las 19 h los crea siempre (paso 0 de la skill). Tarea renombrada a `reporte-areas-9-a-19`.
- Formato de los reportes: HTML convertido a documento de Google, con tablas, colores y totales en negrita, y sin celdas combinadas (aprobado por la persona usuaria a partir de un ejemplo).
- Tarea en la nube `reporte-areas-0900`.

**Modificado**
- `CLAUDE.md`: fila de `Reporte-Area` con los IDs de sus subcarpetas.
- `reglas/aprobacion-y-gasto.md`: dónde crea y qué lee el reporte de áreas (solo lectura en Meta).
- `paraElUsuario.md`: carpetas y qué sube o escribe la persona usuaria.

## 2026-12-11 09:38 — La revisión publica sus propios cambios de presupuesto

**Modificado** (decisión de la persona usuaria)
- El conector de Meta está en modo borrador: un cambio de presupuesto queda como borrador hasta publicarlo (las pausas se aplican directo).
- Skill `revisar-costos`: si un cambio de presupuesto vuelve con `is_draft: true`, la revisión publica solo ese cambio con `ads_activate_entity` (`object_ids` = esa campaña, `publish_as_active: false`). Después comprueba en Meta el valor nuevo; si no quedó, anota `PRESUPUESTO NO APLICADO`. Sigue prohibido activar, reactivar o publicar otros borradores.
- `reglas/aprobacion-y-gasto.md` ("Sin pedir permiso"): lo mismo.
- Tareas en la nube de los :00 y :30: instrucciones con el mismo permiso y la misma prohibición.

## 2026-12-11 09:15 — Tope de S/5 por formulario

**Nuevo**
- `reglas/aprobacion-y-gasto.md`: tope de S/5 para todas las marcas (decisión de la persona usuaria). Si el costo por formulario del día pasa de S/5, o la campaña gastó más de S/5 sin formularios, se pausa y se reemplaza en cualquier revisión, sin esperar el gasto mínimo de S/20.

**Modificado**
- Skill `revisar-costos` (se mira antes que las demás reglas) y `paraElUsuario.md`.

## 2026-12-11 09:05 — Presupuesto inicial S/20 y piso mientras está mala

**Modificado** (decisiones de la persona usuaria del 2026-12-11)
- `config/estandar-formulario.md`: presupuesto inicial de S/50 a S/20 (`daily_budget: 2000`).
- `reglas/aprobacion-y-gasto.md`:
  - gasto mínimo para juzgar: S/20 en todas las fases (antes S/50);
  - subidas sin cambio: +S/25 la primera y +S/50 las siguientes, como montos fijos;
  - punto 4d nuevo, piso mientras está mala: el presupuesto es el mayor de: el calculado, S/20 y gastado hoy + S/10. Reemplaza a "si lo gastado alcanzó la base, el presupuesto es lo gastado". El día nuevo tampoco baja de S/20.
- Skills `revisar-costos` y `reemplazar-campana` y `paraElUsuario.md`: los mismos valores.
- Meta (aprobado por la persona usuaria): las 15 campañas de formulario activas del 2026-12-10 pasaron de S/50 a S/20 al día.

## 2026-12-11 08:52 — Reemplazo a los :10 y :40, sin documentos vacíos

**Nuevo**
- Tarea en la nube `reemplazar-campana-40 (formularios pausados)`, igual a la de los :10.

**Modificado**
- Tarea en la nube del reemplazo: de los :45 a los :10, renombrada `reemplazar-campana-10 (formularios pausados)`. Así cada reemplazo sale unos 10 minutos después de cada revisión (:00 y :30).
- Skill `reemplazar-campana`: si no hay pendientes no deja documento en Drive; antes de crear, comprueba en Meta que otra ejecución no haya creado ya el reemplazo.
- `CLAUDE.md`, `reglas/aprobacion-y-gasto.md` (punto 7), `paraElUsuario.md` y skill `cambios-proyecto`: nuevos horarios.

## 2026-12-10 09:24 — Stpol general con formulario

**Nuevo**
- `config/Stpol-config-general-formulario.md` (`ACTIVA`), tomada de `YANI-FORMULARIO-STPOL-TODOS`.

**Modificado**
- `marcas/stpol.md`: el formulario SYSTEM STPOL VIRTUAL (`1390534456347484`), también llamado "STPOL TODOS" o "general", queda para los grupos `virtual, general`.
- `config/indice.md`: fila de la nueva configuración.

## 2026-12-10 08:45 — Solo formularios: configuraciones nuevas

**Nuevo**
- `config/SantaFe-config-titulacion-formulario.md` y `config/SantaFe-config-certificacion-formulario.md` (`ACTIVA`).

**Modificado**
- `config/indice.md`: configuraciones de asesor (WhatsApp) `INACTIVA`; `Cintdel-config-general-formulario.md` `ACTIVA`.
- `config/Cintdel-config-general-formulario.md`: oferta según el flyer del 2026-12-05 (inscripción S/20, pensión S/30).
- `marcas/santa-fe.md`, `reglas/aprobacion-y-gasto.md` y `paraElUsuario.md`: por decisión de la persona usuaria, no se crean ni activan campañas de WhatsApp.
- Tareas en la nube encendidas: revisión de costos (:00 y :30), reemplazo (:45) y verificación de conexión (diaria).

## 2026-12-07 14:05 — Solo formularios del sistema

**Modificado**
- Por decisión de la persona usuaria, solo se trabaja con campañas de formulario creadas por este sistema (`Marca-Formulario-AAAAMMDD-grupo-NN`).
- `reglas/aprobacion-y-gasto.md`: pausa automática por costo de WhatsApp suspendida; el alcance del presupuesto automático queda en los formularios del sistema.
- Skill `revisar-costos`: solo formularios del sistema; paso de WhatsApp suspendido.
- `CLAUDE.md` y `paraElUsuario.md`: actualizados.
- Tareas en la nube de los :00 y :30: limitadas a formularios del sistema.

## 2026-12-07 13:58 — Inicio de la automatización

**Nuevo**
- Skill `reemplazar-campana`: crea y publica el reemplazo de las campañas de formulario pausadas. Es la única tarea programada que crea campañas. Corre cada hora, a los :45.
- Tareas en la nube:
  - revisión a los :00 (formularios);
  - revisión a los :30 (WhatsApp y formularios);
  - reemplazo a los :45;
  - reporte diario a las 23:30, en la subcarpeta nueva `Reporte diario` de `Registro de tareas` (agregada a `CLAUDE.md`, `paraElUsuario.md` y la skill `reporte-diario`).

**Modificado**
- `reglas/aprobacion-y-gasto.md`:
  - Presupuesto automático desplegado. La bajada se aplica a lo que le queda por gastar hoy (opción 1); el día siguiente arranca con el 50 % o el 40 % de la base.
  - Una revisión solo cuenta con S/10 de gasto nuevo. Se usa el mínimo de Meta si el presupuesto queda debajo.
  - El estado de cada campaña se guarda en el documento de revisión.
  - El presupuesto se cambia en la campaña o, si está en los conjuntos, en proporción.
  - La pausa automática por costo queda solo para WhatsApp.
  - Permisos actualizados para los cambios de presupuesto y el reemplazo.
- Skill `revisar-costos`: implementa el presupuesto automático de formularios y la tabla de estado en Drive.
- `CLAUDE.md`, `paraElUsuario.md` y skill `cambios-proyecto`: horarios de las tareas nuevas.

## 2026-12-07 13:33 — Flujo final del presupuesto automático de formularios

**Modificado**
- `reglas/aprobacion-y-gasto.md`, sección "Presupuesto automático (formularios)":
  - Corte = límite × 1.5 (Stpol 1.65, SantaFe 2.70, Cintdel 1.35). Se quitó la columna "objetivo", porque era igual al límite.
  - Se juzga al gastar los S/50 iniciales, no S/30.
  - En la prueba, una campaña "mala" tiene una revisión más antes de pausarse.
  - Bajada en escalera en crecimiento: 50 %, luego 40 % del presupuesto previo, y pausa a la tercera revisión mala seguida. Al mejorar vuelve a subir de inmediato.
  - Las campañas existentes entran en crecimiento.
  - El reemplazo usa otros flyers o texto, con la misma oferta.
  - Al desplegarse, para formularios reemplaza a la pausa automática por costo.
- `paraElUsuario.md`: resumen actualizado.

## 2026-12-07 12:46 — Presupuesto automático de formularios (definido, no desplegado)

**Nuevo**
- `reglas/aprobacion-y-gasto.md`: sección "Presupuesto automático (formularios)", con fases de prueba, crecimiento, bajada y pausa, revisión cada 30 minutos. No la ejecuta ninguna skill ni tarea todavía. Quedan valores POR DEFINIR.
- `paraElUsuario.md`: resumen para personas.
- Objetivo = límite por marca (SantaFe 1.80, Stpol 1.10, Cintdel 0.90), confirmado por la persona usuaria.
- Decisiones: presupuesto inicial S/50 (subidas de +S/25 y +S/50), sin topes, dos tareas de revisión (:00 y :30) y una tarea que crea la campaña de reemplazo, tres campañas por grupo con flyers y textos distintos.

## 2026-12-07 11:45 — Grupo de cada formulario

**Modificado**
- `marcas/santa-fe.md`: `SYSTEM SANTA FE TITULACION-P` para `titulacion` y `SYSTEM SANTA FE FORMACION CONTINUA` para `certificacion`, ambos `ACTIVO`. Esos grupos aún no tienen configuración de formulario.
- `marcas/cintdel.md`: `SYSTEM CINTDEL VIRTUAL` para `general`, `ACTIVO`. Se quitó el pendiente de subir flyers: `Cintdel/general` ya tiene una imagen (subida el 2026-12-05).
- `marcas/stpol.md`: `SYSTEM STPOL VIRTUAL` para el grupo nuevo `virtual`, `ACTIVO`. Falta su subcarpeta en Drive y su configuración.

## 2026-12-07 11:30 — Revisión de costos en espera y videos solo a pedido

**Modificado**
- Rutina `revisar-costos-cada-hora`: desactivada hasta que la persona usuaria indique el inicio de la automatización; al activarse correrá a los :30 de cada hora. Lo explican `CLAUDE.md`, `reglas/aprobacion-y-gasto.md` y `paraElUsuario.md`.
- Skill `crear-campana` y `paraElUsuario.md`: se usan solo imágenes (de 1 a 4); los videos solo cuando la persona usuaria lo pide.
- `config/Stpol-config-presencial-formulario.md`: solo Ayacucho, sin ampliación de ubicación (`geo`) por Advantage+.

## 2026-12-07 10:59 — Formularios propios por marca y revisión de costos cada hora

**Modificado**
- Fichas `marcas/stpol.md`, `marcas/santa-fe.md` y `marcas/cintdel.md`: se registran los 6 formularios que entregó la persona usuaria. Stpol presencial (`4777118992536847`) y Stpol convalidación (`1493996942665697`) quedan `ACTIVO`. Stpol virtual, SantaFe titulación-P, SantaFe formación continua y Cintdel virtual quedan `POR CONFIRMAR` hasta saber su grupo.
- `config/indice.md`: `Stpol-config-presencial-formulario.md` y `Stpol-config-convalidacion-formulario.md` pasan a `ACTIVA`.
- `config/estandar-formulario.md`: cada marca usa sus propios formularios.
- Revisión de costos cada hora en lugar de cada 2 horas: `reglas/aprobacion-y-gasto.md`, `CLAUDE.md`, skills `revisar-costos` y `cambios-proyecto` y `paraElUsuario.md`. La rutina pasó a llamarse `revisar-costos-cada-hora` (minuto 57 de cada hora).

**Eliminado**
- El formulario compartido `956981943758563` de las tres fichas: Meta lo rechazó como formulario no válido. SantaFe `convalidacion` y Cintdel `general` quedan sin formulario.

## 2026-12-07 09:20 — Subcarpetas por tarea, verificación diaria e investigaciones

**Nuevo**
- En Drive, 7 subcarpetas dentro de `Registro de tareas`: Revisión de costos, Conexión Meta, Competencia, Mejores flyers, Horarios y regiones, Comparación con el sector y Recomendaciones de Meta.
- Skill `verificar-conexion`: comprueba cada día la conexión con Meta y cuenta los días desde la última conexión.
- Skill `investigar`: 5 investigaciones semanales de solo lectura.
- Rutinas `verificar-conexion-meta-diaria` y una rutina semanal por cada investigación.

**Modificado**
- `CLAUDE.md`: tabla de subcarpetas con sus IDs y fecha de la última conexión con Meta.
- `reglas/aprobacion-y-gasto.md`: cada tarea crea su documento en su subcarpeta; las investigaciones y la verificación solo leen.
- Skill `revisar-costos`: escribe en la subcarpeta `Revisión de costos`.
- Skill `cambios-proyecto` y `paraElUsuario.md`: explican las tareas y las subcarpetas.

**Eliminado**
- La rutina `recordatorio-reconectar-meta` quedó desactivada: la reemplaza la verificación diaria.

## 2026-12-07 09:15 — Aviso de reconexión y fin de Windsor

**Modificado**
- Skill `revisar-costos`: si el conector de Meta pide reconectarse o falla la autorización, el documento de Drive se titula `RECONECTAR META - Revisión …`.
- `paraElUsuario.md`: explica ese aviso y el recordatorio.
- Rutina `revisar-costos-cada-2-horas`: ya no usa Windsor.ai; solo Meta Ads y Google Drive.

**Nuevo**
- Rutina de un solo uso `recordatorio-reconectar-meta`: el 2027-02-04 comprueba el conector y deja un documento de recordatorio en `Registro de tareas`.

## 2026-12-07 09:08 — De Windsor.ai al conector oficial de Meta

**Modificado**
- `CLAUDE.md`: Meta Ads se usa con el conector oficial de Meta (`https://mcp.facebook.com/ads`). Solo la cuenta `593147022047303`; las demás que ve el conector no se usan hasta nuevo pedido.
- `reglas/aprobacion-y-gasto.md`: todo aplica solo a esa cuenta; al crear, se prepara como borrador y se publica activo.
- Skill `revisar-costos`: lee con `ads_get_ad_entities` (campaña, conjunto y anuncio, datos de hoy), distingue por ID y pausa con `ads_update_entity` (`status: PAUSED`).
- Skill `crear-campana`: crea en borrador con las herramientas de Meta, comprueba que el WhatsApp del asesor esté vinculado y publica activo con `ads_activate_entity`.
- Skill `reporte-diario` y `plantillas/config-campana.md`: leen con el conector de Meta.
- `config/estandar-asesor.md`, `config/estandar-formulario.md` y `config/SantaFe-config-convalidacion-formulario.md`: nombres de campos del conector de Meta.
- Skill `cambios-proyecto` y `paraElUsuario.md`: explican el conector y la cuenta única.

## 2026-12-05 10:07 — Asesores siempre en conversaciones

**Modificado**
- `config/estandar-asesor.md`: las campañas de asesor optimizan siempre para conversaciones (mensajes iniciados), nunca para compras por mensaje.
- `config/SantaFe-config-certificacion-asesor.md` y `config/Cintdel-config-general-asesor.md`: sin la excepción de compras por mensaje.
- En Meta: el conjunto de `SantaFe-AnaMaria-20261204-certificacion-01` pasó de compras por mensaje a conversaciones.

## 2026-12-05 09:47 — Registro en Drive en cada revisión

**Modificado**
- Skill `revisar-costos`: crea un documento `Revisión AAAA-MM-DD HH:MM - N pausadas` en cada revisión, aunque no pause nada o fallen los datos, para comprobar que la tarea corre.
- `reglas/aprobacion-y-gasto.md`, `CLAUDE.md` y `paraElUsuario.md`: lo explican.
- Rutina `revisar-costos-cada-2-horas`: permite un documento por revisión.

## 2026-12-05 09:39 — Crear campañas incluye activarlas

**Modificado**
- `reglas/aprobacion-y-gasto.md`: pedir crear campañas autoriza activarlas al terminar, si todo se creó sin errores. Reactivar lo pausado sigue requiriendo aprobación. La tarea programada nunca crea ni activa.
- Skill `crear-campana`: paso 12 activa campaña, conjunto y anuncios al final; el paso 9 lo exceptúa.
- `paraElUsuario.md`: explica el cambio.

## 2026-12-05 09:33 — WhatsApp de Ana María vinculado

**Modificado**
- `marcas/santa-fe.md`: el WhatsApp de Ana María ya está vinculado a la página; sale el pendiente. Sus dos campañas quedaron completas en Meta.

## 2026-12-04 13:21 — Nueva asesora de SantaFe y grupos activos

**Modificado**
- `marcas/santa-fe.md`: asesora `AnaMaria` (Ana María Mejía Núñez, 51938218486), grupos `titulacion` y `certificacion` como Rocío. Pendiente: su WhatsApp no está vinculado a la página de Facebook.
- `config/indice.md`: `SantaFe-config-titulacion-asesor.md` y `SantaFe-config-certificacion-asesor.md` pasan a `ACTIVA`.
- `config/SantaFe-config-titulacion-asesor.md`: precio anterior sin rayitas, como en Stpol general.

## 2026-12-04 13:09 — Stpol general activa

**Modificado**
- `config/indice.md`: `Stpol-config-general-asesor.md` pasa a `ACTIVA` para crear las primeras campañas (Carlos y Renato).
- `config/Stpol-config-general-asesor.md`: el precio anterior va sin rayitas ("Antes S/80, ahora S/30"), porque en Facebook `~~` se ve tal cual.

## 2026-12-04 13:03 — Registro de pausas en Drive

**Nuevo**
- Carpeta de Drive MARKETING DIGITAL / `Registro de tareas` (`1Cm74CK1aZlv07zDut376zH8iF9CJn3Ri`).

**Modificado**
- Skill `revisar-costos`: paso 6, crea un documento `Pausas AAAA-MM-DD HH:MM` en esa carpeta solo cuando pausó algo.
- `reglas/aprobacion-y-gasto.md`: permite crear ese documento sin pedir permiso; solo crear.
- `CLAUDE.md`: ID de la carpeta en "Dónde está cada cosa".
- `paraElUsuario.md` y skill `cambios-proyecto`: mencionan la carpeta y el conector de Drive.
- Rutina `revisar-costos-cada-2-horas`: agrega el conector Google Drive y permite solo crear un documento en esa carpeta.

## 2026-12-04 12:58 — Tarea programada creada y horas corregidas

**Nuevo**
- Rutina en la nube `revisar-costos-cada-2-horas` (`trig_01EeFtfw6W5RtFMz182WMb78`): ejecuta la skill `revisar-costos` con lo que está en `main` y el conector Windsor.ai, cada 2 horas desde las 13:57 de Lima. Solo puede leer datos y pausar.

**Modificado**
- Este historial: las entradas de hoy desde la de 10:27 estaban en hora UTC (Git Bash no aplica la zona de Lima); se pasaron a hora de Lima restando 5 horas.
- Skill `cambios-proyecto`: indica cómo obtener la hora de Lima en este equipo.

## 2026-12-04 12:35 — Pausa automática por costo

**Nuevo**
- `.claude/skills/revisar-costos/SKILL.md`: trae los datos del día de Meta, reconoce marca y tipo por el nombre y el objetivo, y pausa campaña, conjunto o anuncio (de arriba hacia abajo) cuando supera el límite. Nunca activa.

**Modificado**
- `reglas/aprobacion-y-gasto.md`: sección "Pausa automática por costo" con alcance (todas las campañas activas), límites por marca y tipo (WhatsApp: SantaFe 1.10, Stpol 0.70, Cintdel 0.60; formulario: SantaFe 1.80, Stpol 1.10, Cintdel 0.90) y gasto mínimo del día (S/20 WhatsApp, S/30 formulario). Reemplaza la alerta de S/2.50 y S/15. Reactivar sigue requiriendo aprobación.
- Skill `reporte-diario`: marca `PAUSAR` o `REVISAR` con los mismos límites.
- Skill `cambios-proyecto` y `paraElUsuario.md`: incluyen la pausa automática y la tarea programada.


## 2026-12-04 12:03 — Skill de cambios de proyecto

**Nuevo**
- `.claude/skills/cambios-proyecto/SKILL.md`: paso obligatorio antes de cambiar el repositorio. Lee todo el proyecto, explica sus capas y qué conceptos aparecen en varios archivos, y pide analizar, proponer, aplicar, verificar y registrar.

**Modificado**
- `CLAUDE.md`: indica usar `cambios-proyecto` antes de cualquier cambio.
- `paraElUsuario.md`: la skill aparece en el árbol.

## 2026-12-04 11:56 — Formulario compartido

**Modificado**
- Fichas de Stpol, SantaFe y Cintdel: el formulario `956981943758563`, el mismo de las 7 campañas de formulario activas, queda `ACTIVO` para los grupos de formulario de las tres marcas.
- `plantillas/ficha-marca.md`: cómo cambiar el formulario de un grupo (fila nueva `ACTIVO` y quitar el grupo de la anterior).
- Skill `crear-campana`: no crear si hay más de un formulario `ACTIVO` en el grupo; si Meta rechaza el ID, informar sin probar otro.
- `config/estandar-formulario.md`: indica que hoy se usa el formulario compartido.

## 2026-12-04 11:37 — Estándar de asesor y de formulario

**Nuevo**
- `config/estandar-asesor.md` y `config/estandar-formulario.md`: lo que se repetía en las 8 configuraciones (objetivo, presupuesto, puja, botón, página, segmentación base).

**Modificado**
- Las 8 configuraciones: solo origen, oferta, revisar, excepciones al estándar, título y texto (312 líneas menos). Excepciones: segmentación en Stpol `general`, Stpol `presencial` y SantaFe `titulacion`; compras por mensaje en SantaFe `certificacion` y Cintdel asesor; presupuesto en el conjunto en SantaFe `convalidacion`.
- Textos de formulario de Stpol `convalidacion`, Stpol `presencial` y SantaFe `convalidacion`: terminan con "¡Completa el formulario…!" (regla 9).
- Stpol `general`: título "¡Estudia con solo S/45 al mes!".
- Cintdel asesor: "primera pensión S/30", como el flyer; título "¡Certifícate en corto tiempo!".
- SantaFe `convalidacion` desbloqueado. `reglas/aprobacion-y-gasto.md`: las ofertas son referenciales y no bloquean, pausan ni cancelan.
- Regla 8 y skill `crear-campana`: los flyers pueden repetirse; con menos de 4 se usan los que haya; lee el estándar y aplica las excepciones.
- Fichas: autorizaciones tomadas de flyers y anuncios publicados; ID de formulario por confirmar (`956981943758563`).
- `CLAUDE.md`, `config/indice.md`, `plantillas/config-campana.md` y `paraElUsuario.md`: explican el estándar.

## 2026-12-04 10:27 — Cursos tomados de los flyers del 3 de diciembre

**Modificado**
- `marcas/cintdel.md`: 8 cursos, nombre, lema y autorización por confirmar, tomados del flyer de sus dos campañas.
- `marcas/stpol.md`: cursos confirmados con 9 flyers; variantes del nombre ("Instituto Superior Empresarial") y del convenio con UGEL Huamanga anotadas como `POR CONFIRMAR`. Sale el pendiente de Mayra: es de SantaFe.
- `marcas/santa-fe.md`: los 7 programas de titulación también son de `convalidacion`; motivo del bloqueo de `convalidacion` explicado en pendientes.
- Pendiente en Stpol y SantaFe: los flyers de convalidación imprimen el celular de Mayra, no el número de la marca.

## 2026-12-04 10:13 — Números de marca, campañas de formulario y Cintdel asesor

**Nuevo**
- `config/Cintdel-config-general-asesor.md`: de `YANI-SUSAN-CINTDEL-TODOS`, para que Susana tenga campaña propia.

**Modificado**
- Fichas: números de marca confirmados (Stpol 987 289 910, SantaFe 941 493 113, Cintdel 941 092 442; certificaciones, convalidaciones y UGEL 976 344 774). Carlos vuelve a `ACTIVO`.
- Campañas de formulario: una sola por formulario, `Marca-Formulario-AAAAMMDD-grupo-NN`, con el número de la marca en el texto. Actualizados las 4 configuraciones de formulario, la skill `crear-campana`, `CLAUDE.md`, `config/indice.md` y `paraElUsuario.md`.

## 2026-12-04 09:45 — Asesores confirmados

**Modificado**
- `marcas/stpol.md`: Alex, Renato y Milagros `ACTIVO`; Carlos `INACTIVO` (no está en la lista); Lidia sale de Stpol.
- `marcas/santa-fe.md`: Lidia, Yenifer, Rocío, Ángel, Inés y Mayra `ACTIVO`; sale AngelaAcevedo.
- `marcas/cintdel.md`: Susana `ACTIVO`.
- Fichas y `plantillas/ficha-marca.md`: columna Nombre completo en asesores.
- Grupos de cada asesor tomados de sus campañas en Meta.

## 2026-12-04 09:26 — Referencias elegidas con los resultados del 3 de diciembre

**Nuevo**
- `config/Stpol-config-general-asesor.md`: de `PAOLO-MILAGROS-STPOL-TODOS-02` (S/0.53 por conversación). El grupo `general` no tenía configuración.
- `config/SantaFe-config-convalidacion-formulario.md`: de `YANI-FORMULARIO-SANTA FE-CONVALIDACIONES - TITULACIONES`, única del grupo. El grupo sigue bloqueado.

**Reemplazado**
- `config/SantaFe-config-titulacion-asesor.md`: ahora de `PAOLO-ANGEL-SANTA-FE-TODOS-2` (S/1.15), en lugar de `PAOLO-INES-SANTA-FE-TODOS-1` (S/2.58).
- `config/SantaFe-config-certificacion-asesor.md`: ahora de `PAOLO-ANGEL-SANTA-FE-TODOS-3-CERTIFICATE` (S/2.46), en lugar de `PAOLO-INES-SANTA-FE-TODOS-3-CERTIFICATE` (S/8.70).

**Modificado**
- Configuraciones conservadas (Stpol presencial y convalidación, Cintdel general): resultado del 3 de diciembre y motivo.
- `config/indice.md`, `marcas/stpol.md`, `marcas/santa-fe.md`, `paraElUsuario.md`, `plantillas/config-campana.md`.

## 2026-12-03 12:58 — Tipo en el nombre de las configuraciones

**Modificado**
- Nombre de las configuraciones: `NombreMarca-config-grupo-tipo.md`, con tipo `asesor` (WhatsApp del asesor) o `formulario` (formulario de Meta).
- Renombradas: `Stpol-config-convalidacion-formulario.md`, `Stpol-config-presencial-formulario.md`, `Cintdel-config-general-formulario.md`, `SantaFe-config-titulacion-asesor.md`, `SantaFe-config-certificacion-asesor.md`.
- `config/indice.md`: columna Tipo y regla de nombres.
- `plantillas/config-campana.md`, `.claude/skills/crear-campana/SKILL.md`, `marcas/cintdel.md`, `paraElUsuario.md`: nuevos nombres.

## 2026-12-03 12:45 — Correcciones, reglas nuevas y formularios por marca

**Nuevo**
- Sección **Formularios** en las fichas de marca y en `plantillas/ficha-marca.md` (enlace, ID, grupos, estado). Las secciones siguientes se renumeraron.
- `reglas/revision-antes-de-publicar.md`: texto y botón piden la misma acción; nombre de marca bien escrito; frases de urgencia permitidas; menciones a entidades solo si figuran en la ficha; solo se valida el precio actual.
- `reglas/aprobacion-y-gasto.md`: sección para las reglas de cierre o desactivación, por definir.

**Modificado**
- `config/Stpol-config-convalidacion.md` y `config/Stpol-config-presencial.md`: "SPOL" corregido a "STPOL".
- `config/SantaFe-config-certificacion.md`: "completa el formulario" cambiado a "escríbenos por WhatsApp".
- Configuraciones de formulario: toman el formulario de la ficha de la marca; ya no les falta el ID.
- `config/indice.md`, `.claude/skills/crear-campana/SKILL.md`, `plantillas/config-campana.md`, `CLAUDE.md`, `paraElUsuario.md`: adaptados.

## 2026-12-03 12:24 — Configuraciones desde cinco campañas de referencia

**Nuevo**
- `config/Stpol-config-convalidacion.md`, `config/Stpol-config-presencial.md`, `config/Cintdel-config-general.md`: de formulario; incompletas, falta el ID del formulario.
- `config/SantaFe-config-titulacion.md`, `config/SantaFe-config-certificacion.md`: de WhatsApp.

**Eliminado por la persona usuaria**
- Configuraciones anteriores, entre ellas `Stpol-config-general.md` y `Stpol-config-regional.md`. Siguen en el commit `66eac70`.

**Modificado**
- `config/indice.md`: filas nuevas, todas `INACTIVA`.
- `.claude/skills/` (2), `reglas/revision-antes-de-publicar.md`, `plantillas/config-campana.md`: admiten campañas de formulario y la sección "Revisar antes de usar".
- `marcas/` (pendientes) y `paraElUsuario.md`.

## 2026-12-03 12:02 — Carpetas de Drive por marca y grupo

**Modificado**
- `marcas/` (3 fichas) y `plantillas/ficha-marca.md`: una sola carpeta de Drive por marca; cada subcarpeta es un grupo. Stpol suma el grupo `presencial`.
- `.claude/skills/crear-campana/SKILL.md`: busca la subcarpeta del grupo y elige las piezas por fecha de subida, no de modificación.
- `config/indice.md`, `CLAUDE.md`, `paraElUsuario.md`: grupos nuevos en cualquier marca y pasos para agregarlos.
- `marcas/santa-fe.md` y `config/SantaFe-config-titulacion.md`: se quitó lo que salió del manual (resolución 02622-2026, lista "No decir", dudas de pensión y modalidad). El grupo `convalidacion` sigue bloqueado hasta confirmar la oferta de 4 meses.
- `CLAUDE.md`: documentos de Drive que no se usan como fuente (manual de Santa Fe, prompts maestros, link de certificados).

## 2026-12-03 11:15 — Guía para el usuario

**Nuevo**
- `paraElUsuario.md`: para qué sirve cada documento, qué se edita siempre, estructura de campaña y beneficios.

## 2026-12-03 11:04 — Se elimina la carpeta campanas

**Eliminado**
- `campanas/` con `2026-12-03-lote-01.md` (borrador; nada de él se había creado en Meta). Ya no hay un registro `.md` por campaña: el registro es Meta.

**Modificado**
- `.claude/skills/crear-campana/SKILL.md`: el nombre del anuncio termina con el ID del archivo en Drive; el número de campaña se asigna consultando Meta.
- `reglas/revision-antes-de-publicar.md`: los duplicados se buscan por el ID de Drive en los nombres de anuncio.

## 2026-12-03 10:53 — Grupos y configuraciones extraídas de Meta

**Nuevo**
- `config/Stpol-config-general.md`: extraída de `PAOLO-CARLOS-STPOL-TODOS-1`.
- `config/SantaFe-config-titulacion.md` y `config/Cintdel-config-general.md`: incompletas, falta campaña de referencia.
- `plantillas/config-campana.md`: cómo extraer una configuración de una campaña de Meta.

**Eliminado**
- `config/Stpol-config-estandar.md`, `config/SantaFe-config-estandar.md`, `config/Cintdel-config-estandar.md`: reemplazados por los anteriores.
- Secciones Oferta y Mensaje de las fichas de marca: la oferta (con precio y beneficio) y el mensaje van en cada configuración.

**Modificado**
- `config/indice.md`: columnas Grupo y Campaña de referencia; una `ACTIVA` por marca y grupo.
- `config/Stpol-config-regional.md`: actualizada desde `PAOLO-CARLOS-STPOL-TODOS-2`, grupo `general`.
- `marcas/` (3 fichas) y `plantillas/ficha-marca.md`: grupos por asesor, sección Cursos, carpetas por grupo.
- Nombre de campaña: `Marca-NombreAsesor-AAAAMMDD-grupo-NN`; un registro `.md` por campaña en `campanas/`.
- Enlace del texto: `https://wa.me/{CELULAR}` con el celular del asesor, en lugar de `w.app`.
- `.claude/skills/` (2), `reglas/revision-antes-de-publicar.md`, `plantillas/textos-anuncio.md`, `CLAUDE.md`, `campanas/2026-12-03-lote-01.md`: adaptados.

**Diferencias con la campaña de referencia:** 4 anuncios en lugar de 1, enlace `wa.me`, y las mejoras Advantage+ del anuncio no se pueden activar desde aquí.

## 2026-12-03 09:32 — Fichas de marca estandarizadas

**Nuevo**
- `plantillas/ficha-marca.md`: estructura única para las fichas de marca.

**Modificado**
- `marcas/stpol.md`, `marcas/santa-fe.md`, `marcas/cintdel.md`: mismas ocho secciones, solo datos para publicar. Se quitaron razón social y RUC.
- Se separan los números de la marca (impresos en las piezas) de los celulares de asesores (destino del botón).
- Alex (Stpol) queda sin celular: el que figuraba, 51987289910, es número de la marca.
- `reglas/revision-antes-de-publicar.md`: que la pieza y el botón tengan números distintos es correcto; solo se avisa si el número impreso no está registrado en la marca.
- `.claude/skills/crear-campana/SKILL.md`, `CLAUDE.md`, `campanas/2026-12-03-lote-01.md`: misma regla de números.

## 2026-12-03 09:21 — Configuraciones por marca y asesores

**Nuevo**
- `config/indice.md`: índice por marca con columna Estado (`ACTIVA` / `INACTIVA`). Todas quedan `INACTIVA`.
- `config/Stpol-config-estandar.md`, `config/Stpol-config-regional.md`, `config/SantaFe-config-estandar.md`, `config/Cintdel-config-estandar.md` (incompleta).
- `historialDeCambios.md`.

**Eliminado**
- `config/configuracion-estandar.md`: reemplazado por las configuraciones de cada marca. La segmentación regional pasó a `Stpol-config-regional.md`; la sección sobre cómo llega la pieza a Meta pasó a la skill `crear-campana`.

**Modificado**
- Nombre de campaña: de `MARCA-ASESOR-PRODUCTO-AAAAMMDD` a `Marca-NombreAsesor-AAAAMMDD`.
- Estructura: de una campaña por marca a una campaña por asesor.
- `marcas/stpol.md`, `marcas/santa-fe.md`, `marcas/cintdel.md`: tabla de asesores con celular y estado; la página de Facebook queda en la configuración (Cintdel: pendiente).
- `.claude/skills/crear-campana/SKILL.md`: usa la configuración `ACTIVA` y crea una campaña por asesor.
- `.claude/skills/reporte-diario/SKILL.md`: separa resultados también por asesor.
- `reglas/revision-antes-de-publicar.md`: el botón usa el celular del asesor; si la pieza muestra otro número, se avisa.
- `CLAUDE.md`: nuevo orden de lectura.
- `campanas/2026-12-03-lote-01.md`: adaptado al nuevo nombre y a campañas por asesor.

**Sin cambios en la entrega de anuncios:** objetivo, optimización por conversaciones, presupuesto de S/30 por conjunto y segmentación estándar se mantienen.

## 2026-12-03 08:58 — Creación inicial

- `CLAUDE.md`, `reglas/` (2 archivos), `config/configuracion-estandar.md`, `marcas/` (3 archivos), `.claude/skills/` (`crear-campana`, `reporte-diario`), `plantillas/textos-anuncio.md`, `campanas/2026-12-03-lote-01.md`.
