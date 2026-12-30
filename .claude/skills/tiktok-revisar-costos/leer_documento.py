#!/usr/bin/env python3
"""Lee el JSON de read_doc (Google Docs) del documento del día de TikTok y dice
dónde está cada parte, qué se contó y qué reemplazos siguen pendientes.
Uso: python3 leer_documento.py <archivo.json>
No cambia nada."""
import json
import re
import sys

VT = "\u000b"  # salto de línea dentro de un mismo párrafo


def cargar(ruta):
    datos = json.load(open(ruta, encoding="utf-8"))
    return datos.get("content", datos)


def parrafos(doc):
    cuerpo = doc["tabs"][0]["documentTab"]["body"] if doc.get("tabs") else doc["body"]
    for e in cuerpo["content"]:
        if "paragraph" not in e:
            continue
        texto = "".join(x.get("textRun", {}).get("content", "") for x in e["paragraph"]["elements"])
        yield e["startIndex"], e["endIndex"], texto.rstrip("\n")


def main():
    doc = cargar(sys.argv[1])
    sal = {"titulo": doc.get("title"), "revisionId": doc.get("revisionId"), "errores": []}
    revisiones, pendientes, cerrados, cierre = [], [], {}, None
    pausas = cambios = 0
    for ini, fin, t in parrafos(doc):
        if t.startswith("RESUMEN |"):
            sal["resumen"] = {"startIndex": ini, "endIndex": fin - 1, "texto": t.split(VT)}
        elif t.strip() == "REVISIONES":
            sal["insertar_revision_en"] = fin
        elif re.match(r"Revisión \d\d:\d\d", t):
            revisiones.append(t)
            m = re.search(r"(\d+) pausadas? - (\d+) cambios?", t)
            if m:
                pausas += int(m[1])
                cambios += int(m[2])
        elif t.startswith("REEMPLAZO PENDIENTE |"):
            pendientes.append({"id": t.split("|")[1].strip(), "linea": t, "insertar_reemplazo_en": fin})
        elif t.startswith("REEMPLAZO |"):
            p = [x.strip() for x in t.split("|")]
            cerrados.setdefault(p[1], []).append(p[2])
        elif t.startswith("CIERRE DEL DÍA ANTERIOR:"):
            cierre = t
        elif t.startswith("ESTADO FORMULARIOS |"):
            lineas = t.split(VT)
            filas = [x for x in lineas if re.match(r"\d{10,} \|", x)]
            sal["estado"] = {"startIndex": ini, "endIndex": fin - 1, "encabezado": lineas[0],
                             "filas": len(filas), "tabla": filas}
            ids = [f.split("|")[0].strip() for f in filas]
            if len(ids) != len(set(ids)):
                sal["errores"].append("hay campañas repetidas en ESTADO FORMULARIOS")
            mal = [f for f in filas if f.count("|") != 8]
            if mal:
                sal["errores"].append(f"{len(mal)} filas del estado no tienen 9 columnas")
    abiertos = [p for p in pendientes
                if not cerrados.get(p["id"]) or cerrados[p["id"]][-1] == "NO CREADO - ESPERA PIEZA"]
    sal["conteo"] = {"revisiones": len(revisiones), "pausas": pausas, "cambios": cambios,
                     "reemplazos_creados": sum(x.startswith("CREADO") for v in cerrados.values() for x in v)}
    sal["ultima_revision"] = revisiones[0] if revisiones else None
    sal["cierre_dia_anterior"] = cierre
    sal["reemplazos_pendientes"] = abiertos
    sal["reemplazos_cerrados"] = cerrados
    for parte in ("resumen", "insertar_revision_en", "estado"):
        if parte not in sal:
            sal["errores"].append(f"falta la parte: {parte}")
    print(json.dumps(sal, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
