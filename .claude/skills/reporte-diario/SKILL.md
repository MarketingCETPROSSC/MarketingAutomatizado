---
name: reporte-diario
description: Genera el reporte de costo por conversación de las campañas de Meta Ads y señala las que superan los límites. Usar cuando se pida un reporte de campañas.
---

# Reporte diario

1. Consultar con el conector `Meta Ads` (`ads_get_ad_entities`, nivel `campaign`, solo la cuenta `593147022047303`): `id`, `name`, `effective_status`, `objective`, `amount_spent`, `impressions`, `link_click`, `results` y `cost_per_result`. El indicador de `results` dice si son conversaciones iniciadas o formularios. Pedir todas las páginas (`next_cursor`) y distinguir las campañas por `id`, porque hay nombres repetidos.
2. Indicar el periodo exacto y advertir que el día en curso está incompleto.
3. Calcular costo por conversación = gasto / conversaciones. En campañas de formulario, costo por formulario = gasto / formularios. No mezclar ambos. Separar por marca, grupo, asesor y tipo de optimización. En campañas llamadas `Marca-NombreAsesor-AAAAMMDD-grupo-NN`, tomar esos datos del nombre; las que no sigan ese formato van como "sin clasificar". Comparar a los asesores de un mismo grupo y señalar repartos muy desiguales.
4. Marcar `PAUSAR` o `REVISAR` con los límites por marca y tipo de `reglas/aprobacion-y-gasto.md`.
5. Conversaciones no son matrículas: no afirmar rentabilidad sin datos de ventas.
6. Si corre la tarea programada (cada día a las 23:30 de Lima), agregar el resumen del presupuesto automático del día. Para eso, leer los documentos `Revisión …` y `Reemplazo …` de hoy en `Revisión de costos` y anotar:
   - total gastado por marca y tipo;
   - subidas, bajadas y pausas, y las campañas con mayor presupuesto diario al cierre;
   - reemplazos creados o no creados.
7. Guardar el reporte como archivo nuevo en Drive. La tarea programada lo guarda con `create_file` (`contentMimeType: text/plain`) en la subcarpeta `Reporte diario` de `Registro de tareas` (ID en `CLAUDE.md`), con el título `Reporte AAAA-MM-DD`. No modificar campañas ni otros archivos.
