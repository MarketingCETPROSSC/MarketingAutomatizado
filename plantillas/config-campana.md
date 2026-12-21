# Molde de configuración de campaña

Cada configuración sale de una campaña de Meta que la persona usuaria elige por estar bien escrita y configurada.

## Cómo extraerla (solo lectura en Meta)
1. Pedir la campaña de referencia, la marca y el grupo.
2. Consultar con el conector `Meta Ads`, solo en la cuenta `593147022047303`: con `ads_get_ad_entities`, objetivo, presupuestos, optimización, facturación, puja, destino, `promoted_object`, `targeting`, gasto y resultados; con `ads_get_creatives`, título, texto y botón (`call_to_action_type`).
3. Revisar errores antes de copiar: título que parece saludo de chat, precios distintos entre campañas, texto que pide algo que el botón no hace, número que no es del asesor. Informarlos; no corregirlos sin aprobación.
4. Si es de formulario (`ON_AD`), no guardar el ID del formulario en la configuración: se toma del formulario `ACTIVO` del grupo en la ficha de la marca. Reemplazar el celular escrito por `{CELULAR_LEGIBLE}` y cualquier enlace de WhatsApp (`w.app`, `wa.me`, `api.whatsapp.com`) del texto por `https://wa.me/{CELULAR}`.
5. Guardar como `NombreMarca-config-grupo-tipo.md` (tipo `asesor` si va al WhatsApp del asesor, `formulario` si es formulario de Meta), agregar la fila en `config/indice.md` como `INACTIVA` y avisar.

El saludo automático de WhatsApp no se puede leer desde aquí.

## Secciones
Lo que se repite no se copia: está en `config/estandar-asesor.md` o `config/estandar-formulario.md`, según el tipo. La configuración empieza indicando cuál usa.

1. **Origen:** marca y grupo, campaña de referencia con ID, fecha de extracción, resultado de un día completo y por qué se eligió.
2. **Oferta:** qué se promociona, precio, beneficio que obtiene, modalidad o duración. Es referencial. Luego **Revisar antes de usar**, con los errores o dudas encontrados.
3. **Excepciones al estándar:** solo los valores de la campaña de referencia que no coinciden con el estándar (objetivo, presupuesto, optimización, puja, segmentación…). Si cambia la segmentación, se escribe completa. Si no hay diferencias: "Ninguna".
4. **Título y Texto:** en asesor, con `https://wa.me/{CELULAR}`; en formulario, con el número de la marca y la frase final para completar el formulario.
5. **TikTok** (solo en configuraciones de formulario): usa `config/estandar-tiktok-formulario.md` con la misma oferta. Lleva **Revisar antes de usar (TikTok)**, **Excepciones al estándar TikTok** (por ejemplo, departamentos con sus IDs de TikTok) y **Textos TikTok**: hasta 5, uno por línea, de hasta 100 caracteres, sin emojis, sin número ni enlace, y terminando con la invitación a completar el formulario.

Lo que falte se marca `POR COMPLETAR`. Una configuración con `POR COMPLETAR` no se usa.
