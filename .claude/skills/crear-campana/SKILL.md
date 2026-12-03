---
name: crear-campana
description: Crea en pausa campañas de Meta Ads, una por asesor de venta, para Stpol, SantaFe o Cintdel con las piezas más recientes de Drive y la configuración marcada ACTIVA. Usar cuando se pida crear o preparar campañas.
---

# Crear campaña en pausa

1. Leer `reglas/` y `config/indice.md`. En la sección de la marca, tomar la única configuración con estado `ACTIVA` y leer solo ese archivo. Si no hay ninguna o hay varias, no crear e informarlo.
2. Leer `marcas/<marca>.md`. Se crea una campaña por cada asesor pedido; si el pedido no nombra asesores, por cada asesor `ACTIVO`. Un asesor que no esté `ACTIVO` o no tenga celular no se usa.
3. En las carpetas de la marca en Drive, listar imágenes y videos ordenados por fecha de modificación.
4. Leer el contenido de cada candidata y descartar duplicados. Tomar las 4 más recientes que pasen la revisión; si se descarta una, decirlo.
5. Si faltan piezas, asesor, celular o página: no crear; informar lo que falta.
6. Mostrar el resumen (campañas por asesor, celulares, piezas, textos, segmentación, presupuesto diario por campaña y total) y esperar aprobación, salvo que el pedido ya apruebe ese lote.
7. Por cada asesor, crear campaña, conjunto y 4 anuncios con `status: paused`. Nombre: `Marca-NombreAsesor-AAAAMMDD` con la fecha de Lima. En `whatsapp_phone_number` va el celular de ese asesor, nunca el número de la marca impreso en la pieza.
8. Si una acción pide `confirmation_token`, no confirmarla sin aprobación.
9. Si un paso falla o no se sabe si se creó, no repetirlo a ciegas: consultar primero.
10. Registrar identificadores en `campanas/` y en la hoja de control.
11. Nunca activar. La activación se pide aparte.

## Cómo llega la pieza a Meta
Cada pieza se sube una sola vez y se reutiliza en las campañas de todos los asesores de la marca.

- **Imagen por ventana de carga** (`upload_files`, `create_ad_image`, hasta 20 por vez): probado. Necesita a una persona.
- **Imagen por enlace** `https://lh3.googleusercontent.com/d/ID` en el campo `picture`: probado una vez. El archivo debe estar compartido como "cualquier persona con el enlace".
- **Video**: se sube con `create_ad_video` por ventana de carga y necesita miniatura. No probado.
