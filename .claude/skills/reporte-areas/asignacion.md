# Asignación de campañas a grupos y equipos

Tabla que usa la skill `reporte-areas`. Los reportes se hacen **por grupo** (marca y grupo), no por asesor. La edita la persona usuaria.

## 1. Equipo de cada grupo

| Marca | Grupo | También se llama | Equipo |
|---|---|---|---|
| Stpol | general | todos, virtual | Deysi |
| Stpol | presencial | presencial Ayacucho | Deysi |
| Stpol | convalidacion | convalidaciones educación | **Aníbal** |
| SantaFe | titulacion | santa fe virtual, santa fe general, todos | Deysi |
| SantaFe | certificacion | certificate, formación continua | Deysi |
| SantaFe | convalidacion | convalidaciones y titulaciones | **Aníbal** |
| Cintdel | general | todos, virtual | Deysi |

Aníbal solo tiene los grupos de convalidación de SantaFe y de Stpol. Todos los demás grupos son de Deysi.

## 2. Cómo sacar marca y grupo del nombre de la campaña

Sin distinguir mayúsculas ni tildes.

1. **Campaña del sistema** (`Marca-Formulario-AAAAMMDD-grupo-NN` o `Marca-Asesor-AAAAMMDD-grupo-NN`): la marca y el grupo están en el nombre.
2. **Las demás campañas** (`PAOLO-…`, `YANI-…` y otras):
   - **Marca:**
     - `STPOL` → Stpol;
     - `SANTA FE`, `SANTA-FE` o `SANTAFE` → SantaFe;
     - `CINTDEL` → Cintdel.
   - **Grupo**, en este orden:
     1. `CONVALID` → convalidacion;
     2. `CERTIFIC` → certificacion;
     3. `PRESENCIAL` → presencial;
     4. si no tiene ninguna de esas palabras → `general` en Stpol y Cintdel, y `titulacion` en SantaFe. Así se tratan `TODOS`, `GENERAL`, `VIRTUAL` y `TITULACION`.

   Ejemplos:

   | Campaña | Grupo |
   |---|---|
   | `YANI-FORMULARIO-SANTA FE-CONVALIDACIONES - TITULACIONES` | SantaFe convalidacion |
   | `PAOLO-SANTA-FE-ROCIO-TODOS-03-CERTIFICATE` | SantaFe certificacion |
   | `YANI-FORMULARIO-SANTA FE -TODOS` | SantaFe titulacion |

3. Las copias (`- Copia`, `-V2`) van al mismo grupo que su original.

## 3. Casos especiales

| Campaña | Va a |
|---|---|
| `ejemplo` | Marketing (capacitación) |
| `stpol - todos` | Stpol general |
| `Yani - STPOL - Convalidación - Auxiliar de Educación - 01` | Stpol convalidacion. Está eliminada, pero su gasto se conserva |

## 4. Asesores

Los reportes no se separan por asesor. Ana María no está activa: sus campañas anteriores (`SantaFe-AnaMaria-…`) cuentan en el grupo que dice su nombre.

## 5. Lo que no encaja

Va como **pendiente** en el reporte general, con su importe y el motivo. No se asigna por parecido. Por ejemplo: una campaña sin marca reconocible, o con más de una marca.
