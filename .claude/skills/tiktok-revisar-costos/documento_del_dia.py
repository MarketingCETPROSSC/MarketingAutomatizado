#!/usr/bin/env python3
"""Prepara la edición del documento del día de TikTok (reglas/documento-del-dia-tiktok.md).

No se conecta a nada: solo imprime lo que hay que pasar a los conectores.
  documento_del_dia.py nuevo AAAA-MM-DD      -> HTML para create_file
  documento_del_dia.py revision datos.json   -> lista `requests` para update_doc
  documento_del_dia.py reemplazo datos.json  -> lista `requests` para update_doc
"""
import json
import re
import sys

RESUMEN = "Revisiones 00 · Pausadas 000 · Cambios de presupuesto 000 · Reemplazos 000"
TITULO = "TikTok 0000-00-00"
# Los dos primeros párrafos miden siempre lo mismo: lo nuevo entra justo debajo.
INICIO = 1 + len(TITULO) + 1 + len(RESUMEN) + 1
MARCAS = ("FILA |", "FIN ESTADO", "FIN PENDIENTES", "ESTADO FORMULARIOS",
          "REEMPLAZO PENDIENTE", "REEMPLAZO HECHO", "CIERRE DEL DÍA ANTERIOR")
COLOR = {"rojo": (0.70, 0.15, 0.12), "azul": (0.10, 0.33, 0.62),
         "verde": (0.10, 0.45, 0.25), "gris": (0.40, 0.44, 0.52)}
COLUMNAS = ("id", "nombre", "fase", "subida_hecha", "base", "escalon",
            "fecha", "gasto_hoy", "presupuesto")
RESULTADOS = ("CREADO", "FLAYER REPETIDO", "NO CREADO - ESPERA PIEZA",
              "NO CREADO - GRUPO COMPLETO", "NO CREADO")


def u16(t):
    return len(t.encode("utf-16-le")) // 2


def linea(t):
    t = str(t)
    if "\n" in t or "\\" in t or "$" in t:
        raise SystemExit(f"Texto no permitido (salto de línea, \\ o $): {t!r}")
    return t.strip()


def campo(t):
    return linea(t).replace("|", "/")


def ident(t):
    if not re.fullmatch(r"\d+", str(t)):
        raise SystemExit(f"El id debe ser texto con solo números: {t!r}")
    return str(t)


def hora(t):
    if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", t):
        raise SystemExit(f"Hora no válida: {t!r}")
    return t


def reemplazar(busca, pone, regex=False):
    c = {"text": busca, "matchCase": True}
    if regex:
        c["searchByRegex"] = True
    return {"replaceAllText": {"containsText": c, "replaceText": pone}}


def contador(nombre, valor, cifras):
    valor = int(valor)
    if not 0 <= valor < 10 ** cifras:
        raise SystemExit(f"{nombre}: {valor} no cabe en {cifras} cifras")
    return reemplazar(rf"{nombre} \d{{{cifras}}}", f"{nombre} {valor:0{cifras}d}", True)


def seccion(titulo, detalle, color):
    titulo, detalle = linea(titulo), [linea(d) for d in detalle]
    for t in [titulo, *detalle]:
        if any(m in t for m in MARCAS):
            raise SystemExit(f"El texto visible no puede llevar marcas de datos: {t!r}")
    cuerpo = "".join(d + "\n" for d in detalle)
    fin_t = INICIO + u16(titulo) + 1
    fin = fin_t + u16(cuerpo)

    def estilo(a, b, nombre, pt, rgb, negrita, arriba):
        r = {"startIndex": a, "endIndex": b}
        return [
            {"updateParagraphStyle": {"range": r, "paragraphStyle": {
                "namedStyleType": nombre,
                "spaceAbove": {"magnitude": arriba, "unit": "PT"},
                "spaceBelow": {"magnitude": 1, "unit": "PT"}},
                "fields": "namedStyleType,spaceAbove,spaceBelow"}},
            {"updateTextStyle": {"range": r, "textStyle": {
                "bold": negrita, "fontSize": {"magnitude": pt, "unit": "PT"},
                "weightedFontFamily": {"fontFamily": "Arial"},
                "foregroundColor": {"color": {"rgbColor": dict(zip(("red", "green", "blue"), rgb))}}},
                "fields": "bold,fontSize,weightedFontFamily,foregroundColor"}}]

    pedidos = [{"insertText": {"location": {"index": INICIO}, "text": titulo + "\n" + cuerpo}}]
    pedidos += estilo(INICIO, fin_t, "HEADING_2", 9, COLOR[color], True, 7)
    if cuerpo:
        pedidos += estilo(fin_t, fin, "NORMAL_TEXT", 8, (0.13, 0.13, 0.13), False, 0)
    return pedidos


def antes_de(marca, lineas):
    return [reemplazar(marca, "\n".join([*lineas, marca]))] if lineas else []


def revision(d):
    h = hora(d["hora"])
    n_p, n_c = len(d["pausadas"]), len(d["cambios"])
    aviso = d.get("aviso", "")
    titulo = f"Revisión TikTok {h} · {n_p} pausadas · {n_c} cambios" + (f" · {aviso}" if aviso else "")
    detalle = ["Pausada: " + p for p in d["pausadas"]] + ["Cambio: " + c for c in d["cambios"]]
    detalle += d.get("notas", [])
    color = "rojo" if n_p or aviso else "azul" if n_c else "gris"
    pedidos = seccion(titulo, detalle or ["Sin cambios."], color)

    en_doc = {ident(i) for i in d["ids_en_documento"]}
    filas = {}
    for f in d["filas"]:
        if ident(f["id"]) in filas:
            raise SystemExit(f"Fila repetida: {f['id']}")
        filas[f["id"]] = "FILA | " + " | ".join(campo(f[c]) for c in COLUMNAS)
    cerradas = {ident(i) for i in d.get("ids_cerradas", [])}
    if cerradas & set(filas):
        raise SystemExit("Una campaña no puede estar activa y cerrada a la vez")
    faltan = en_doc - set(filas) - cerradas
    if faltan:
        raise SystemExit(f"Faltan filas de campañas que están en el documento: {sorted(faltan)}")
    for i, fila in filas.items():
        if i in en_doc:
            pedidos.append(reemplazar(rf"FILA \| {i} \| .*", fila, True))
    for i in sorted(cerradas & en_doc):
        pedidos.append(reemplazar(rf"FILA \| {i} \| .*", f"CERRADA | {i}", True))
    pedidos += antes_de("FIN ESTADO", [v for i, v in filas.items() if i not in en_doc])
    pedidos.append(reemplazar(r"ESTADO FORMULARIOS \| .*", f"ESTADO FORMULARIOS | {h}", True))
    if d.get("cierre_de"):
        pedidos.append(reemplazar(r"CIERRE DEL DÍA ANTERIOR: .*",
                                  "CIERRE DEL DÍA ANTERIOR: " + linea(d["cierre_de"]), True))
    pedidos += antes_de("FIN PENDIENTES", [
        "REEMPLAZO PENDIENTE | " + " | ".join(
            [ident(p["id"]), campo(p["nombre"]), campo(p["marca"]), campo(p["grupo"]), h])
        for p in d.get("pendientes", [])])
    a = d["contadores"]
    return pedidos + [contador("Revisiones", a["revisiones"] + 1, 2),
                      contador("Pausadas", a["pausadas"] + n_p, 3),
                      contador("Cambios de presupuesto", a["cambios"] + n_c, 3)]


def reemplazo(d):
    h, items = hora(d["hora"]), d["reemplazos"]
    if not items:
        raise SystemExit("Sin reemplazos no se edita el documento")
    for r in items:
        if r["resultado"] not in RESULTADOS:
            raise SystemExit(f"Resultado no válido: {r['resultado']!r}")
    creados = sum(not r["resultado"].startswith("NO CREADO") for r in items)
    detalle = []
    for r in items:
        detalle.append(f"{r['nombre_pausada']} → {r.get('nombre_nuevo') or r['resultado']}"
                       + (" · FLAYER REPETIDO" if r["resultado"] == "FLAYER REPETIDO" else ""))
        detalle += r.get("notas", [])
    pedidos = seccion(f"Reemplazo TikTok {h} · {creados} creados · {len(items) - creados} no creados",
                      detalle, "verde" if creados == len(items) else "rojo")
    pedidos += antes_de("FIN PENDIENTES", [
        "REEMPLAZO HECHO | " + " | ".join(
            [ident(r["id_pausada"]), r["resultado"], campo(r.get("nombre_nuevo") or "-"), h])
        for r in items])
    return pedidos + [contador("Reemplazos", d["contadores"]["reemplazos"] + creados, 3)]


def nuevo(fecha):
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", fecha):
        raise SystemExit("Fecha: AAAA-MM-DD")
    p = lambda t, pt, c: f'<p style="font-family:Arial;font-size:{pt}pt;color:{c};margin:0">{t}</p>'
    return ("<html><body>"
            f'<h1 style="font-family:Arial;font-size:14pt;color:#1f3a5f;margin:0">TikTok {fecha}</h1>'
            + p(RESUMEN, 9, "#222222")
            + "".join(p(t, 6, "#98a2b3") for t in (
                "DATOS PARA LAS TAREAS (no editar)", "CIERRE DEL DÍA ANTERIOR: sin hacer",
                "ESTADO FORMULARIOS | sin revisión", " | ".join(COLUMNAS), "FIN ESTADO",
                "PENDIENTES", "FIN PENDIENTES"))
            + "</body></html>")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("nuevo", "revision", "reemplazo"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "nuevo":
        print(nuevo(sys.argv[2]))
    else:
        with open(sys.argv[2], encoding="utf-8") as f:
            datos = json.load(f)
        print(json.dumps({"revision": revision, "reemplazo": reemplazo}[sys.argv[1]](datos),
                         ensure_ascii=False))
