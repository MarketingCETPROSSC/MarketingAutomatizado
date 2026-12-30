# Aprobación y gasto

Todo se hace solo en las cuentas publicitarias indicadas en `CLAUDE.md` ("Dónde está cada cosa"): la de Meta y, para TikTok, la de TikTok (sección **TikTok**, al final). Ninguna acción de esta página aplica a otras cuentas.

## Sin pedir permiso
- Leer Drive y los datos de Meta.
- Calcular reportes y señalar campañas caras.
- Pausar campañas, conjuntos y anuncios que cumplan la **Pausa automática por costo** (más abajo). Solo pausar: nunca activar ni borrar.
- En campañas de formulario, subir, bajar y pausar según el **Presupuesto automático (formularios)** (más abajo), y crear y publicar su campaña de reemplazo (tarea de reemplazo, punto 7). Si Meta deja un cambio de presupuesto como borrador, la revisión publica solo ese cambio y comprueba que quedó (decisión del 2026-12-11); eso no activa ni reactiva nada.
- En cada ejecución de una tarea programada, crear un documento nuevo con el resultado en su subcarpeta de `Registro de tareas` (IDs en `CLAUDE.md`). Solo crear: no editar, mover, compartir ni borrar archivos. **Excepción (decisión del 2026-12-30):** las tareas de revisión y de reemplazo de TikTok escriben en un solo documento por día, `Revisión TikTok AAAA-MM-DD`, y pueden editar ese documento y ningún otro (`.claude/skills/tiktok-revisar-costos/documento-del-dia.md`).
- El reporte de áreas (skill `reporte-areas`) crea sus documentos en `Reporte-Area` y en sus subcarpetas `Deysi` y `Anibal`, y solo lee `Descargas De Meta ads`.
- Las investigaciones semanales (skill `investigar`), la verificación diaria de conexión (skills `verificar-conexion` y `tiktok-verificar-conexion`) y el reporte de áreas (skill `reporte-areas`) solo leen: nunca pausan, activan ni cambian nada, aunque recomienden hacerlo.

## Solo con una instrucción que lo pida
- Crear campañas, conjuntos y anuncios y **activarlos** (decisión del 2026-12-05). El pedido de crear ya aprueba la activación: se preparan como borrador y, cuando todo quedó sin errores, se publican activos en el mismo pedido. Si algo falla, todo queda en pausa y se informa. Solo en una conversación con la persona usuaria. Las tareas programadas nunca crean ni activan, salvo la tarea de reemplazo del presupuesto automático de formularios (punto 7), que solo crea el reemplazo de una campaña de formulario pausada.
- Crear documentos de resultados en Drive.

## Siempre con aprobación expresa de la persona usuaria
- Activar o reactivar cualquier campaña, conjunto o anuncio que no se acabe de crear por pedido de la persona usuaria, incluidos los que pausó la revisión automática.
- Pausar por un motivo distinto de la pausa automática por costo.
- Crear o cambiar presupuestos, fechas, segmentación o pujas de algo existente (salvo los cambios de presupuesto del presupuesto automático de formularios).
- Borrar o archivar.
- Cambiar permisos de archivos o carpetas.

## Pausa automática por costo
**SUSPENDIDA desde el 2026-12-07:** por decisión de la persona usuaria, por ahora solo se trabaja con campañas de formulario. Las campañas de WhatsApp y las del equipo de ese momento están pausadas, no se crean ni se activan (confirmado el 2026-12-10) y ninguna tarea las revisa. Lo que sigue queda como referencia para cuando se retome.

Se aplicaba cada hora, a los :30, con la skill `revisar-costos` (decisión del 2026-12-04; cada hora desde el 2026-12-07; automatización iniciada por la persona usuaria el 2026-12-07). Alcance: **todas las campañas activas de WhatsApp de la cuenta**, también las que no se crearon con este sistema. Las campañas de formulario no siguen esta pausa: siguen el **Presupuesto automático (formularios)**, que usa la columna Formulario de esta tabla como límite.

Costo por resultado máximo, en soles. El resultado es la conversación de WhatsApp en campañas de mensajes y el formulario enviado en campañas de formulario:

| Marca | WhatsApp (por conversación) | Formulario (por formulario) |
|---|---|---|
| SantaFe | 1.10 | 1.80 |
| Stpol | 0.70 | 1.10 |
| Cintdel | 0.60 | 0.90 |

Gasto mínimo del día antes de juzgar: **S/20** en WhatsApp. Con menos gasto no se pausa, aunque el costo sea alto. (Formularios: S/20, en el presupuesto automático.)

Se pausa lo que, con los datos del día (hora de Lima), cumpla las dos condiciones:
1. Gastó al menos el mínimo de su tipo.
2. Su costo por resultado es mayor al límite de su marca y tipo, o no tiene ningún resultado.

Se revisa de arriba hacia abajo y se pausa el nivel más alto que cumpla: primero la campaña; si no, cada conjunto; si no, cada anuncio. Lo que se pausó queda en pausa: reactivar requiere aprobación.

No se pausa y se informa cuando:
- No se reconoce la marca en el nombre o coincide más de una.
- No es una campaña de WhatsApp (las de formulario van por el presupuesto automático).
- Faltan o fallan los datos de Meta del día.

POR DEFINIR: los criterios para reactivar, archivar o cerrar los dará la persona usuaria.

## Presupuesto automático (formularios)
Definido el 2026-12-07 con la persona usuaria (reunión del equipo; flujo final confirmado ese mismo día). Automatización iniciada por la persona usuaria el 2026-12-07. Lo ejecuta la skill `revisar-costos` (revisión) y la skill `reemplazar-campana` (reemplazo).

Alcance: **todas las campañas de formulario activas** de la cuenta, de todas las marcas: las del sistema (`Marca-Formulario-AAAAMMDD-grupo-NN`) y las que cree el equipo (decisión del 2026-12-14; antes, desde el 2026-12-07, solo las del sistema). Una campaña es de formulario si su objetivo es `OUTCOME_LEADS` o su resultado es formulario enviado. La marca sale del nombre; si no se reconoce, no se toca y se informa. Las campañas de WhatsApp no se revisan ni se cambian.

Umbrales por marca, en soles por formulario (corte = límite × 1.5, decisión del 2026-12-07):

| Marca | Límite (hasta aquí sube) | Corte (sobre esto, pausa directa) |
|---|---|---|
| SantaFe | 1.80 | 2.70 |
| Stpol | 1.10 | 1.65 |
| Cintdel | 0.90 | 1.35 |

- **Bueno:** costo ≤ límite.
- **Malo:** límite < costo ≤ corte.
- **Sobre corte:** costo > corte, o sin ningún formulario.
- **Tope de S/5** (todas las marcas, decisión del 2026-12-11; confirmado el 2026-12-17): si el costo por formulario de hoy pasa de S/5, se pausa y se crea un reemplazo (punto 7) en cualquier revisión y fase, sin esperar el gasto mínimo de S/20 ni el gasto nuevo de S/10. 
- **Sin formularios** (decisión del 2026-12-14): una campaña sin formularios no tiene costo por resultado y no entra en el tope de S/5. Se pausa y se crea un reemplazo cuando gastó S/10 o más hoy sin ningún formulario, en cualquier revisión y fase. Antes, desde el 2026-12-11, se pausaba con más de S/5.
- **Prioridad del costo acumulado** (decisión del 2026-12-17): antes de pausar por el tope de S/5 o por sin formularios, se mira el costo por formulario **acumulado** de la campaña desde que se creó (gasto total / formularios totales, hoy incluido). Si tiene al menos 1 formulario y ese costo es menor o igual al **límite** de su marca, no se pausa por el tope: sigue y se juzga normal cuando gaste S/20 en el día (bueno, malo o sobre corte). Así una campaña con buen historial no se pausa por una mañana cara. Los topes siguen pausando a las campañas nuevas y a las de acumulado malo. Vale también para el cierre del día anterior (4e).

Cómo funciona, revisando cada 30 minutos con los datos de hoy (hora de Lima):

1. **Prueba:** la campaña nueva empieza con S/20 al día (presupuesto inicial del estándar de formulario; era S/50 hasta el 2026-12-11). No se decide nada hasta que gaste S/20 en el día (gasto mínimo, igual para todas las fases). En esa primera evaluación:
   - bueno → sube +S/25 y pasa a crecimiento (monto fijo, decisión del 2026-12-11);
   - malo → tiene una revisión más, con el piso del punto 4d para que pueda seguir gastando. Si en ella es bueno, sube y pasa a crecimiento; si no, se pausa y se crea un reemplazo (punto 7);
   - sobre corte → se pausa y se crea un reemplazo.
2. **Crecimiento** (cada revisión):
   - bueno → sube +S/50 (monto fijo, decisión del 2026-12-11);
   - malo → bajada en escalera. La **base** es el presupuesto diario que tenía antes de la primera revisión mala. La bajada se aplica a lo que le queda por gastar hoy, para que la campaña siga gastando más despacio y se vea si mejora (decisión del 2026-12-07):
     - 1.ª mala → nuevo presupuesto = gastado hoy + 50 % de (base − gastado hoy). Ejemplo: base S/175, gastó S/85 → S/85 + S/45 = S/130;
     - 2.ª mala seguida → nuevo presupuesto = gastado hoy + 40 % de (base − gastado hoy). Ejemplo: gastó S/100 → S/100 + S/30 = S/130;
     - 3.ª mala seguida → se pausa y se crea un reemplazo;
     - en todos los casos se aplica el piso del punto 4d;
   - sobre corte → se pausa y se crea un reemplazo.
3. **Si mejora** después de una bajada (vuelve a ser bueno), la escalera se reinicia y sigue la revisión normal: sube +S/50 desde el presupuesto que tenga en ese momento.
4. **Día nuevo:** los datos se reinician a medianoche. Si la campaña está en la escalera, en la primera revisión del día su presupuesto pasa al 50 % (tras la 1.ª mala) o al 40 % (tras la 2.ª) de la base, sin bajar de S/20 (piso del punto 4d). Hasta que gaste S/20 ese día, se mantiene su presupuesto y su lugar en la escalera.
4b. **Gasto nuevo:** una revisión solo sube o cuenta como mala si la campaña gastó al menos S/10 desde la revisión anterior; si no, se mantiene sin contar. La pausa por sobre corte no necesita gasto nuevo.
4c. **Mínimo de Meta:** si un presupuesto calculado queda por debajo del mínimo diario que acepta Meta, se usa ese mínimo y se informa.
4d. **Piso mientras está mala** (decisión del 2026-12-11): una campaña mala (entre el límite y el corte) no se queda sin presupuesto para seguir trabajando. Cuando la revisión la marca como mala (prueba o escalera) y en el día nuevo, su presupuesto es el mayor de: el calculado, S/20 y lo gastado hoy + S/10. Así puede juntar los S/10 de gasto nuevo que necesita la revisión siguiente; si no mejora, se pausa en la revisión que le toca (prueba extra o 3.ª mala).
4e. **Cierre del día anterior** (decisión del 2026-12-14): la primera revisión de cada día que funcione mira el resultado final de ayer de cada campaña de formulario que siga activa. Se pausa y se crea un reemplazo (punto 7), aunque hoy no haya gastado nada, si ayer:
   - pasó el tope de S/5 (costo por formulario mayor a S/5), o
   - gastó S/10 o más sin formularios, o
   - gastó S/20 o más con costo sobre el corte.

   Las dos primeras condiciones no pausan si el costo acumulado de la campaña está dentro del límite (prioridad del costo acumulado, arriba).

   Así se juzga lo que pasó cuando las tareas no corrieron (por ejemplo, el 2026-12-13, cuando se agotó el límite de uso semanal) y el gasto de la noche después de la última revisión. El cierre no sube ni baja presupuestos.
5. **Campañas sin estado registrado:** si llevan más de un día activas, entran directamente en crecimiento.
6. **Sin topes** de presupuesto por campaña ni total (decisión del 2026-12-07): el control del gasto lo hace el costo por resultado, con las bajadas y pausas de los puntos 1 y 2. En TikTok sí hay un techo por campaña (sección TikTok, "Techo de S/45").
7. **Reemplazo:** dos tareas programadas iguales, a los :10 y a los :40 de cada hora (unos 10 minutos después de cada revisión), crean la campaña de reemplazo de cada campaña de formulario que la revisión pausó (skill `reemplazar-campana`): otros flyers del grupo si los hay, primero los nuevos y los menos usados; si no, los mismos flyers con otro texto, y el documento lo marca como `FLAYER REPETIDO`. Se usan las piezas que haya (hasta 2, mínimo 1). Si no hay ninguna pieza que se pueda usar, el documento dice `NO CREADO - ESPERA PIEZA` y las tareas lo reintentan solas durante 7 días, apenas llegue una (decisión del 2026-12-12). Siempre con la misma oferta de la configuración: sin otras promociones ni datos que no estén en ella. Si el grupo no tiene configuración de formulario `ACTIVA`, formulario `ACTIVO` o piezas, no se crea y se informa. Es la única tarea programada que crea y publica campañas.
8. **Tareas programadas:** dos tareas, una a los :00 y otra a los :30 de cada hora, hacen esta revisión. Cada una deja su documento en la subcarpeta `Revisión de costos`, con cada cambio de presupuesto, pausa y reemplazo pendiente, y una tabla de **estado** de cada campaña de formulario (fase, base, escalón y gasto de hoy). La revisión siguiente lee el estado del documento más reciente; si no lo encuentra, toma las campañas de más de un día como crecimiento sin escalón y las demás como prueba.
9. **Tres campañas por grupo** (Stpol `general`: cinco, decisión del 2026-12-14), que compiten entre ellas: cada una con flyers distintos y un texto distinto, sin perder el enfoque de la configuración (plantilla de textos de la persona usuaria).
10. **Relación con la pausa automática por costo:** para las campañas de formulario esta regla reemplaza a la pausa automática por costo (que está suspendida).
11. **Nivel:** el presupuesto se cambia en la campaña (estándar de formulario). Si estuviera en los conjuntos, se aplica a cada conjunto activo en proporción a su presupuesto. La pausa es de la campaña completa.

Las configuraciones de formulario se sacan de las configuraciones de WhatsApp de los asesores (decisión del 2026-12-07).

## TikTok
Desde el 2026-12-21 (decisión de la persona usuaria) se trabaja también en la cuenta de TikTok de `CLAUDE.md`, solo con campañas de formulario, para todas las marcas y desde la misma cuenta de TikTok. Todo lo de esta página vale igual para TikTok: las aprobaciones, las ofertas y el **Presupuesto automático (formularios)** completo, con los mismos umbrales, montos, topes, fases, escalera, piso, cierre del día anterior y reemplazo, salvo lo que se indica abajo.

Cada plataforma va por separado:
- Tareas propias: skills `tiktok-revisar-costos` (revisión) y `tiktok-reemplazar-campana` (reemplazo), y sus documentos en `Registro de tareas / TikTok` (IDs en `CLAUDE.md`). Las tareas de Meta no tocan TikTok, ni al revés.
- Una campaña se juzga solo con sus datos en su plataforma: el gasto y los formularios de TikTok no se suman a los de Meta.
- El número de campañas por grupo se cuenta por plataforma; en TikTok es el de "Campañas por grupo", más abajo.

Lo que cambia por cómo funciona TikTok:
- **Campaña de formulario:** objetivo `LEAD_GENERATION`. Formularios = métrica `conversion` del reporte de TikTok.
- **Campaña activa** (decisión del 2026-12-28): en TikTok es toda campaña **encendida** (`operation_status: ENABLE`), aunque TikTok no la esté entregando. Se revisan todas, siempre. Motivo: el 27/12, con la cuenta parada, la revisión solo miraba las que estaban gastando y escribió "sin campañas activas" con 20 encendidas.
- **Cuenta sin entrega** (decisión del 2026-12-28): la cuenta está parada cuando gastó menos de **S/1** entre la hora actual y la hora anterior completa, y hay al menos una campaña encendida que ya pasó la revisión de TikTok, se creó hace más de 2 horas y hoy no ha gastado todo su presupuesto. La revisión lo avisa con `CUENTA SIN ENTREGA` en su título y en el resumen del documento del día. El saldo de la cuenta solo se mira y se menciona en ese caso: que marque 0 no prueba que falte dinero, porque el 26 y el 28/12 la cuenta gastó con el saldo en 0. El aviso no pausa ni cambia nada, y las demás reglas siguen igual. Probada con el gasto por hora del 22 al 28/12: habría avisado de las tres paradas (23, 24 y 26/12) y ninguna vez por error.
- **Marca:** sale del nombre de la campaña; si no se reconoce, del nombre de su grupo de anuncios (las campañas del equipo en TikTok pueden llevar la marca solo ahí). Si tampoco, no se toca y se informa.
- **Nivel del presupuesto (punto 11):** en el grupo de anuncios (estándar de TikTok). Si una campaña del equipo tiene el presupuesto en la campaña, se cambia ahí. La pausa es de la campaña completa (estado `DISABLE`).
- **Sin formularios desde la creación** (decisión del 2026-12-24, solo TikTok): además de los S/10 del día, se pausa y se crea un reemplazo cuando la campaña suma S/10 o más **desde que se creó** (hoy incluido) sin ningún formulario en todo ese tiempo, en cualquier revisión y fase, aunque hoy haya gastado menos. Así el conteo no vuelve a cero a medianoche. En cuanto la campaña tiene su primer formulario, este punto ya no se aplica y valen los demás topes.
- **Campañas por grupo** (decisión del 2026-12-28, antes 4 y 2 desde el 2026-12-24; en TikTok reemplaza el punto 9): **10** en Stpol `general`, Stpol `presencial`, SantaFe `titulacion` y SantaFe `certificacion`; **3** en Stpol `convalidacion` y SantaFe `convalidacion`; **2** en Cintdel `general` y en los demás grupos. Total por marca: Stpol 23, SantaFe 23 y Cintdel 2. Se cuentan las encendidas (`ENABLE`) de esa marca y grupo. Si un grupo tiene más, no se pausa ninguna por eso: cuando la revisión pausa una, no se reemplaza hasta que el grupo quede por debajo de su número.
- **3 anuncios por campaña** (decisión del 2026-12-24; en TikTok reemplaza los 2 flyers del punto 7): 2 videos y 1 carrusel de 2 flyers. Los videos de la carpeta del grupo ya no necesitan un pedido, tampoco en los reemplazos. Si faltan videos, se completa con más carruseles; si no hay flyers que TikTok acepte, con más videos. Se prefieren piezas que no use otra campaña encendida del grupo, pero si no alcanzan se repiten entre campañas (nunca dos veces en la misma). Con menos de 3 anuncios posibles se crea con los que haya, mínimo 1. Las campañas que ya existían no cambian. Motivo: con una sola opción TikTok no puede elegir la mejor, y los reemplazos no podían usar los videos.
- **Primera subida** (decisión del 2026-12-24, solo TikTok; en una campaña que sigue con su presupuesto inicial, reemplaza las subidas de los puntos 1 y 2): una campaña con S/20 o menos de presupuesto diario sube a **S/45** y pasa a crecimiento, en cualquier fase, si cumple todo:
  - **desde que se creó** (hoy incluido): gastó S/10 o más, tiene 5 formularios o más y su costo por formulario es menor o igual al límite de su marca;
  - **hoy:** gastó S/5 o más y su costo por formulario es menor o igual al límite de su marca.

  No espera los S/20 de gasto mínimo ni los S/10 de gasto nuevo (punto 4b). Los topes y la pausa por sobre corte se miran antes. Motivo: con S/20 repartidos en el día se gasta cerca de S/1 por hora, así que una campaña buena llegaba a S/20 casi a medianoche y nunca juntaba S/10 entre dos revisiones: no subía nunca. Se mide desde la creación para no empezar de cero cada medianoche; el control de hoy evita dar más dinero a una campaña con buen historial en un mal día. Después de esta subida no hay otra: S/45 es el techo (abajo).
- **Bajada desde S/45, en dos pasos** (decisión del 2026-12-24, solo TikTok; reemplaza la escalera del punto 2 y el piso del punto 4d mientras la campaña está en S/45 por la primera subida): si gastó S/20 o más hoy y su costo de hoy es malo (entre el límite y el corte), sin esperar S/10 de gasto nuevo:
  1. ese día, su presupuesto baja a **lo gastado hoy + S/10** (nunca más de S/45), para que siga trabajando. Ese día no vuelve a subir ni a bajar;
  2. la primera revisión del día siguiente lo deja en **S/20** y la campaña vuelve a prueba. Puede subir otra vez cuando cumpla la primera subida.

  Los topes y la pausa por sobre corte se siguen aplicando en los dos pasos. No se baja directo a S/20 porque la campaña ya gastó S/20 y se detendría hasta el día siguiente.
- **Techo de S/45 por campaña** (decisión del 2026-12-24, solo TikTok; reemplaza el punto 6 en lo que toca a cada campaña): la revisión nunca sube el presupuesto diario de una campaña por encima de S/45, ni con las subidas de los puntos 1, 2 y 3 (+S/25, +S/50) ni con el piso del punto 4d. Si el monto calculado pasa de S/45, se usa S/45. Una campaña buena que ya está en S/45 se queda ahí. Una que ya tenía más de S/45 (por ejemplo, del equipo) no se baja solo por el techo, pero tampoco sube; sus bajadas, topes y pausas siguen igual. Darle más de S/45 a una campaña lo decide la persona usuaria. El total de la cuenta sigue sin techo. TikTok puede gastar hasta un 25 % más algún día (S/56). Motivo: con S/45 una campaña ya puede gastar S/10 entre dos revisiones, y sin techo subiría S/50 cada vez (S/95, S/145, S/195…) en pocas horas.
- **Mínimo de TikTok (punto 4c):** si un presupuesto calculado queda por debajo del mínimo diario que acepta TikTok, se usa ese mínimo y se informa.
- **Presupuesto diario dinámico:** TikTok puede gastar hasta un 25 % más que el presupuesto en un día. No cambia las reglas: se juzga con lo gastado de verdad.
- **Horario de las tareas** (decisión del 2026-12-21): revisión cada 45 minutos y no cada 30 (por ejemplo 7:02, 7:47, 8:32, 9:17 de Lima), y reemplazo 11 minutos después de cada revisión. Son cuatro tareas de cada tipo, porque una tarea en la nube corre como mucho una vez por hora. Los minutos (:02, :17, :32, :47 y :13, :28, :43, :58) no coinciden con los de Meta (:00/:30 y :10/:40). Con menos revisiones al día, una campaña buena sube más despacio, porque las reglas no cambian.
- **Datos de interesados:** las tareas nunca leen ni descargan los formularios recibidos (`lead_get` ni similares): solo cuentan cuántos hay.

## Ofertas
Las ofertas (precios, promociones, duraciones como "12 meses" o "4 meses") son referenciales: van en el texto del anuncio, pero no son un plazo ni un motivo para bloquear un grupo, ni para pausar, cancelar o activar campañas.

## Alerta de costo (reportes)
Los reportes usan los mismos límites de la tabla anterior:
- `PAUSAR`: cumple la pausa automática por costo.
- `REVISAR`: supera el límite o no tiene resultados, pero aún no llega al gasto mínimo.
