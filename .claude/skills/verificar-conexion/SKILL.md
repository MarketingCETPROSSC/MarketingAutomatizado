---
name: verificar-conexion
description: Comprueba una vez al día que el conector Meta Ads sigue conectado a la cuenta publicitaria, cuenta los días desde la última conexión y deja un documento en Drive. La ejecuta la tarea programada diaria; usar también cuando se pregunte si Meta sigue conectado.
---

# Verificar la conexión con Meta

Solo lectura. No pausa, no activa ni cambia nada en Meta.

## 1. Comprobar
- Fecha de hoy en hora de Lima.
- Llamar una sola vez a `ads_get_ad_accounts` del conector `Meta Ads` (con `scheduled_task_run: true` cuando corre la tarea programada).
- Buscar la cuenta indicada en `CLAUDE.md` ("Dónde está cada cosa"). Está **conectada** si aparece con `is_ads_mcp_enabled: true` e `is_queryable: true`.
- Si el conector no responde, pide volver a conectarse, da error de autorización o la cuenta no aparece o no es consultable: **no conectada**.

## 2. Contar los días
- La fecha de la última conexión está en `CLAUDE.md`, fila "Cuenta publicitaria".
- Días = hoy − esa fecha. La autorización de Facebook vence más o menos a los 60 días.

## 3. Dejar registro en Drive
Crear un documento nuevo con `create_file` (`contentMimeType: text/plain`) en la subcarpeta `Conexión Meta` de `Registro de tareas` (ID en `CLAUDE.md`).

| Situación | Título |
|---|---|
| Conectada y menos de 55 días | `Conexión OK AAAA-MM-DD - día N` |
| Conectada y 55 días o más | `RECONECTAR PRONTO AAAA-MM-DD - día N` |
| No conectada | `RECONECTAR META AAAA-MM-DD` |

Contenido simple:
- Fecha y hora de Lima, resultado y días desde la última conexión.
- Si no está conectada: el error recibido.
- Si dice RECONECTAR: "Volver a conectar en Claude: Plugins → Meta Ads → Conectar. Después, pedir a Claude que actualice la fecha de conexión en CLAUDE.md."

No editar, mover, compartir ni borrar archivos de Drive. Terminar con un resumen de una línea.
