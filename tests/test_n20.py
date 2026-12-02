"""Pruebas de N20: contraste, criterio de corte (reglas y JS = Python con node), página sin precios (salvo las cifras de
mercado citadas del encargo), palabras prohibidas y correos privados."""
import json
import random
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from validacion.criterio import PRESUPUESTO, PROCESOS, SEGMENTOS, evaluar, umbrales

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {}
for c in ("#1b1a17", "#4f4a40", "#8a3b12"):
    for f in ("#f7f3ea", "#fffdf8", "#ece6d8"):
        PARES[f"claro {c} sobre {f}"] = (c, f)
for c in ("#1f6b3a", "#8a4b00", "#a61b1b"):
    PARES[f"decisión {c}"] = (c, "#fffdf8")
for c in ("#f3efe4", "#cdc6b3", "#e9b949"):
    for f in ("#1d2a24", "#26372f", "#34493e", "#141d19"):
        PARES[f"cabecera {c} sobre {f}"] = (c, f)
for c in ("#ecebe4", "#c2bfb3", "#f0a878", "#7fd99a", "#ffc46b", "#ff9d9d"):
    for f in ("#121412", "#1b1e1b", "#242823"):
        PARES[f"oscuro {c} sobre {f}"] = (c, f)
PARES.update({"botón": ("#f3efe4", "#1d2a24"), "botón caliente": ("#1d2a24", "#e9b949"), "oscuro botón": ("#121412", "#e9b949")})
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")
MERCADO = ("CREWS", "GCF", "CDB", "DOMCREP")


def e(dolor=0, piloto=False, presupuesto="no", segmento="resort", hecha=True, **k):
    return {"hecha": hecha, "dolor": dolor, "piloto": piloto, "presupuesto": presupuesto, "segmento": segmento, **k}


class Contraste(unittest.TestCase):
    def test_pares(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Criterio(unittest.TestCase):
    def test_reglas(self):
        self.assertEqual(evaluar([])["decision"], "faltan")
        self.assertEqual(evaluar([e(3)] * 4)["decision"], "faltan")
        seguir = [e(3, True, "si"), e(2, True), e(2), e(0), e(1)]
        self.assertEqual(evaluar(seguir)["decision"], "seguir")
        sin_presupuesto = [e(3, True), e(2, True), e(2), e(0), e(1)]
        self.assertEqual(evaluar(sin_presupuesto)["decision"], "ajustar")
        piloto_sin_dolor = [e(3, True, "si"), e(1, True), e(2), e(2), e(0)]
        self.assertEqual(evaluar(piloto_sin_dolor)["decision"], "ajustar")        # el piloto solo cuenta si hay dolor
        self.assertEqual(evaluar([e(2), e(1), e(0), e(0), e(1, True, "si")])["decision"], "cortar")
        self.assertEqual(evaluar([e(2), e(2)] + [e(0)] * 3)["decision"], "ajustar")
        self.assertEqual(evaluar([e(3, hecha=False)] * 5)["hechas"], 0)

    def test_segmento(self):
        r = evaluar([e(3, segmento="zona_franca"), e(2, segmento="zona_franca"), e(3, segmento="resort"), e(0), e(0)])
        self.assertEqual(r["segmento_con_mas_dolor"], "zona_franca")
        self.assertIsNone(evaluar([e(0)] * 5)["segmento_con_mas_dolor"])

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        rnd = random.Random(20)
        casos = [[], [e(3, True, "si")] * 6, [{"hecha": True, "dolor": "3"}], [{"hecha": True, "dolor": True, "segmento": "x", "presupuesto": "?"}]]
        for _ in range(200):
            casos.append([{"hecha": rnd.random() < .85, "segmento": rnd.choice(SEGMENTOS), "dolor": rnd.randint(0, 3), "proceso": rnd.choice(PROCESOS),
                           "decide": rnd.random() < .5, "presupuesto": rnd.choice(PRESUPUESTO), "piloto": rnd.random() < .4} for _ in range(rnd.randint(0, 6))])
        js = (f"const N=require({json.dumps(str(ROOT / 'web' / 'validacion.js'))});const U={json.dumps(umbrales())};const C={json.dumps(casos)};"
              "console.log(JSON.stringify(C.map(c=>N.evaluar(U,c))))")
        out = json.loads(subprocess.run([node], input=js, capture_output=True, text=True, check=True, encoding="utf-8").stdout)
        self.assertEqual(out, [evaluar(c) for c in casos])
        self.assertGreater(len({x["decision"] for x in out}), 3)


class SinPrecios(unittest.TestCase):
    def test_pagina_y_oferta(self):
        textos = [p.read_text(encoding="utf-8") for p in (ROOT / "site").rglob("index.html")] if (ROOT / "site").exists() else []
        textos += [(ROOT / "negocio" / f).read_text(encoding="utf-8") for f in ("OFERTA-CONCEPTO.md", "GUION-ENTREVISTAS.md", "MENSAJES-BORRADOR.md", "CRITERIO-CORTE.md")]
        for t in textos:
            for m in re.finditer(r"(US\$|\$|USD|RD\$|€)\s?\d", t):
                contexto = t[max(0, m.start() - 160):m.end() + 40]
                self.assertTrue(any(x in contexto for x in MERCADO), contexto)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "validacion"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
