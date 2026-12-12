---
name: reporte-areas
description: Genera cada mañana los reportes de inversión publicitaria por grupo de las dos áreas comerciales (Deysi, matrículas; Aníbal, convalidaciones) y un reporte general de control, con el consumo de Meta Ads, los comprobantes de pago de Meta y los cargos del BCP. El día 1 de cada mes agrega el cierre del mes anterior. La ejecuta una tarea programada que revisa a las 9, 11, 13, 15, 17 y 19 h y solo crea los reportes cuando hay datos nuevos del día (a las 19 h, siempre); usar también cuando se pida el reporte de Deysi, de Aníbal, de las áreas o el cierre mensual.
---

# Reporte de áreas

Solo lee y crea documentos. No cambia nada en Meta, no edita, mueve ni borra archivos de Drive y no envía mensajes: el envío por WhatsApp lo hace la persona usuaria.

Fuentes, en `Registro de tareas / Reporte-Area` (IDs en `CLAUDE.md`):
- `Descargas De Meta ads`: los PDF de comprobantes de Meta y el documento `Pagos BCP`.
- La tabla de grupos y equipos está en [asignacion.md](asignacion.md), junto a esta skill.
- **No abrir ni listar** la carpeta de comprobantes de pago de la persona usuaria (dentro de `Reporte-Area`). Es personal y no es fuente del reporte. Solo se buscan PDF dentro de `Descargas De Meta ads`, por su ID.

Moneda PEN, hora de Lima, cuenta `593147022047303`. Calcular en céntimos enteros y mostrar con dos decimales.

## 0. ¿Toca hacer el reporte ahora?
La tarea programada revisa seis veces al día, en hora de Lima: 9:00, 11:00, 13:00, 15:00, 17:00 y 19:00. Los reportes se hacen una sola vez al día, cuando ya hay datos del día. Este paso solo se aplica en la tarea programada; si una persona pide el reporte, se hace directamente.

1. **¿Ya se hizo hoy?** Buscar en la carpeta `Deysi` (por su ID, `search_files` con `title = 'Reporte Deysi <día reportado>'`). Si existe, terminar sin crear nada: "Reporte del día ya creado".
2. **¿Hay datos nuevos hoy?** Listar `Descargas De Meta ads` y mirar las fechas de los archivos, pasadas a hora de Lima:
   - un PDF con `createdTime` de hoy (se subió un pago nuevo), o
   - el documento `Pagos BCP` con `modifiedTime` de hoy (se anotó un cargo).
3. **Si hay alguno de los dos**, hacer los reportes (pasos 1 a 8).
4. **Si no hay ninguno**, esperar a la siguiente revisión: no crear documentos y terminar con "Sin PDF ni cambios en Pagos BCP hoy; se espera a la revisión de las HH:00".
5. **En la última revisión (19:00)**, si sigue sin datos nuevos, hacer igual los reportes con lo que haya. El reporte general empieza con el aviso "Sin pago nuevo registrado hoy", para que el día no quede sin reporte.

## 1. Fechas
- Hoy en hora de Lima. El **día reportado** es ayer (día cerrado).
- El **acumulado del mes** va del día 1 del mes del día reportado hasta ese día.
- **Cierre mensual:** si hoy es día 1, el día reportado es el último del mes anterior y, además de los reportes diarios, se crean los reportes de cierre de ese mes (paso 7).
- Si se pide otro día o mes, usar ese.

## 2. Pagos a Meta (PDF)
1. Listar los PDF de `Descargas De Meta ads` con `search_files` (`'<ID>' in parents`) y leer con `read_file_content` los que tengan pagos del mes que se reporta.
2. Del encabezado sacar:
   - estado (`Pagado` u otro);
   - total;
   - fecha y hora del comprobante;
   - número de referencia;
   - identificador de la transacción.

   No copiar los dígitos de la tarjeta.
3. Del detalle, una fila por **bloque de campaña**:
   - Es la línea `Nombre De D mmm. AAAA, hh:mm a. m. a D mmm. AAAA, hh:mm a. m. S/x,xx`, y se guarda también su periodo.
   - La línea siguiente, con "Impresiones", es el desglose del conjunto: no se suma.
   - Dos bloques con el mismo nombre son cargos distintos: se conservan los dos.
4. Los montos vienen como `S/1.143,50` (punto de miles y coma decimal).
5. Comprobar que la suma de los bloques sea igual al total. Si no, mostrar la diferencia en el reporte general, sin ajustarla.
6. **Duplicados:** un mismo identificador de transacción es el mismo pago, aunque el archivo tenga otro nombre o un sufijo `(1)`. Si cambió de pendiente a pagado, cuenta una vez como pagado.
7. Solo los pagados suman al total pagado. Los fallidos, rechazados o pendientes se listan aparte.
8. Si un PDF vuelve sin texto (Drive puede tardar unos minutos en leerlo), anotarlo como "PDF sin leer todavía" en el reporte general y seguir con lo demás.

## 3. Cargos del BCP
1. Buscar el documento `Pagos BCP` en `Descargas De Meta ads` y leerlo.
2. Cada línea de datos tiene el formato `AAAA-MM-DD | monto BCP`: la fecha del cargo y su monto en soles, con punto decimal. Las demás líneas (títulos, vacías) se ignoran.
3. Unir por fecha: cada línea con los PDF pagados que tengan esa fecha de pago.
   - Si en una fecha hay un PDF y una línea, se unen directamente.
   - Si hay varios en la misma fecha, se compara el total BCP de la fecha con el total Meta de la fecha.
   - Una fecha con PDF y sin línea queda como "cargo BCP pendiente": no es cero.
   - Una línea sin PDF de esa fecha se lista en el reporte general como "sin comprobante".
4. Por pago: diferencia = BCP − Meta, y porcentaje = diferencia / Meta × 100. No llamarla comisión.
5. **Reparto entre equipos de la diferencia de cada pago:**
   - fórmula: diferencia × importe del equipo en ese comprobante / total del comprobante. Se aplica también a Marketing y a pendiente;
   - redondear a céntimos y dejar el residuo en el equipo con mayor importe, para que el total cuadre;
   - etiquetarlo como "estimación proporcional".

## 4. Consumo en Meta
Conector `Meta Ads`, `ads_get_ad_entities`, solo la cuenta `593147022047303`. Usar `scheduled_task_run: true` en la tarea programada.
- **Por campaña:**
  - nivel `campaign`, `time_range` del acumulado del mes, `time_increment: "1"`;
  - campos `id`, `name`, `effective_status`, `amount_spent`, `results` y `cost_per_result`;
  - incluir campañas pausadas, archivadas y eliminadas: verificar con `ads_get_field_context` los valores de `effective_status` y filtrar con todos;
  - pedir todas las páginas.
- **Total de la cuenta:** nivel `account`, mismo periodo y `time_increment`, campo `amount_spent`. Si la suma de campañas no da el total de la cuenta, la diferencia va como "sin detalle por campaña" en el reporte general.
- **Resultados:**
  - `actions:leadgen.other` son **formularios**;
  - `actions:onsite_conversion.messaging_conversation_started_7d` son **conversaciones iniciadas**;
  - "Not available" cuenta como 0.

  No sumar formularios con conversaciones.
- Si Meta falla, igual se hacen los reportes con los pagos y se avisa al inicio: "Consumo de Meta no disponible hoy".

## 5. Clasificar por grupo
Con [asignacion.md](asignacion.md), cada campaña de Meta y cada bloque de PDF lleva:
- marca, grupo y equipo (los de convalidación son de Aníbal; los demás, de Deysi; `ejemplo` es de Marketing);
- canal: Formulario si el nombre tiene `FORMULARIO` o sus resultados son formularios; WhatsApp si son conversaciones;
- el nombre original.

Lo que no se pueda asignar va como pendiente. No se separa por asesor.

## 6. Cálculos
- **Consumo (Meta):** por equipo, grupo y campaña, el día reportado y el acumulado del mes. Por equipo, también una fila por día del mes.
- **Resultados:**
  - costo por formulario = gasto / formularios;
  - costo por conversación = gasto / conversaciones;
  - con denominador 0: "no calculable".
- **Ventas, matrículas e ingresos:** "pendiente: lo informa el área". No inventar conversión, costo por venta ni ROAS.
- **Pagos (PDF y BCP):** por comprobante, el importe de cada equipo y grupo según sus bloques; el cargo BCP y la diferencia repartida; los totales pagados por fecha de pago.
- **Control:** Deysi + Aníbal + Marketing + pendiente = total de Meta, en consumo y en cada comprobante. Si no cuadra, mostrar la diferencia.
- Los días sin comprobante o sin cargo BCP se muestran como "sin registro", nunca como cero.

## 7. Crear los documentos
Con `create_file`, `contentMimeType: text/html` y el contenido en `textContent`. Drive los convierte en documentos de Google con formato, que se pueden descargar en PDF.

**Formato** (aprobado por la persona usuaria el 2026-12-11):
- Siempre empezar con este estilo:
  ```html
  <html><head><meta charset="utf-8"><style>
  body{font-family:Arial;font-size:10pt}
  h1{color:#1a3c6e;font-size:16pt}
  h2{color:#1a3c6e;font-size:12pt;border-bottom:1px solid #1a3c6e}
  table{border-collapse:collapse;width:100%}
  th{background:#1a3c6e;color:#ffffff;padding:4px;border:1px solid #999;text-align:left}
  td{padding:4px;border:1px solid #999}
  td.n{text-align:right}
  tr.total td{background:#dfe7f3;font-weight:bold}
  p.nota{color:#666;font-size:9pt}
  </style></head><body>
  ```
- Usar `h1` para el título del equipo, `h2` para cada sección y `<table>` con fila `<th>` para cada tabla.
- **Montos:** en celdas `td class="n"`, con "S/", separador de miles y dos decimales (`S/ 1,123.12`).
- **Totales:** en `tr class="total"`.
- **Notas y limitaciones:** en `p class="nota"`.
- **Sin celdas combinadas.** Nunca usar `colspan` ni `rowspan`: Drive corre las celdas al convertirlas. Las celdas que sobran en una fila de total quedan vacías.
- **Texto:** solo el HTML, sin Markdown (`**`, `|`, `#`).

### Reportes diarios (todos los días)
**1. `Reporte Deysi AAAA-MM-DD`** (día reportado), en la carpeta `Deysi`:
- **Encabezado:** "Equipo Matrículas — Deysi", día reportado, acumulado del mes, base ("consumo en Meta"; "pagos" en la sección de pagos) y hora de corte.
- **Resumen por grupo:** marca | grupo | gasto del día | acumulado del mes | formularios del día | costo por formulario | conversaciones del día | costo por conversación. Los grupos son Stpol general, Stpol presencial, SantaFe titulación, SantaFe certificación y Cintdel general. Aparecen todos, aunque no hayan gastado.
- **Detalle de cada grupo:** campaña | canal | estado | gasto del día | acumulado | resultados | costo por resultado.
- **Total del equipo** del día y del mes. Pagos del equipo según comprobantes, diferencia bancaria estimada y desembolso estimado, si están conciliados.
- **Acumulado por día:** fecha | total del equipo.
- **Observaciones:** pausas, pendientes y limitaciones.

**2. `Reporte Aníbal AAAA-MM-DD`**, en la carpeta `Anibal`:
- Igual que el de Deysi, con "Equipo Convalidaciones — Aníbal" y solo los grupos Stpol convalidación y SantaFe convalidación.
- Las campañas eliminadas con gasto (por ejemplo, Mayra) se incluyen sin mostrarlas como activas.

**3. `Reporte general AAAA-MM-DD`**, en la carpeta `Reporte-Area`. Es solo para la persona usuaria:
- **Consumo por día del mes:** fecha | Meta | Deysi | Aníbal | Marketing | pendiente.
- **Pagos del mes:** fecha de pago | referencia | Meta | BCP | diferencia | % | periodo facturado | hora de pago | estado.
- **Reparto de cada comprobante** por equipo y grupo, y si sus bloques cuadran con el total.
- **Pendientes de asignar:** campaña | importe | motivo.
- **Avisos:** PDF sin leer, PDF duplicados, cargos BCP pendientes y diferencias sin explicar.
- **Mensajes para WhatsApp**, listos para copiar. Usar "Buenos días" o "Buenas tardes" según la hora en que se enviarán:
  - **Deysi:** "Buenas tardes, señorita Deysi. Le comparto el reporte de inversión publicitaria del periodo indicado. Por favor, indíqueme cuántos leads recibió cada grupo durante ese periodo para realizar el seguimiento correspondiente."
  - **Aníbal:** "Buenas tardes, señor Aníbal. Le comparto el reporte de inversión publicitaria de sus campañas. Por favor, indíqueme cuántos leads recibió por cada campaña durante el periodo indicado."

### Cierre mensual (solo el día 1)
Además de los tres reportes diarios, crear:
- `Cierre Deysi AAAA-MM` en `Deysi` y `Cierre Aníbal AAAA-MM` en `Anibal`. Cada uno lleva:
  - el mes completo por grupo: gasto, formularios, conversaciones y costos;
  - el total del equipo;
  - el gasto por día;
  - los pagos del mes del equipo según comprobantes;
  - la diferencia bancaria estimada y el desembolso estimado;
  - lo que quedó pendiente.
- `Cierre general AAAA-MM` en `Reporte-Area`, con:
  - la conciliación del mes: consumo de Meta por equipo, pagos a Meta, cargos BCP, diferencia y pendientes;
  - la lista de pagos sin comprobante o sin cargo BCP. Si hay alguno, el cierre dice "provisional", no "definitivo".

### Reglas de todos los documentos
- Ningún reporte de un área lleva datos de la otra.
- No incluir datos de alumnos ni de interesados.
- Si un documento no se puede crear, decirlo en el resumen final.

## 8. Resumen final
Terminar con un resumen breve:
- día reportado;
- total de Meta del día y del mes;
- totales de Deysi, Aníbal y pendiente;
- pagos nuevos encontrados;
- diferencias sin explicar;
- documentos creados, incluido el cierre si es día 1.
