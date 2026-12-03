# Historial de cambios (temporal)

Registra los cambios hechos **durante la construcción** de la estructura. No registra el uso (campañas, reportes ni activaciones). Las skills no lo leen ni lo escriben. Se eliminará al terminar la construcción.

Hora de Lima.

## 2026-12-03 09:32 — Fichas de marca estandarizadas

**Nuevo**
- `plantillas/ficha-marca.md`: estructura única para las fichas de marca.

**Modificado**
- `marcas/stpol.md`, `marcas/santa-fe.md`, `marcas/cintdel.md`: mismas ocho secciones, solo datos para publicar. Se quitaron razón social y RUC.
- Se separan los números de la marca (impresos en las piezas) de los celulares de asesores (destino del botón).
- Alex (Stpol) queda sin celular: el que figuraba, 51987289910, es número de la marca.
- `reglas/revision-antes-de-publicar.md`: que la pieza y el botón tengan números distintos es correcto; solo se avisa si el número impreso no está registrado en la marca.
- `.claude/skills/crear-campana/SKILL.md`, `CLAUDE.md`, `campanas/2026-12-03-lote-01.md`: misma regla de números.

## 2026-12-03 09:21 — Configuraciones por marca y asesores

**Nuevo**
- `config/indice.md`: índice por marca con columna Estado (`ACTIVA` / `INACTIVA`). Todas quedan `INACTIVA`.
- `config/Stpol-config-estandar.md`, `config/Stpol-config-regional.md`, `config/SantaFe-config-estandar.md`, `config/Cintdel-config-estandar.md` (incompleta).
- `historialDeCambios.md`.

**Eliminado**
- `config/configuracion-estandar.md`: reemplazado por las configuraciones de cada marca. La segmentación regional pasó a `Stpol-config-regional.md`; la sección sobre cómo llega la pieza a Meta pasó a la skill `crear-campana`.

**Modificado**
- Nombre de campaña: de `MARCA-ASESOR-PRODUCTO-AAAAMMDD` a `Marca-NombreAsesor-AAAAMMDD`.
- Estructura: de una campaña por marca a una campaña por asesor.
- `marcas/stpol.md`, `marcas/santa-fe.md`, `marcas/cintdel.md`: tabla de asesores con celular y estado; la página de Facebook queda en la configuración (Cintdel: pendiente).
- `.claude/skills/crear-campana/SKILL.md`: usa la configuración `ACTIVA` y crea una campaña por asesor.
- `.claude/skills/reporte-diario/SKILL.md`: separa resultados también por asesor.
- `reglas/revision-antes-de-publicar.md`: el botón usa el celular del asesor; si la pieza muestra otro número, se avisa.
- `CLAUDE.md`: nuevo orden de lectura.
- `campanas/2026-12-03-lote-01.md`: adaptado al nuevo nombre y a campañas por asesor.

**Sin cambios en la entrega de anuncios:** objetivo, optimización por conversaciones, presupuesto de S/30 por conjunto y segmentación estándar se mantienen.

## 2026-12-03 08:58 — Creación inicial

- `CLAUDE.md`, `reglas/` (2 archivos), `config/configuracion-estandar.md`, `marcas/` (3 archivos), `.claude/skills/` (`crear-campana`, `reporte-diario`), `plantillas/textos-anuncio.md`, `campanas/2026-12-03-lote-01.md`.
