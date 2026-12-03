---
name: crear-campana
description: Crea en pausa campañas de Meta Ads, una por asesor de venta y grupo, para Stpol, SantaFe o Cintdel con las piezas más recientes de Drive y la configuración marcada ACTIVA. Usar cuando se pida crear o preparar campañas.
---

# Crear campaña en pausa

1. Leer `reglas/` y `config/indice.md`. Para cada marca y grupo pedido, tomar la única configuración `ACTIVA` y leer solo ese archivo. Si no hay ninguna, hay varias o tiene `POR COMPLETAR`, no crear ese grupo e informarlo.
2. Leer `marcas/<marca>.md`. Se crea una campaña por cada asesor `ACTIVO` y cada grupo suyo con configuración `ACTIVA`, dentro de lo pedido. Un asesor que no esté `ACTIVO`, no tenga celular o no pertenezca al grupo no se usa.
3. En las carpetas de Drive del mismo grupo, listar imágenes y videos directos ordenados por fecha de modificación. No usar carpetas `BLOQUEADA`.
4. Leer el contenido de cada candidata y descartar duplicados. Tomar las 4 más recientes que pasen la revisión; si se descarta una, decirlo.
5. Si faltan piezas, asesor, celular o página: no crear; informar lo que falta.
6. Tomar título y texto de la configuración y reemplazar `{CELULAR}` por el celular del asesor. Comprobar que no quede `{CELULAR}`, un enlace `w.app` ni el número de otra persona.
7. Mostrar el resumen (campañas por asesor y grupo, celulares, piezas, texto final, segmentación, presupuesto diario por campaña y total) y esperar aprobación, salvo que el pedido ya apruebe ese lote.
8. Crear campaña, conjunto y 4 anuncios con `status: paused`. En `whatsapp_phone_number` va el celular del asesor, nunca el número de la marca.
9. Si una acción pide `confirmation_token`, no confirmarla sin aprobación.
10. Si un paso falla o no se sabe si se creó, no repetirlo a ciegas: consultar primero.
11. Registrar cada campaña en `campanas/<nombre de campaña>.md` (identificadores, asesor, grupo, configuración, piezas) y en la hoja de control.
12. Nunca activar. La activación se pide aparte.

No duplicar la campaña de referencia: la copia conserva el WhatsApp de su asesor.

## Nombres
| Nivel | Formato | Ejemplo |
|---|---|---|
| Campaña | `Marca-NombreAsesor-AAAAMMDD-grupo-NN` | `SantaFe-Rocio-20261203-titulacion-01` |
| Conjunto | `<campaña> - <configuración>` | `SantaFe-Rocio-20261203-titulacion-01 - titulacion` |
| Anuncios | `<campaña> - AD01` … `AD04` | |
| Registro | `<campaña>.md` | |

Fecha de Lima. `NN` es consecutivo por asesor, grupo y día; antes de asignarlo, revisar `campanas/` y Meta. Nombres de asesor sin espacios ni tildes. El `.md` va solo en el archivo, no en Meta.

## Cómo llega la pieza a Meta
Cada pieza se sube una sola vez y se reutiliza en las campañas de todos los asesores del grupo.

- **Imagen por ventana de carga** (`upload_files`, `create_ad_image`, hasta 20 por vez): probado. Necesita a una persona.
- **Imagen por enlace** `https://lh3.googleusercontent.com/d/ID` en el campo `picture`: probado una vez. El archivo debe estar compartido como "cualquier persona con el enlace".
- **Video**: se sube con `create_ad_video` por ventana de carga y necesita miniatura. No probado.
