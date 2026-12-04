---
name: reporte-diario
description: Genera el reporte de costo por conversación de las campañas de Meta Ads y señala las que superan los límites. Usar cuando se pida un reporte de campañas.
---

# Reporte diario

1. Consultar en Windsor.ai (conector `facebook`, cuenta `593147022047303`): campaign, campaign_status, adsset_optimization_goal, spend, impressions, link_clicks, actions_onsite_conversion_messaging_conversation_started_7d y, para campañas de formulario, actions_onsite_conversion_lead_grouped.
2. Indicar el periodo exacto y advertir que el día en curso está incompleto.
3. Calcular costo por conversación = gasto / conversaciones. En campañas de formulario, costo por formulario = gasto / formularios. No mezclar ambos. Separar por marca, grupo, asesor y tipo de optimización. En campañas llamadas `Marca-NombreAsesor-AAAAMMDD-grupo-NN`, tomar esos datos del nombre; las que no sigan ese formato van como "sin clasificar". Comparar a los asesores de un mismo grupo y señalar repartos muy desiguales.
4. Marcar `PAUSAR` o `REVISAR` con los límites por marca y tipo de `reglas/aprobacion-y-gasto.md`.
5. Conversaciones no son matrículas: no afirmar rentabilidad sin datos de ventas.
6. Guardar el reporte como archivo nuevo en Drive. No modificar campañas.
