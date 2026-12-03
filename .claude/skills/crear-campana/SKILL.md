---
name: crear-campana
description: Crea en pausa campañas de Meta Ads para STPOL, Santa Fe o CINTDEL con las piezas más recientes de Drive y la configuración estándar. Usar cuando se pida crear o preparar campañas.
---

# Crear campaña en pausa

1. Leer `reglas/`, `config/configuracion-estandar.md` y `marcas/<marca>.md`.
2. En las carpetas de la marca en Drive, listar imágenes y videos ordenados por fecha de modificación.
3. Leer el contenido de cada candidata y descartar duplicados. Tomar las 4 más recientes que pasen la revisión; si se descarta una, decirlo.
4. Si faltan insumos, número de WhatsApp confirmado o página: no crear; informar lo que falta.
5. Mostrar el resumen (piezas, textos, número, presupuesto, segmentación) y esperar aprobación, salvo que el pedido ya apruebe ese lote.
6. Crear campaña, conjunto y 4 anuncios con `status: paused`.
7. Si una acción pide `confirmation_token`, no confirmarla sin aprobación.
8. Si un paso falla o no se sabe si se creó, no repetirlo a ciegas: consultar primero.
9. Registrar identificadores en `campanas/` y en la hoja de control.
10. Nunca activar. La activación se pide aparte.
