---
name: tiktok-verificar-conexion
description: Comprueba una vez al día que el conector TikTok for Business sigue conectado a la cuenta de TikTok de `CLAUDE.md`, cuenta los días desde la última conexión y deja un documento en Drive. La ejecuta la tarea programada diaria de TikTok; usar también cuando se pregunte si TikTok sigue conectado. Para Meta se usa `verificar-conexion`.
---

# Verificar la conexión con TikTok

Solo lectura. No pausa, no activa ni cambia nada en TikTok.

## 1. Comprobar
- Fecha de hoy en hora de Lima.
- Llamar una sola vez a `advertiser_info_get` del conector `TikTok for Business`, con la cuenta de TikTok de `CLAUDE.md` y los campos `advertiser_id`, `name`, `status`, `balance` y `currency`.
- Está **conectada** si responde con `code: 0` y trae esa cuenta.
- Si el conector no está, pide volver a conectarse, da error de autorización o no trae la cuenta: **no conectada**.
- Anotar también el `status` de la cuenta y el saldo (`balance`), sin juzgarlos.

## 2. Contar los días
- La fecha de la última conexión está en `CLAUDE.md`, fila "Cuenta de TikTok".
- Días = hoy − esa fecha. Cuándo vence la autorización de TikTok está `POR CONFIRMAR`: por eso no hay aviso "pronto" y el aviso sale solo cuando ya no conecta.

## 3. Dejar registro en Drive
Crear un documento nuevo con `create_file` (`contentMimeType: text/plain`) en la subcarpeta `TikTok / Conexión TikTok` de `Registro de tareas` (ID en `CLAUDE.md`).

| Situación | Título |
|---|---|
| Conectada | `Conexión TikTok OK AAAA-MM-DD - día N` |
| No conectada | `RECONECTAR TIKTOK AAAA-MM-DD` |

Contenido simple:
- Fecha y hora de Lima, resultado, días desde la última conexión, estado y saldo de la cuenta.
- Si no está conectada: el error recibido y "Volver a conectar en Claude: Conectores → TikTok for Business → Conectar. Después, pedir a Claude que actualice la fecha de conexión de TikTok en CLAUDE.md."

No editar, mover, compartir ni borrar archivos de Drive. Terminar con un resumen de una línea.
