#!/usr/bin/env python3
"""Documento del día de TikTok (`Revisión TikTok AAAA-MM-DD`): lo lee y prepara
lo que hay que escribir, ya con formato. No se conecta a nada ni cambia nada.

  python3 documento.py leer      <doc.json>               partes, conteos y pendientes
  python3 documento.py crear     <datos.json> <sal.html>  documento nuevo (HTML para create_file)
  python3 documento.py revision  <doc.json> <datos.json>  argumentos de update_doc
  python3 documento.py reemplazo <doc.json> <datos.json>  argumentos de update_doc
  python3 documento.py comprobar <doc.json> <datos.json>  después de escribir la revisión

<doc.json> es la respuesta de read_doc. El formato de <datos.json> está en documento-del-dia.md."""
import html
import json
import re
import sys

VT = "\u000b"  # salto de línea dentro de un mismo párrafo
AZUL, TINTA, GRIS, ROJO, VERDE, AMBAR = "#1F3A5F", "#222222", "#7A828C", "#B3261E", "#1E7B45", "#9A6200"
CAB_RESUMEN = ["Revisiones", "Gasto de hoy", "Formularios", "Costo c/u", "Pausas", "Cambios", "Reemplazos"]
CAB_REVISION = ["Revisión", "Gasto", "Form.", "Costo", "Entregando", "Pausas", "Cambios", "Nota"]
CAB_CAMBIOS = ["Hora", "Campaña", "Qué pasó", "Motivo", "Reemplazo"]
SIN_CAMBIOS = ["—", "Ninguna hasta ahora", "—", "—", "—"]
TIPOS = {"PAUSA": ("Pausada", ROJO), "SUBE": ("Sube", VERDE), "BAJA": ("Baja", AMBAR),
         "NO APLICADO": ("No aplicado", ROJO), "ERROR": ("Error", ROJO), "AVISO": ("Aviso", AMBAR)}
CAB_CAMPANAS = ["Campaña", "ID", "Fase", "Gasto", "Form.", "Presup.", "Subió", "Base", "Esc."]
FASES = {"PRUEBA": "Prueba", "PRUEBA-EXTRA": "Prueba extra", "CRECIMIENTO": "Crecimiento"}
# Estado, una campaña por línea:
# id | nombre | fase | subida_hecha | base | escalon | fecha | gasto_hoy | presupuesto | formularios_hoy


def parar(msg):
    sys.exit("ERROR: " + msg)


def abrir(ruta):
    with open(ruta, encoding="utf-8") as f:
        d = json.load(f)
    return d.get("content", d) if isinstance(d, dict) else d


# ---------- leer ----------
def texto(contenido):
    return "".join(x.get("textRun", {}).get("content", "") for e in contenido if "paragraph" in e
                   for x in e["paragraph"]["elements"]).rstrip("\n").replace("\n", VT)


def leer(doc):
    cuerpo = doc["tabs"][0]["documentTab"]["body"] if doc.get("tabs") else doc["body"]
    s = {"documentId": doc.get("documentId"), "revisionId": doc.get("revisionId"),
         "errores": [], "tablas": {}, "parrafos": {}}
    for e in cuerpo["content"]:
        if "table" in e:
            filas = [[{"t": texto(c["content"]), "ini": c["content"][0]["startIndex"],
                       "fin": c["content"][-1]["endIndex"] - 1} for c in f["tableCells"]]
                     for f in e["table"]["tableRows"]]
            nombre = {"Revisiones": "resumen", "Revisión": "revisiones", "Hora": "cambios", "Campaña": "campanas"}.get(filas[0][0]["t"])
            if nombre:
                s["tablas"][nombre] = {"ini": e["startIndex"], "fin_cab": e["table"]["tableRows"][0]["endIndex"],
                                       "filas": filas,
                                       "fin_filas": [f["endIndex"] for f in e["table"]["tableRows"]]}
        elif "paragraph" in e:
            t = texto([e])
            if t.startswith("Revisión TikTok "):
                s["fecha"] = t[-10:]
            for clave, inicio in (("ultima", "Última revisión"), ("aviso", "Cuenta: "), ("ayer", "Ayer ("),
                                  ("estado", "Actualizado ")):
                if t.startswith(inicio):
                    s["parrafos"][clave] = {"ini": e["startIndex"], "fin": e["endIndex"] - 1, "t": t}
    for n in ("resumen", "revisiones", "cambios", "campanas"):
        if n not in s["tablas"]:
            s["errores"].append(f"falta la tabla: {n}")
    for n in ("ultima", "aviso", "ayer", "estado"):
        if n not in s["parrafos"]:
            s["errores"].append(f"falta la línea: {n}")
    s["estado"] = []
    act = re.match(r"Actualizado (\S+ \S+) · (\d+) campaña", s["parrafos"].get("estado", {}).get("t", ""))
    if act:
        s["estado_de"] = act[1]
        s["estado"] = [estado_de_celdas([c["t"] for c in f], act[1][:10])
                       for f in s["tablas"].get("campanas", {"filas": []})["filas"][1:]]
        if int(act[2]) != len(s["estado"]):
            s["errores"].append(f"la tabla de campañas tiene {len(s['estado'])} filas y dice {act[2]}")
    s["errores"] += revisar_estado(s["estado"])
    s["revisiones"] = [[c["t"] for c in f] for f in s["tablas"].get("revisiones", {"filas": []})["filas"][1:]]
    s["cambios"] = [[c["t"] for c in f] for f in s["tablas"].get("cambios", {"filas": []})["filas"][1:]]
    if s["cambios"] == [SIN_CAMBIOS]:
        s["cambios"] = []
    s["pausas"] = sum(f[2].startswith("Pausada") for f in s["cambios"])
    s["cambios_presupuesto"] = sum(f[2].startswith(("Sube", "Baja")) for f in s["cambios"])
    s["reemplazos"] = sum(f[4].startswith("Creada") for f in s["cambios"])
    s["pendientes"] = []
    for i, f in enumerate(s["cambios"]):
        if f[4].startswith(("Pendiente", "Espera pieza")):
            lineas = f[1].split(VT)
            m = re.match(r"(\d+) · (.*?) / (.*)", lineas[1] if len(lineas) > 1 else "")
            s["pendientes"].append({"fila": i + 1, "hora": f[0], "nombre": lineas[0], "id": m and m[1],
                                    "marca": m and m[2], "grupo": m and m[3], "motivo": f[3], "situacion": f[4]})
    return s


def estado_de_celdas(c, fecha):
    fase = {v: k for k, v in FASES.items()}.get(c[2], c[2])
    return " | ".join([c[1], c[0], fase, c[6], c[7], c[8], fecha, c[3], c[5], c[4]])


def celdas_de_estado(linea):
    x = [y.strip() for y in linea.split("|")]
    return [x[1], x[0], FASES[x[2]], f"{float(x[7]):.2f}", x[9], x[8], x[3], x[4], x[5]]


def revisar_estado(filas):
    err, ids = [], [f.split("|")[0].strip() for f in filas]
    if len(ids) != len(set(ids)):
        err.append("hay campañas repetidas en el estado")
    for f in filas:
        x = [y.strip() for y in f.split("|")]
        if len(x) != 10 or not all(x) or not re.fullmatch(r"\d{10,}", x[0]) or x[2] not in FASES \
                or not all(re.fullmatch(r"\d+(\.\d+)?", x[i]) for i in (4, 5, 7, 8, 9)):
            err.append(f"fila del estado mal escrita: {f}")
    return err


# ---------- textos ----------
def soles(x):
    return "—" if x is None else f"S/{float(x):,.2f}"


def costo(g, n):
    return soles(float(g) / n) if g is not None and n else "—"


def plural(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def preparar(d, previas):
    """Textos de la revisión. `previas`: filas de la tabla Revisiones, la más reciente primero."""
    ev = d.get("eventos", [])
    for e in ev:
        if e.get("tipo") not in TIPOS:
            parar(f"tipo de evento desconocido: {e.get('tipo')}")
        if e["tipo"] == "PAUSA" and not all(e.get(k) for k in ("id", "nombre", "marca", "grupo")):
            parar("una PAUSA necesita id, nombre, marca y grupo")
    rec, sin = d.get("reconectar"), d.get("sin_entrega")
    if rec is None:
        for k in ("gasto", "formularios", "encendidas", "entregando"):
            if d.get(k) is None:
                parar(f"falta el dato: {k}")
        if len(d.get("estado", [])) != d["encendidas"]:
            parar(f"el estado tiene {len(d.get('estado', []))} filas y hay {d['encendidas']} campañas encendidas")
    err = revisar_estado(d.get("estado", []))
    if err:
        parar("; ".join(err))
    p = sum(e["tipo"] == "PAUSA" for e in ev)
    c = sum(e["tipo"] in ("SUBE", "BAJA") for e in ev)
    otros = sum(e["tipo"] in ("NO APLICADO", "ERROR") for e in ev)
    if rec is not None:
        nota, color = "RECONECTAR TIKTOK", ROJO
        aviso = "Cuenta: RECONECTAR TIKTOK. En Claude: Conectores → TikTok for Business → Conectar."
    elif sin:
        desde = d["hora"]
        for f in previas:
            if "sin entrega" not in f[7].lower():
                break
            desde = f[0].replace("Revisión ", "")
        nota, color = "Cuenta sin entrega", ROJO
        aviso = f"Cuenta: SIN ENTREGA desde las {desde}. Revisar pago, saldo y avisos en TikTok Ads Manager."
    else:
        nota, color = ("Con cambios", TINTA) if p or c else ("Sin cambios", GRIS)
        aviso = "Cuenta: entregando con normalidad."
    if otros:
        nota, color = nota + " · " + plural(otros, "error", "errores"), ROJO
    g, n = d.get("gasto"), d.get("formularios")
    fila = [f"Revisión {d['hora']}", soles(g), "—" if n is None else str(n), costo(g, n),
            "—" if rec is not None else f"{d['entregando']} de {d['encendidas']}", str(p), str(c), nota]
    eventos = []
    for e in ev:
        camp = e.get("nombre") or "—"
        if e.get("id"):
            camp += f"{VT}{e['id']} · {e.get('marca') or '?'} / {e.get('grupo') or '?'}"
        que, col = TIPOS[e["tipo"]]
        if e.get("detalle"):
            que += VT + e["detalle"]
        eventos.append(([d["hora"], camp, que, e.get("motivo") or "—",
                         "Pendiente" if e["tipo"] == "PAUSA" else "—"], col))
    ayer = d.get("ayer")
    if ayer:
        ayer = (f"Ayer ({ayer['fecha']}): {soles(ayer['gasto'])} · {plural(ayer['formularios'], 'formulario', 'formularios')}"
                f" · {costo(ayer['gasto'], ayer['formularios'])} cada uno")
    est = d.get("estado", [])
    act = (f"Actualizado {d.get('estado_de') or d['fecha'] + ' ' + d['hora']} · "
           + plural(len(est), "campaña encendida", "campañas encendidas"))
    return {"fila": fila, "color": color, "aviso": aviso, "aviso_color": VERDE if rec is None and not sin else ROJO,
            "eventos": eventos, "ayer": ayer, "actualizado": act,
            "campanas": sorted((celdas_de_estado(x) for x in est), key=lambda c: c[0]), "p": p, "c": c,
            "ultima": f"Última revisión {d['hora']} · hora de Lima"}


# ---------- crear ----------
def crear(d, salida):
    t = preparar(d, [])
    if not t["campanas"]:
        parar("para crear el documento hace falta el estado (el del último documento, con estado_de)")
    esc = lambda x: html.escape(x).replace(VT, "<br>")

    def tabla(cab, filas, anchos, clase=""):
        s = f'<table class="{clase}"><tr>' + "".join(
            f'<td class="h" style="width:{a}pt"><p>{esc(x)}</p></td>' for x, a in zip(cab, anchos)) + "</tr>"
        for celdas, col in filas:
            s += "<tr>" + "".join(
                f"<td><p>{esc(x)}</p></td>" if i not in col else
                f'<td><p><span style="color:{col[i]}">{esc(x)}</span></p></td>'
                for i, x in enumerate(celdas)) + "</tr>"
        return s + "</table>"

    f = t["fila"]
    resumen = ["1", f[1], f[2], f[3], str(t["p"]), str(t["c"]), "0"]
    css = ("body,p,td,span{font-family:Arial}p{margin:0;font-size:9pt;line-height:1.15}"
           f"h1{{font-size:14pt;color:{AZUL};margin:0 0 2pt 0}}h2{{font-size:10.5pt;color:{AZUL};margin:12pt 0 4pt 0}}"
           f"table{{border-collapse:collapse}}td{{border:0.75pt solid #D5DBE3;padding:3pt 5pt;vertical-align:middle}}"
           f"td p{{font-size:8.5pt;color:{TINTA}}}td.h{{background-color:{AZUL}}}td.h p{{color:#FFFFFF;font-weight:bold;font-size:8pt}}"
           "table.r td p{font-size:10pt;font-weight:bold;text-align:center}table.r td.h p{font-size:8pt}"
           "table.c td{padding:1.5pt 3pt}table.c td p,table.c td.h p{font-size:7pt}"
           f"p.g{{color:{GRIS};font-size:8pt}}")
    cuerpo = (f"<h1>Revisión TikTok {esc(d['fecha'])}</h1><p class=\"g\">{esc(t['ultima'])}</p><p>&nbsp;</p>"
              + tabla(CAB_RESUMEN, [(resumen, {})], [66] * 7, "r")
              + f'<p>&nbsp;</p><p style="color:{t["aviso_color"]};font-weight:bold">{esc(t["aviso"])}</p>'
              + f'<p class="g">{esc(t["ayer"] or "Ayer (" + "sin registrar): pendiente")}</p>'
              + "<h2>Revisiones de hoy</h2>"
              + tabla(CAB_REVISION, [(f, {7: t["color"]})], [72, 56, 38, 48, 62, 42, 48, 98])
              + "<h2>Pausas, presupuestos y reemplazos</h2>"
              + tabla(CAB_CAMBIOS, [(x, {2: c}) for x, c in t["eventos"]] or [(SIN_CAMBIOS, {})], [30, 156, 56, 70, 156], "c")
              + '<p class="g">Solo aparece lo que cambió. Lo más reciente va arriba.</p>'
              + '<h2 style="page-break-before:always">Campañas encendidas</h2>'
              + f'<p class="g">{esc(t["actualizado"])}</p>'
              + tabla(CAB_CAMPANAS, [(x, {}) for x in t["campanas"]], [152, 72, 52, 36, 28, 36, 40, 28, 24], "c")
              + '<p class="g">Las tareas leen esta tabla: no editarla. <b>Fase:</b> Prueba empieza en S/20; Crecimiento ya '
                'subió a S/45. <b>Subió:</b> si ya tuvo esa subida. <b>Base</b> y <b>Esc.</b>: con qué monto y en qué '
                'paso se calcula una bajada.</p>')
    with open(salida, "w", encoding="utf-8") as arch:
        arch.write(f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{cuerpo}</body></html>')
    print(json.dumps({"title": f"Revisión TikTok {d['fecha']}", "contentMimeType": "text/html",
                      "archivo": salida}, ensure_ascii=False))


# ---------- editar ----------
def largo(t):
    return len(t.encode("utf-16-le")) // 2


def rgb(h):
    return {"color": {"rgbColor": {k: round(int(h[i:i + 2], 16) / 255, 2)
                                   for k, i in (("red", 1), ("green", 3), ("blue", 5))}}}


def pintar(a, b, color):
    return {"updateTextStyle": {"range": {"startIndex": a, "endIndex": b},
                                "textStyle": {"foregroundColor": rgb(color)}, "fields": "foregroundColor"}}


def cambiar(ini, fin, nuevo, color=None):
    """Cambia un texto; conserva la letra que ya tenía ese lugar."""
    r = [{"deleteContentRange": {"range": {"startIndex": ini, "endIndex": fin}}}] if fin > ini else []
    r.append({"insertText": {"location": {"index": ini}, "text": nuevo}})
    return r + ([pintar(ini, ini + largo(nuevo), color)] if color else [])


def fila_nueva(tab, celdas, colores):
    """Fila arriba de la primera (copia su formato); `colores`: {columna: color}."""
    loc = {"tableStartLocation": {"index": tab["ini"]}, "rowIndex": 1, "columnIndex": 0}
    r = [{"insertTableRow": {"tableCellLocation": loc, "insertBelow": False}}]
    base = tab["fin_cab"] + 2
    for i in range(len(celdas) - 1, -1, -1):
        r.append({"insertText": {"location": {"index": base + 2 * i}, "text": celdas[i]}})
    for col, color in colores.items():
        ini = base + 2 * col + sum(largo(x) for x in celdas[:col])
        r.append(pintar(ini, ini + largo(celdas[col]), color))
    return r


def resumen_nuevo(s, valores):
    """`valores`: {columna: texto}; solo cambia las celdas que son distintas."""
    r = []
    for i in sorted(valores, reverse=True):
        c = s["tablas"]["resumen"]["filas"][1][i]
        if c["t"] != valores[i]:
            r += cambiar(c["ini"], c["fin"], valores[i])
    return r


def campanas_nuevas(tab, nuevas):
    """Deja la tabla de campañas igual a `nuevas`: solo cambia celdas distintas, quita y agrega filas."""
    r, por_id, viejas = [], {c[1]: c for c in nuevas}, tab["filas"]
    hay = {f[1]["t"] for f in viejas[1:]}
    agregar = [c for c in nuevas if c[1] not in hay]
    for k in range(len(viejas) - 1, 0, -1):
        fila = viejas[k]
        loc = {"tableStartLocation": {"index": tab["ini"]}, "rowIndex": k, "columnIndex": 0}
        while agregar and (k == 1 or agregar[-1][0] > fila[0]["t"]):
            c = agregar.pop()
            r.append({"insertTableRow": {"tableCellLocation": loc, "insertBelow": True}})
            r += [{"insertText": {"location": {"index": tab["fin_filas"][k] + 2 + 2 * i}, "text": c[i]}}
                  for i in range(len(c) - 1, -1, -1)]
        c = por_id.get(fila[1]["t"])
        if c is None:
            r.append({"deleteTableRow": {"tableCellLocation": loc}})
            continue
        for i in range(len(c) - 1, -1, -1):
            if c[i] != fila[i]["t"]:
                r += cambiar(fila[i]["ini"], fila[i]["fin"], c[i])
    return r


def salida(s, r):
    print(json.dumps({"documentId": s["documentId"], "writeControl": {"requiredRevisionId": s["revisionId"]},
                      "requests": r}, ensure_ascii=False, separators=(",", ":")))


def revision(s, d):
    if s["errores"]:
        parar("documento con errores: " + "; ".join(s["errores"]))
    if s.get("fecha") != d["fecha"]:
        parar(f"el documento es del {s.get('fecha')} y la revisión es del {d['fecha']}")
    if any(f[0] == f"Revisión {d['hora']}" for f in s["revisiones"]):
        parar(f"la revisión de las {d['hora']} ya está escrita")
    t, p, r = preparar(d, s["revisiones"]), s["parrafos"], []
    if d.get("reconectar") is None:
        r += campanas_nuevas(s["tablas"]["campanas"], t["campanas"])
        r += cambiar(p["estado"]["ini"], p["estado"]["fin"], t["actualizado"])
    tab = s["tablas"]["cambios"]
    if t["eventos"] and not s["cambios"]:  # quitar "Ninguna hasta ahora" después de agregar
        quitar = {"tableStartLocation": {"index": tab["ini"]}, "rowIndex": len(t["eventos"]) + 1, "columnIndex": 0}
    else:
        quitar = None
    for celdas, color in reversed(t["eventos"]):
        r += fila_nueva(s["tablas"]["cambios"], celdas, {2: color, 4: TINTA})
    if quitar:
        r.append({"deleteTableRow": {"tableCellLocation": quitar}})
    r += fila_nueva(s["tablas"]["revisiones"], t["fila"], {7: t["color"]})
    if t["ayer"] and p["ayer"]["t"].endswith("pendiente"):
        r += cambiar(p["ayer"]["ini"], p["ayer"]["fin"], t["ayer"])
    if t["aviso"] != p["aviso"]["t"]:
        r += cambiar(p["aviso"]["ini"], p["aviso"]["fin"], t["aviso"], t["aviso_color"])
    v = {0: str(len(s["revisiones"]) + 1), 4: str(s["pausas"] + t["p"]),
         5: str(s["cambios_presupuesto"] + t["c"]), 6: str(s["reemplazos"])}
    if d.get("reconectar") is None:
        v.update({1: t["fila"][1], 2: t["fila"][2], 3: t["fila"][3]})
    r += resumen_nuevo(s, v)
    r += cambiar(p["ultima"]["ini"], p["ultima"]["fin"], t["ultima"])
    salida(s, r)


def comprobar(s, d):
    t, mal = preparar(d, s["revisiones"][1:]), list(s["errores"])
    if not s["revisiones"] or s["revisiones"][0] != t["fila"]:
        mal.append("la primera fila de Revisiones no es la de esta revisión")
    if s["cambios"][:len(t["eventos"])] != [e[0] for e in t["eventos"]]:
        mal.append("las filas de pausas y cambios no son las de esta revisión")
    hay = {f.split(" | ")[0]: f for f in s["estado"]}
    if d.get("reconectar") is None and [celdas_de_estado(x) for x in sorted(hay.values())] != sorted(
            t["campanas"], key=lambda c: c[1]):
        mal.append("la tabla de campañas no es la de esta revisión")
    res = [c["t"] for c in s["tablas"]["resumen"]["filas"][1]] if "resumen" in s["tablas"] else []
    if res and [res[0], res[4], res[5]] != [str(len(s["revisiones"])), str(s["pausas"]), str(s["cambios_presupuesto"])]:
        mal.append("el resumen no coincide con las tablas")
    print(json.dumps({"bien": not mal, "errores": mal}, ensure_ascii=False))


def reemplazo(s, d):
    pend = [x for x in s["pendientes"] if x["id"] == str(d["id"])]
    if len(pend) != 1:
        parar(f"hay {len(pend)} reemplazos abiertos con el id {d['id']}")
    h, res = d["hora"], d["resultado"]
    cab = {"CREADO": f"Creada {h}", "CREADO FLAYER REPETIDO": f"Creada {h} (flyer repetido)",
           "NO CREADO - ESPERA PIEZA": f"Espera pieza {h}", "NO CREADO - GRUPO COMPLETO": f"No creada {h}: grupo completo",
           "NO CREADO": f"No creada {h}"}.get(res) or parar(f"resultado desconocido: {res}")
    if res.startswith("CREADO") and not (d.get("nombre") and d.get("id_nuevo")):
        parar("un reemplazo creado necesita nombre e id_nuevo")
    t = VT.join([cab] + [str(d[k]) for k in ("nombre", "id_nuevo", "detalle") if d.get(k)])
    c = s["tablas"]["cambios"]["filas"][pend[0]["fila"]][4]
    color = VERDE if res.startswith("CREADO") else AMBAR
    r = cambiar(c["ini"], c["fin"], t, color)
    salida(s, r)


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "leer":
        s = leer(abrir(a[1]))
        s.pop("tablas"), s.pop("parrafos")
        s["num_revisiones"], s["num_estado"] = len(s["revisiones"]), len(s["estado"])
        print(json.dumps(s, ensure_ascii=False, indent=1))
    elif len(a) == 3 and a[0] == "comprobar":
        comprobar(leer(abrir(a[1])), abrir(a[2]))
    elif len(a) == 3 and a[0] == "crear":
        crear(abrir(a[1]), a[2])
    elif len(a) == 3 and a[0] in ("revision", "reemplazo"):
        (revision if a[0] == "revision" else reemplazo)(leer(abrir(a[1])), abrir(a[2]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
