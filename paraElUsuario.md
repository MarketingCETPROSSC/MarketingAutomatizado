# Guía para el usuario

Explica para qué sirve cada documento y qué se edita. Es una guía para personas: las reglas que se aplican están en los demás documentos.

## Para qué sirve cada cosa

✏️ = lo que editarás siempre · 🔸 = a veces · ⚪ = casi nunca

```
MarketingAutomatizado/
├── CLAUDE.md ⚪                          → lo primero que lee Claude: el orden de trabajo
├── paraElUsuario.md ⚪                   → esta guía
├── historialDeCambios.md ⚪              → cambios de construcción; luego se elimina
├── reglas/
│   ├── aprobacion-y-gasto.md 🔸         → qué apruebas tú y límites de costo por marca para pausar
│   ├── revision-antes-de-publicar.md ⚪  → las piezas se usan tal cual; controles de los textos
│   └── revision-completa-de-piezas.md ⚪ → todas las reglas para revisar flyers y videos, solo cuando tú lo pides
├── config/
│   ├── indice.md ✏️                     → eliges la configuración ACTIVA
│   │   (nombre: Marca-config-grupo-tipo; tipo asesor = WhatsApp, formulario = formulario de Meta)
│   ├── estandar-asesor.md ⚪            → lo que se repite en todas las de WhatsApp
│   ├── estandar-formulario.md ⚪        → lo que se repite en todas las de formulario
│   ├── estandar-tiktok-formulario.md 🔸 → lo que se repite en todas las de TikTok (cada configuración de formulario tiene su sección "TikTok" con textos de hasta 100 caracteres)
│   ├── Stpol-config-general-asesor.md 🔸
│   ├── Stpol-config-convalidacion-formulario.md 🔸
│   ├── Stpol-config-presencial-formulario.md 🔸   → Ayacucho
│   ├── SantaFe-config-titulacion-asesor.md 🔸
│   ├── SantaFe-config-certificacion-asesor.md 🔸
│   ├── SantaFe-config-convalidacion-formulario.md 🔸
│   ├── Cintdel-config-general-asesor.md 🔸
│   └── Cintdel-config-general-formulario.md 🔸
├── marcas/
│   ├── stpol.md ✏️                      → asesores, cursos y carpetas de flyers
│   ├── santa-fe.md ✏️                   → lo mismo para SantaFe
│   └── cintdel.md ✏️                    → lo mismo, por completar
├── plantillas/
│   ├── config-campana.md ⚪             → molde para sacar una configuración de Meta
│   ├── ficha-marca.md ⚪                → molde para una marca nueva
│   └── textos-anuncio.md ⚪             → guía para escribir anuncios
└── .claude/skills/
    ├── cambios-proyecto ⚪              → pasos para cambiar el repositorio sin romper su lógica
    ├── crear-campana ⚪                 → pasos para crear y activar campañas
    ├── revisar-costos ⚪                → cada 30 min: ajusta presupuesto de todos los formularios activos (WhatsApp, en pausa)
    ├── reemplazar-campana ⚪            → a los :10 y :40: crea el reemplazo de formularios pausados
    ├── verificar-conexion ⚪            → cada día comprueba que Meta sigue conectado
    ├── tiktok-crear-campana ⚪          → pasos para crear y activar campañas de TikTok
    ├── tiktok-revisar-costos ⚪         → cada 45 minutos: lo mismo que revisar-costos, en TikTok
    ├── tiktok-reemplazar-campana ⚪     → cada 45 minutos, después de cada revisión: reemplazo de campañas de TikTok pausadas
    ├── tiktok-verificar-conexion ⚪     → cada día comprueba que TikTok sigue conectado
    ├── investigar ⚪                    → cada lunes, 5 investigaciones de solo lectura
    ├── reporte-diario ⚪                → pasos para el reporte de costos
    └── reporte-areas                   → revisa a las 9, 11, 13, 15, 17 y 19 h: reportes por grupo de Deysi y Aníbal; el día 1, cierre del mes
        └── asignacion.md ✏️            → qué grupo es de qué equipo (Aníbal: solo convalidación)
```

## Lo que siempre editarás

- **[marcas/stpol.md](marcas/stpol.md), [marcas/santa-fe.md](marcas/santa-fe.md) y [marcas/cintdel.md](marcas/cintdel.md):** asesor, celular, grupos y estado `ACTIVO`; y los formularios con su enlace y grupo.
- **[config/indice.md](config/indice.md):** qué configuración está `ACTIVA`. Solo una por marca y grupo.
- **Drive:** subir los flyers nuevos a la carpeta de su grupo. Solo piezas aprobadas y vigentes.
- **Pagos (para el reporte de áreas):** el reporte se crea en la primera revisión (9, 11, 13, 15, 17 o 19 h) después de que subas el PDF o anotes el cargo; si no subes nada, sale igual a las 19 h, con el aviso "Sin pago nuevo registrado hoy".
  - subir cada PDF de pago de Meta a `Reporte-Area / Descargas De Meta ads`;
  - escribir cada cargo del BCP en el documento `Pagos BCP`, una línea por pago: `AAAA-MM-DD | monto BCP` (por ejemplo, `2026-12-11 | 1252.83`);
  - tu carpeta de comprobantes de pago, en `Reporte-Area`, es solo tuya: ninguna tarea la abre;
  - si una campaña sale como "pendiente", decir a qué grupo va en [asignacion.md](.claude/skills/reporte-areas/asignacion.md).

## Carpetas de Drive

```
MARKETING DIGITAL/
├── Stpol/     → general, presencial, convalidacion
├── SantaFe/   → titulacion, certificacion, convalidacion
├── Cintdel/   → general
└── Registro de tareas/          → un documento por cada ejecución, en la subcarpeta de su tarea (TikTok: uno por día)
    ├── Facebook/                → todo lo de Meta (desde el 2026-12-21)
    │   ├── Revisión de costos/  → a los :00 y :30: "Revisión AAAA-MM-DD HH:MM - N pausadas - M cambios"; a los :10 y :40: "Reemplazo …", solo si hubo algo que reemplazar ("FLAYER REPETIDO" si repitió flyers; "NO CREADO - ESPERA PIEZA" si no hay flyers que se puedan usar)
    │   ├── Reporte diario/      → cada día, 23:30: gasto, resultados y cambios de presupuesto
    │   ├── Conexión Meta/       → cada día, 08:00: "Conexión OK …", "RECONECTAR PRONTO …" o "RECONECTAR META …"
    │   ├── Competencia/         → lunes: anuncios de otros institutos en Perú
    │   ├── Mejores flyers/      → lunes: qué piezas dan resultados más baratos por grupo
    │   ├── Horarios y regiones/ → lunes: horas y departamentos más baratos
    │   ├── Comparación con el sector/ → lunes: nuestros costos frente a anunciantes parecidos
    │   └── Recomendaciones de Meta/ → lunes: lo que sugiere Meta (no se aplica solo)
    ├── TikTok/                  → todo lo de TikTok (desde el 2026-12-21)
    │   ├── Revisión de costos/  → un documento por día, "Revisión TikTok AAAA-MM-DD": en tablas: el resumen del día, una fila por revisión (cada 45 minutos), las pausas y reemplazos, y las campañas encendidas con su gasto y formularios
    │   └── Conexión TikTok/     → cada día, 08:05: "Conexión TikTok OK …" o "RECONECTAR TIKTOK …"
    └── Reporte-Area/            → se queda aquí: una vez al día, "Reporte general …" (solo para ti); el día 1, "Cierre general AAAA-MM"
        ├── Deysi/               → "Reporte Deysi …"; el día 1, "Cierre Deysi AAAA-MM"
        ├── Anibal/              → "Reporte Aníbal …"; el día 1, "Cierre Aníbal AAAA-MM"
        └── Descargas De Meta ads/ → tú subes aquí el PDF de cada pago de Meta y escribes cada cargo en el documento "Pagos BCP"
```

Las investigaciones solo leen y sugieren: nada se cambia en Meta sin tu decisión.

## Presupuesto automático de formularios (activo desde el 2026-12-07)

Desde el 2026-12-07 **solo se trabaja con formularios**: las campañas de WhatsApp están pausadas. Desde el 2026-12-14, la automatización revisa todas las campañas de formulario activas, las del sistema (`Marca-Formulario-AAAAMMDD-grupo-NN`) y las que cree el equipo. La primera revisión de cada día mira además cómo cerró ayer cada formulario activo: si ayer pasó el tope de S/5, gastó S/10 sin formularios, o gastó S/20 o más sobre el corte, lo pausa y se crea el reemplazo, aunque hoy recién empiece. Las reglas completas están en [reglas/aprobacion-y-gasto.md](reglas/aprobacion-y-gasto.md). Desde el 2026-12-10 tampoco se crean campañas de WhatsApp: las configuraciones de asesor están `INACTIVA` y hay formulario activo en Stpol presencial y general, SantaFe titulación, certificación y convalidación (desde el 2026-12-14) y Cintdel general.

En resumen, revisando cada 30 minutos:
- Límite y corte por formulario: Stpol 1.10 y 1.65 · SantaFe 1.80 y 2.70 · Cintdel 0.90 y 1.35 (el corte es el límite × 1.5).
- Tope de S/5 para todas: si un formulario sale a más de S/5, se pausa y se reemplaza de inmediato, sin esperar los S/20. Una campaña sin ningún formulario se pausa al gastar S/10. Desde el 2026-12-17 manda el costo acumulado: si la campaña, desde que se creó, tiene su costo por formulario dentro del límite de su marca, estos dos topes no la pausan y se juzga normal al gastar S/20.
- La campaña nueva arranca con S/20 al día (desde el 2026-12-11; antes S/50). Ninguna campaña se juzga hasta gastar S/20 en el día:
  - en el límite o por debajo → sube +S/25;
  - entre el límite y el corte → tiene una revisión más para mejorar; si no mejora, se pausa;
  - sobre el corte → se pausa de una vez.
- Después, en cada revisión:
  - en el límite o por debajo → +S/50;
  - entre el límite y el corte → baja: le deja el 50 % de lo que le quedaba por gastar hoy, luego el 40 %, y a la tercera revisión mala seguida se pausa. Al día siguiente arranca con el 50 % o el 40 % de su presupuesto anterior. Si mejora, vuelve a subir;
  - mientras está entre el límite y el corte, nunca se queda sin presupuesto: tiene al menos S/20 al día y S/10 más de lo que ya gastó, para que siga trabajando hasta la revisión que decide;
  - solo cuenta una revisión si la campaña gastó al menos S/10 desde la anterior;
  - sobre el corte → se pausa.
- Cada pausa hace que otra tarea cree una campaña de reemplazo con otros flyers o texto, siempre con la misma oferta:
  - elige primero los flyers nuevos y los menos usados del grupo (lo cuenta en Meta, por el ID del flyer en el nombre del anuncio);
  - si no hay otros, repite los mismos con un texto nuevo, y el documento dice `FLAYER REPETIDO`;
  - si no hay ningún flyer que se pueda usar, el documento dice `NO CREADO - ESPERA PIEZA`. Al subir un flyer al grupo, el reemplazo sale solo en menos de 30 minutos (durante 7 días).
- **Las tareas no revisan el contenido de los flyers ni de los videos** (desde el 2026-12-22): publican lo que hay en la carpeta, primero lo más reciente y distinto. Antes de subir una pieza, comprueba precio, número, marca y grupo. Si quieres que Claude las revise, pídelo (por ejemplo, "revisa los videos de Stpol general"): usa [revision-completa-de-piezas.md](reglas/revision-completa-de-piezas.md) solo para ese pedido.
- Los flyers pueden mostrar nombres de personas y certificados de la marca con nombre. No pueden mostrar DNI ni otros documentos de identidad, números de documento, direcciones ni firmas. La persona usuaria confirmó que las personas que aparecen en las piezas actuales cuentan con autorización documentada y privada; para piezas nuevas, compruébala antes de subirlas.
- Sin topes de presupuesto: el control lo hace el costo por resultado. En TikTok sí hay un techo de S/45 al día por campaña.
- Tres campañas por grupo (Stpol general: cinco), con flyers y textos distintos, compitiendo entre ellas. En TikTok el número es otro: ver la sección TikTok.

Funciona desde el 2026-12-07. La pausa automática de WhatsApp está suspendida.

Cada campaña lleva 2 flyers (desde el 2026-12-22; antes, hasta 4): los más recientes del grupo; si solo hay uno, ese. En Facebook son 2 anuncios, uno por flyer; en TikTok son 3 anuncios (ver la sección TikTok). Las campañas de formulario de un mismo grupo llevan flyers distintos: con 3 campañas se necesitan 6 flyers, y con 5 (Stpol general), 10, más algunos de reserva para los reemplazos. En Facebook, los videos solo se usan cuando tú lo indicas. En campañas de asesor, los mismos flyers se repiten en las de todos los asesores y en otros días.

Cada configuración solo guarda su oferta, título, texto y lo que la diferencia del estándar (por ejemplo, otra segmentación). Lo común (objetivo, presupuesto, botón, página) está en `estandar-asesor.md` o `estandar-formulario.md`: si cambias algo ahí, cambia para todas las marcas.

## Conexión con Meta

- Se usa el conector oficial de Meta (`Meta Ads`), agregado en Claude como conector personalizado con `https://mcp.facebook.com/ads`. Windsor.ai ya no se usa.
- Solo se trabaja con la cuenta publicitaria `593147022047303`. El conector ve otras cuentas, pero no se tocan hasta que lo pidas.
- La autorización de Facebook vence más o menos cada 60 días. Hay dos avisos en `Registro de tareas`:
  - Cada día a las 08:00, la subcarpeta `Conexión Meta` recibe un documento con el día de conexión. Desde el día 55 dice `RECONECTAR PRONTO`, y si ya no conecta, `RECONECTAR META`.
  - Si una revisión de costos no puede conectarse, su documento se titula `RECONECTAR META - Revisión …`.
  En ambos casos, vuelve a conectarlo en **Plugins → Meta Ads → Conectar** y pide a Claude que actualice la fecha de conexión en `CLAUDE.md`.
- Al crear, las campañas quedan primero como borrador en el Administrador de anuncios y se publican activas al terminar.

## TikTok (en preparación desde el 2026-12-21)

- Cuenta de TikTok Ads `7413823208966864912`, con el conector oficial `TikTok for Business`. Todo se anuncia desde la cuenta `@instituto_stpol`, para las tres marcas.
- Solo formularios. Mismas reglas, límites, topes y reemplazos que en Meta, pero con tareas propias y documentos en `Registro de tareas / TikTok`. Lo de una plataforma no se mezcla con la otra.
- Solo en TikTok (desde el 2026-12-24): los S/10 sin ningún formulario se cuentan también desde que se creó la campaña, no solo en el día. Si gastó S/5 ayer y S/5 hoy sin resultados, se pausa y se reemplaza.
- Solo en TikTok (desde el 2026-12-24): una campaña buena sube de S/20 a S/45 al día si, desde que se creó, gastó S/10 o más, tiene 5 formularios o más y su costo está dentro del límite de su marca; y si hoy ya gastó S/5 o más y su costo de hoy también está dentro del límite. Si con S/45 gasta S/20 en el día y su costo queda entre el límite y el corte, ese día baja a lo gastado + S/10 para seguir trabajando, y al día siguiente vuelve a S/20. Si pasa del corte, se pausa. S/45 es el techo: la tarea nunca sube una campaña por encima de eso (TikTok puede gastar hasta S/56 algún día). Si una va muy bien, se ve en la tabla de estado del documento del día y tú decides si le das más.
- Si la cuenta de TikTok deja de gastar (desde el 2026-12-28), el documento del día lo dice en rojo, debajo del resumen y en la fila de la revisión. Entra a TikTok Ads Manager y revisa el método de pago, el saldo y los avisos. La revisión sigue mirando todas las campañas encendidas, aunque no gasten. Que el saldo marque 0 no siempre es un problema: la cuenta ha gastado con el saldo en 0.
- Usa las mismas configuraciones de formulario y las mismas piezas de Drive. Cada configuración tiene una sección **TikTok** con textos cortos (hasta 100 caracteres, sin emojis ni número: el número ya va en el flyer).
- Campañas por grupo (desde el 2026-12-28): 10 en Stpol general, Stpol presencial, SantaFe titulación y SantaFe certificación; 3 en Stpol convalidación y SantaFe convalidación; 2 en Cintdel general y los demás. En total, Stpol 23, SantaFe 23 y Cintdel 2. Si un grupo tiene de más, no se apagan: las que se pausen no se reemplazan hasta quedar en su número.
- Cada campaña nueva lleva 3 anuncios (desde el 2026-12-24): 2 videos y 1 carrusel de 2 flyers, con música que recomienda TikTok. Si no hay videos, son carruseles; si no hay flyers que sirvan, son videos. Si las piezas no alcanzan, se repiten entre campañas. Los reemplazos también usan los videos de la carpeta, sin que lo pidas.
- **Sube flyers verticales** (por ejemplo, 1080x1920): TikTok rechaza los cuadrados. Un grupo sin videos y solo con flyers cuadrados no puede tener campañas.
- Los formularios de TikTok son distintos de los de Meta: van en la sección "Formularios de TikTok" de cada ficha de marca.
- Nombre de campaña: `Marca-TikTok-AAAAMMDD-grupo-NN`.
- Decidido el 2026-12-21: anuncios solo en TikTok (sin Pangle), sin creatividades hechas por IA, con mejora de calidad y tamaño de imagen, sin traducción ni doblaje, con comentarios, y botones "Registrarse" y "Más información".
- Primera campaña: `Stpol-TikTok-20261221-general-01` (2026-12-21). Los siete grupos ya tienen su formulario de TikTok (los de `convalidacion`, desde el 2026-12-24).
- La música del carrusel sale de la biblioteca comercial de TikTok, con licencia para anuncios dentro de TikTok. Nunca se sube música propia.
- Las tareas de TikTok corren en la nube desde el 2026-12-21 y leen GitHub: cada cambio del repositorio debe subirse a GitHub antes de que las tareas lo usen. Son nueve: cuatro de revisión de costos y cuatro de reemplazo, que juntas corren cada 45 minutos (con Sonnet 5.6), y la verificación de conexión a las 8:05 (con Haiku). Se ven y se pausan en claude.ai/code/routines.
- **No borres el documento del día ni el de ayer** de `TikTok / Revisión de costos`: las tareas leen ahí en qué fase está cada campaña y qué reemplazos faltan. Los más antiguos (de más de 7 días) sí se pueden borrar.

## Si cambias de cuenta de Claude

Las tareas automáticas no pasan solas a otra cuenta. Todo lo necesario para volver a crearlas está en [tareas-programadas.md](tareas-programadas.md).

1. En la cuenta actual, pausa las 9 tareas de TikTok (o pide: "pausa las tareas programadas de TikTok"). Con las dos cuentas encendidas se duplican reemplazos y gasto.
2. En la cuenta nueva, conecta TikTok for Business (con acceso a la misma cuenta publicitaria), y Google Drive y Google Docs con **mktstpol@gmail.com**. Revisa que el plan aguante unas 65 ejecuciones al día.
3. Abre una sesión con este repositorio de GitHub y escribe: **nueva cuenta de claude**.
4. Al final, pon tú a mano el esfuerzo "medio" en cada tarea, si la pantalla lo permite.

Las tareas de Facebook y de reportes están apagadas y no se crean con esa frase.

## Cómo agregar un grupo nuevo a cualquier marca

1. Crear en Drive la subcarpeta dentro de la marca, en minúsculas y sin tildes.
2. Subir los flyers.
3. Escribir el mismo nombre en los asesores y cursos de la ficha de la marca.
4. Indicar a Claude la campaña de Meta que servirá de referencia, para crear su configuración.
5. Marcar esa configuración como `ACTIVA` en `config/indice.md`.

## Cómo se usa la estructura de campaña

```
CAMPAÑA    Stpol-Carlos-20261203-general-01        → marca, asesor, fecha, grupo y número
└── CONJUNTO    ... - general                      → público, S/30 diarios y WhatsApp de Carlos
    ├── AD01 - ID del flyer 1
    └── AD02 - ID del flyer 2                      → mismo texto y botón, distinto flyer (hasta 2)
```

- `AD01` significa Anuncio número 01.
- El ID del flyer es el de su archivo en Drive. Sirve para comparar flyers y no repetirlos.
- Una campaña por **asesor y grupo**. Se crea en pausa y, si todo salió bien, se **activa** al terminar: pedir que se cree ya autoriza activarla.
- Los S/30 son del conjunto y se comparten entre sus anuncios; Meta no los reparte por igual.

En las configuraciones de **formulario** no hay asesores: se crea una sola campaña por formulario.

```
CAMPAÑA    Stpol-Formulario-20261204-convalidacion-01   → marca, "Formulario", fecha, grupo y número
└── CONJUNTO    ... - convalidacion-formulario          → público
    ├── AD01 y AD02 - ID del flyer                      → botón que abre el formulario del grupo
```

El texto lleva el número de la marca: 976 344 774 en certificaciones, convalidaciones y UGEL; 987 289 910 en Stpol; 941 493 113 en SantaFe; 941 092 442 en Cintdel.

## Para qué nos ayuda

- **Crear más rápido:** una plantilla sirve para todos los asesores del grupo.
- **Partir de una campaña elegida:** cada configuración se copia de una campaña de Meta que tú señalas.
- **Reducir errores de número:** el botón y el enlace usan el celular del mismo asesor.
- **Ordenar:** los nombres muestran marca, asesor, fecha y grupo.
- **Comparar:** resultados por asesor, grupo y flyer.
- **Controlar el gasto:** nada se activa sin tu aprobación.
- **Detectar problemas:** números que no son del asesor y ofertas por aclarar en los textos.
- **Prepararse para la nube:** las instrucciones están listas para subir a GitHub.

## Lo que todavía no está probado (2026-12-03)

- Crear una campaña con esta plantilla.
- Que la nube lea las instrucciones desde GitHub.
- Que una tarea se ejecute sola a una hora fija.

## Siguiente paso

Pedir las campañas por asesor y grupo: se crean y se activan en el mismo pedido.
