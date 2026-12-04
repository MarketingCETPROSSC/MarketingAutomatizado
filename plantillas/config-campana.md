# Molde de configuración de campaña

Cada configuración sale de una campaña de Meta que la persona usuaria elige por estar bien escrita y configurada.

## Cómo extraerla (solo lectura en Meta)
1. Pedir la campaña de referencia, la marca y el grupo.
2. Consultar en Windsor.ai (conector `facebook`, cuenta `593147022047303`) objetivo, presupuestos, optimización, facturación, puja, destino, `adset_promoted_object`, `adset_targeting`, `title`, `body`, `call_to_action_type`, gasto y conversaciones.
3. Revisar errores antes de copiar: título que parece saludo de chat, precios distintos entre campañas, texto que pide algo que el botón no hace, número que no es del asesor. Informarlos; no corregirlos sin aprobación.
4. Si es de formulario (`ON_AD`), no guardar el ID del formulario en la configuración: se toma del formulario `ACTIVO` del grupo en la ficha de la marca. Reemplazar el celular escrito por `{CELULAR_LEGIBLE}` y cualquier enlace de WhatsApp (`w.app`, `wa.me`, `api.whatsapp.com`) del texto por `https://wa.me/{CELULAR}`.
5. Guardar como `NombreMarca-config-grupo-tipo.md` (tipo `asesor` si va al WhatsApp del asesor, `formulario` si es formulario de Meta), agregar la fila en `config/indice.md` como `INACTIVA` y avisar.

El saludo automático de WhatsApp no se puede leer desde aquí.

## Secciones
1. **Origen:** marca y grupo, campaña de referencia con ID, fecha de extracción, resultado de un día completo y por qué se eligió.
2. **Oferta:** qué se promociona, precio, beneficio que obtiene, modalidad o duración. Luego **Revisar antes de usar**, con los errores o dudas encontrados.
3. **Campaña:** objetivo, categorías, presupuesto, `status: paused`.
4. **Conjunto de anuncios:** presupuesto, optimización, puja, destino, página, segmentación, `status: paused`.
5. **Anuncios:** cantidad, botón, título y texto con `https://wa.me/{CELULAR}`.

Lo que falte se marca `POR COMPLETAR`. Una configuración con `POR COMPLETAR` no se usa.
