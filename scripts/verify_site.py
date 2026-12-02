"""Verificación de N20 (Playwright + axe): axe WCAG 2.2 AA + buenas prácticas en EN y ES, claro y oscuro (con el tablero
lleno); el tablero de entrevistas usado de verdad con tres escenarios ficticios (seguir, ajustar, vaciar) comparados con
Python; cabecera con 5 casillas y 0 entrevistas; documentos servidos; móvil 390 px. Puerto 4651.
Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts.build_site import DOCS, T  # noqa: E402
from validacion.criterio import evaluar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/hurricane-continuity/", "/es/continuidad-huracanes/")
PUERTO = 4651
# Escenarios FICTICIOS para probar el tablero (no son entrevistas reales)
SEGUIR = [dict(hecha=True, segmento="resort", dolor=3, proceso="whatsapp", decide=True, presupuesto="si", piloto=True),
          dict(hecha=True, segmento="zona_franca", dolor=2, proceso="papel", decide=True, presupuesto="no_sabe", piloto=True),
          dict(hecha=True, segmento="zona_franca", dolor=2, proceso="papel", decide=False, presupuesto="no", piloto=False),
          dict(hecha=True, segmento="logistica", dolor=1, proceso="sistema", decide=False, presupuesto="no", piloto=False),
          dict(hecha=True, segmento="resort", dolor=0, proceso="sistema", decide=True, presupuesto="no", piloto=False)]
AJUSTAR = [dict(d, piloto=False) for d in SEGUIR]


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def llenar(pg, filas):
    for n, f in enumerate(filas, 1):
        for k in ("hecha", "decide", "piloto"):
            pg.set_checked(f"#{k}-{n}", f[k])
        for k in ("segmento", "proceso", "presupuesto"):
            pg.select_option(f"#{k}-{n}", f[k])
        pg.select_option(f"#dolor-{n}", str(f["dolor"]))


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                llenar(pg, SEGUIR)
                v += axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "dark":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 1000})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        lee = lambda: {k: pg.inner_text(f"#v-{k}") for k in ("hechas", "dolor", "pilotos", "presupuesto", "segmento", "decision")}
        cabecera = {"slots": pg.locator(".slot").count(), "slots_hechos": pg.locator(".slot.hecha").count(), "texto": pg.inner_text(".cuaderno")}
        inicial = lee()
        llenar(pg, SEGUIR)
        seguir = lee()
        pg.locator("#tablero").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "tablero.png"))
        llenar(pg, AJUSTAR)
        ajustar = lee()
        pg.click("#limpiar")
        vacio = lee()
        archivos = {f: (lambda r: r.status == 200 and len(r.body()) > 80)(pg.request.get(f"{base}/docs/{f}")) for f, *_ in DOCS}
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    py = {"seguir": evaluar(SEGUIR), "ajustar": evaluar(AJUSTAR), "vacio": evaluar([])}
    dec = T["es"]["dec"]
    out.update({"cabecera": cabecera, "tablero": {"inicial": inicial, "seguir": seguir, "ajustar": ajustar, "vacio": vacio, "python": py}, "archivos": archivos, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    igual = lambda pag, r: pag["decision"] == dec[r["decision"]] and pag["dolor"] == str(r["con_dolor"]) and pag["pilotos"] == str(r["pilotos"]) and pag["presupuesto"] == str(r["presupuesto"])
    res = {"fecha": "2026-12-02", "estado_real": {"entrevistas_hechas": 0, "hipotesis_probadas": 0, "precio": "sin validar"},
           "tablero_escenarios_ficticios": {"seguir": seguir, "ajustar": ajustar, "vacio": vacio, "python": py}, "cabecera": cabecera,
           "documentos": archivos, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "tablero_empieza_en_faltan": inicial["decision"] == dec["faltan"] and inicial["hechas"] == "0 / 5",
        "tablero_seguir_igual_que_python": igual(seguir, py["seguir"]) and py["seguir"]["decision"] == "seguir",
        "tablero_ajustar_igual_que_python": igual(ajustar, py["ajustar"]) and py["ajustar"]["decision"] == "ajustar",
        "vaciar_vuelve_a_faltan": vacio["decision"] == dec["faltan"],
        "cabecera_5_casillas_0_hechas": cabecera["slots"] == 5 and cabecera["slots_hechos"] == 0,
        "sin_precios_publicados": res["pruebas"]["ok"],
        "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["criterios"], ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))
    print(json.dumps({"seguir": seguir, "ajustar": ajustar}, ensure_ascii=False))


if __name__ == "__main__":
    main()
