"""Genera site/: EN en / y /hurricane-continuity/, ES en /es/ y /es/continuidad-huracanes/. Página de VALIDACIÓN (no de venta):
cabecera con el estado real del experimento (0 de 5 entrevistas, días hasta la temporada 2027), hipótesis, guion, tablero de
entrevistas con el criterio de corte, sin precios, y la vía de licitaciones para después. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from validacion.criterio import META, PRESUPUESTO, PROCESOS, SEGMENTOS, umbrales  # noqa: E402

SITE = ROOT / "site"
URL = "https://n20-continuidad-huracanes.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n20-continuidad-huracanes"
PP15 = "https://pp15-alertas-huracan.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
HOY = date(2026, 12, 2)
TEMPORADA = date(2027, 6, 1)
DECIDIR = date(2027, 3, 31)
ENTREVISTAS_HECHAS = 0          # dato real a 2026-12-02; se actualiza a mano con REGISTRO-ENTREVISTAS.csv
RUTAS = {"en": ("", "hurricane-continuity"), "es": ("es", "es/continuidad-huracanes")}
DOCS = [("HIPOTESIS.md", "Hypotheses (ES)", "Hipótesis"), ("GUION-ENTREVISTAS.md", "Interview script (ES)", "Guion de entrevistas"),
        ("INTERVIEW-SCRIPT.md", "Interview script (EN)", "Guion de entrevistas (EN)"), ("CRITERIO-CORTE.md", "Cut criterion (ES)", "Criterio de corte"),
        ("OFERTA-CONCEPTO.md", "Private-version concept, no price (ES)", "Concepto de la versión privada, sin precio"),
        ("ACTORES-RD.md", "Who to ask for interviews (ES, not contacted)", "A quién pedir entrevistas (sin contactar)"),
        ("MENSAJES-BORRADOR.md", "Outreach drafts (ES/EN, not sent)", "Mensajes borrador (ES/EN, sin enviar)"),
        ("LICITACIONES-DESPUES.md", "Tenders, later (ES)", "Licitaciones, después"), ("REGISTRO-ENTREVISTAS.csv", "Interview log template (CSV)", "Plantilla de registro de entrevistas (CSV)")]

T = {
    "en": {
        "title": "Hurricane continuity for resorts and free-trade zones · validation experiment",
        "desc": "A validation page, not a sales page: five interviews with resorts, free-trade-zone companies and a logistics operator in the Dominican Republic decide whether a staff-alert and facility-status service is worth building. No prices yet.",
        "skip": "Skip to content", "tag": "N20 · experiment, wave 3 · not for sale yet", "ol": "Español",
        "h1": "Does warning staff before a hurricane cost a resort real money? I'm asking before I build.",
        "hero": "Idea: internal alerts that the crisis manager approves, a shutdown checklist and a day-after facility status board for resorts, free-trade zones and logistics operators in the Dominican Republic. Before writing a line of the private version, five interviews must show that the problem is real, that someone owns a budget and that two companies will put a pilot date in the calendar.",
        "cta": "See the interview scorecard", "cta2": "Talk for 25 minutes",
        "board_h": "Experiment status (real)", "hechas": "Interviews done", "hip": "Hypotheses tested", "dias": "Days until the 2027 season (June 1)",
        "decidir": "Decision deadline", "precio": "Price", "sin_validar": "not validated, not published",
        "nhc": "The NHC's Atlantic feed, read on 2026-12-02 for the PP15 demo: “The Atlantic hurricane season runs from June 1st through November 30th.”",
        "idea_h": "The idea being tested", "idea": ["Internal alerts for staff and guests in Spanish and English, prepared when COE, INDOMET or the NHC publish a warning, and sent only after the crisis manager approves them. Always pointing to official information; no safety instructions of its own.",
                                                 "A shutdown checklist per area, with an owner and a time for each step.",
                                                 "Day-after facility status: each owner marks their area (operational, damaged, closed) from a phone, even with weak signal.",
                                                 "A log of who approved what and when, for the insurer or head office."],
        "idea_n": "The technical proof exists as a public demo (fictitious shelters, simulated sending):", "idea_l": "PP15 · hurricane alerts with human approval",
        "hip_h": "Hypotheses (none tested yet)", "hip_th": ["#", "Hypothesis", "Confirmed if…"],
        "hips": [("H1", "Warning staff and guests is manual today (WhatsApp groups, calls, paper) and fails or runs late.", "they tell a concrete recent case of delays or contradictory messages"),
                 ("H2", "The crisis manager wants to approve every alert before it goes out and can't today.", "they mention fear of unauthorized messages or contradicting COE"),
                 ("H3", "The shutdown checklist and facility status live on paper; the day after, nobody knows quickly what is working.", "they walk the site or phone people one by one"),
                 ("H4", "There is a season or safety budget with a named owner.", "they name the budget and who signs"),
                 ("H5", "A free, bounded pilot before June 1, 2027 is worth a date.", "they set a date and an owner")],
        "ent_h": "Five interviews", "ent": "Two resorts, two free-trade-zone companies and one logistics operator, ideally in different provinces. 25 minutes, past facts only, no selling, and the demo is shown only at the end. Nobody has been contacted yet: the outreach messages are drafts waiting for Jeremy's approval.",
        "tab_h": "Interview scorecard", "tab_p": "Log each interview as it happens and the cut criterion is applied automatically. Nothing is sent or stored anywhere; it stays in this page. The sample answers are empty because no interview has been done.",
        "f": {"hecha": "Done", "segmento": "Segment", "dolor": "Pain (0–3)", "proceso": "Current process", "decide": "Decision-maker identified", "presupuesto": "Budget exists", "piloto": "Accepts a pilot with a date"},
        "ent_n": "Interview {n}",
        "seg": {"resort": "Resort", "zona_franca": "Free-trade-zone company", "logistica": "Logistics operator"},
        "dol": ["0 · no problems recalled", "1 · minor annoyance", "2 · cost money, hours or a real scare", "3 · serious or repeated"],
        "pro": {"ninguno": "None", "papel": "Paper", "whatsapp": "WhatsApp groups / calls", "sistema": "A system"},
        "pre": {"si": "Yes, with an owner", "no": "No", "no_sabe": "Doesn't know"},
        "out": {"hechas": "Interviews", "dolor": "With pain ≥ 2", "pilotos": "Pilots with a date (with pain)", "presupuesto": "Budget yes", "segmento": "Segment with most pain", "decision": "Decision"},
        "limpiar": "Clear",
        "dec": {"faltan": "Not yet: fewer than 5 interviews", "seguir": "Go: build the minimum private version", "ajustar": "Adjust: change one thing, 5 more interviews", "cortar": "Stop: no private version"},
        "exp": {"faltan": "Don't decide with fewer than five interviews.", "seguir": "Run the pilots before June 1 and only then set a price, based on what each company said last season cost them.",
                "ajustar": "The problem exists but there is no commitment. Change the segment or the offer and do one more round.", "cortar": "Fewer than two companies feel the pain. PP15 stays as a portfolio piece; tenders follow their own calendar."},
        "corte_h": "Cut criterion (proposal, to approve before the first interview)",
        "corte": [("Go", "≥ 3 with pain ≥ 2, ≥ 2 pilots with a date, ≥ 1 budget with an owner"), ("Adjust", "≥ 2 with pain ≥ 2 but no go: one more round, once"), ("Stop", "< 2 with pain ≥ 2")],
        "corte_n": "Deadline: March 31, 2027. With no five interviews by then, the answer for the 2027 season is stop: a pilot starting in June is too late.",
        "precio_h": "Price: not yet", "precio_p": "There is no price on this page on purpose. The model to test is a setup fee plus a seasonal monthly fee, but the number comes after the interviews, from what each company says the last season cost them. Jeremy approves any price before it is said to a client.",
        "lic_h": "Multilateral tenders: later", "lic_p": "Early-warning projects in the Caribbean are funded and tendered formally, with 6–18 month cycles. Figures quoted in the brief (not re-verified here):",
        "lic": [("CREWS Dominican Republic: US$4.5M, May 2026 – May 2030", "https://crews-initiative.org/project/dominican-republic/"), ("GCF: US$103.2M for early-warning systems in 7 countries", "https://www.undp.org/node/584136")],
        "lic_n": "No portal registration, terms or applications without Jeremy's approval. A finished private pilot would be the credential for that route.",
        "docs_h": "Documents", "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4) · Validation experiment, no client data",
    },
    "es": {
        "title": "Continuidad ante huracanes para resorts y zonas francas · experimento de validación",
        "desc": "Página de validación, no de venta: cinco entrevistas con resorts, empresas de zona franca y un operador logístico en RD deciden si vale la pena construir un servicio de avisos al personal y estado de instalaciones. Todavía sin precios.",
        "skip": "Saltar al contenido", "tag": "N20 · experimento, oleada 3 · todavía no está a la venta", "ol": "English",
        "h1": "¿Avisar al personal antes de un huracán le cuesta dinero de verdad a un resort? Lo pregunto antes de construir.",
        "hero": "La idea: avisos internos que aprueba el gerente de crisis, una lista de cierre y el estado de las instalaciones el día después, para resorts, zonas francas y operadores logísticos en RD. Antes de escribir una línea de la versión privada, cinco entrevistas deben mostrar que el problema es real, que alguien tiene presupuesto y que dos empresas ponen fecha a un piloto.",
        "cta": "Ver el tablero de entrevistas", "cta2": "Conversemos 25 minutos",
        "board_h": "Estado del experimento (real)", "hechas": "Entrevistas hechas", "hip": "Hipótesis probadas", "dias": "Días hasta la temporada 2027 (1 de junio)",
        "decidir": "Fecha límite para decidir", "precio": "Precio", "sin_validar": "sin validar, no publicado",
        "nhc": "Feed del Atlántico del NHC, leído el 2026-12-02 para la demo PP15: «The Atlantic hurricane season runs from June 1st through November 30th.»",
        "idea_h": "La idea que se pone a prueba", "idea": ["Avisos internos para empleados y huéspedes en español e inglés, preparados cuando el COE, el INDOMET o el NHC publican un aviso, y enviados solo después de que el gerente de crisis los aprueba. Siempre remiten a la información oficial; sin instrucciones de seguridad propias.",
                                                          "Una lista de cierre por área, con responsable y hora de cada paso.",
                                                          "Estado de instalaciones el día después: cada responsable marca su área (operativa, con daños, cerrada) desde el teléfono, aunque haya poca señal.",
                                                          "Un registro de quién aprobó qué y cuándo, para la aseguradora o la casa matriz."],
        "idea_n": "La prueba técnica existe como demo pública (refugios ficticios, envío simulado):", "idea_l": "PP15 · alertas de huracán con aprobación humana",
        "hip_h": "Hipótesis (ninguna probada todavía)", "hip_th": ["#", "Hipótesis", "Se confirma si…"],
        "hips": [("H1", "Avisar a empleados y huéspedes es hoy un proceso manual (grupos de WhatsApp, llamadas, papel) que falla o llega tarde.", "cuentan un caso reciente y concreto de retrasos o mensajes contradictorios"),
                 ("H2", "El gerente de crisis quiere aprobar cada aviso antes de que salga y hoy no puede.", "mencionan miedo a mensajes no autorizados o a contradecir al COE"),
                 ("H3", "La lista de cierre y el estado de las instalaciones viven en papel; el día después nadie sabe rápido qué funciona.", "lo resuelven recorriendo a pie o llamando uno por uno"),
                 ("H4", "Hay un presupuesto de temporada o de seguridad con un dueño con nombre.", "nombran el presupuesto y quién firma"),
                 ("H5", "Un piloto gratuito y acotado antes del 1 de junio de 2027 merece una fecha.", "ponen fecha y responsable")],
        "ent_h": "Cinco entrevistas", "ent": "Dos resorts, dos empresas de zona franca y un operador logístico, idealmente en provincias distintas. 25 minutos, solo hechos pasados, sin vender, y la demo se enseña al final. Todavía no se ha contactado a nadie: los mensajes son borradores que esperan la aprobación de Jeremy.",
        "tab_h": "Tablero de entrevistas", "tab_p": "Anote cada entrevista cuando ocurra y el criterio de corte se aplica solo. No se envía ni se guarda nada en ningún sitio; se queda en esta página. Está vacío porque todavía no se ha hecho ninguna entrevista.",
        "f": {"hecha": "Hecha", "segmento": "Segmento", "dolor": "Dolor (0–3)", "proceso": "Proceso actual", "decide": "Identificó quién decide", "presupuesto": "Hay presupuesto", "piloto": "Acepta un piloto con fecha"},
        "ent_n": "Entrevista {n}",
        "seg": {"resort": "Resort", "zona_franca": "Empresa de zona franca", "logistica": "Operador logístico"},
        "dol": ["0 · no recuerda problemas", "1 · molestia menor", "2 · le costó dinero, horas o un susto real", "3 · grave o repetido"],
        "pro": {"ninguno": "Ninguno", "papel": "Papel", "whatsapp": "Grupos de WhatsApp / llamadas", "sistema": "Un sistema"},
        "pre": {"si": "Sí, con dueño", "no": "No", "no_sabe": "No sabe"},
        "out": {"hechas": "Entrevistas", "dolor": "Con dolor ≥ 2", "pilotos": "Pilotos con fecha (con dolor)", "presupuesto": "Presupuesto sí", "segmento": "Segmento con más dolor", "decision": "Decisión"},
        "limpiar": "Vaciar",
        "dec": {"faltan": "Todavía no: menos de 5 entrevistas", "seguir": "Seguir: construir la versión privada mínima", "ajustar": "Ajustar: cambiar una cosa, 5 entrevistas más", "cortar": "Cortar: sin versión privada"},
        "exp": {"faltan": "No se decide con menos de cinco entrevistas.", "seguir": "Hacer los pilotos antes del 1 de junio y solo entonces fijar precio, con lo que cada empresa dijo que le costó la última temporada.",
                "ajustar": "El problema existe pero no hay compromiso. Cambiar el segmento o la oferta y hacer una ronda más.", "cortar": "Menos de dos empresas sienten el dolor. PP15 queda como portafolio; las licitaciones siguen su propio calendario."},
        "corte_h": "Criterio de corte (propuesta, a aprobar antes de la primera entrevista)",
        "corte": [("Seguir", "≥ 3 con dolor ≥ 2, ≥ 2 pilotos con fecha, ≥ 1 presupuesto con dueño"), ("Ajustar", "≥ 2 con dolor ≥ 2 sin llegar a «seguir»: una ronda más, una sola vez"), ("Cortar", "< 2 con dolor ≥ 2")],
        "corte_n": "Fecha límite: 31 de marzo de 2027. Si para entonces no hay cinco entrevistas, la respuesta para la temporada 2027 es cortar: un piloto que empiece en junio llega tarde.",
        "precio_h": "Precio: todavía no", "precio_p": "Esta página no tiene precio a propósito. El modelo a probar es instalación más mensualidad de temporada, pero la cifra sale de las entrevistas, de lo que cada empresa diga que le costó la última temporada. Jeremy aprueba cualquier precio antes de decírselo a un cliente.",
        "lic_h": "Licitaciones multilaterales: después", "lic_p": "Los proyectos de alerta temprana del Caribe se financian y se licitan por procuración formal, con ciclos de 6 a 18 meses. Cifras citadas en el encargo (no verificadas de nuevo aquí):",
        "lic": [("CREWS República Dominicana: US$4,5M, mayo 2026 – mayo 2030", "https://crews-initiative.org/project/dominican-republic/"), ("GCF: US$103,2M para sistemas de alerta temprana en 7 países", "https://www.undp.org/node/584136")],
        "lic_n": "Nada de registrarse en portales, aceptar términos ni postular sin la aprobación de Jeremy. Un piloto privado terminado sería la credencial para esa vía.",
        "docs_h": "Documentos", "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4) · Experimento de validación, sin datos de clientes",
    },
}


def head(lang, t, path):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{path}">
<link rel="alternate" hreflang="en" href="{URL}/hurricane-continuity/"><link rel="alternate" hreflang="es" href="{URL}/es/continuidad-huracanes/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#1d2a24"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def fecha(d: date, lang: str) -> str:
    mes = {"en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
           "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]}[lang][d.month - 1]
    return f"{mes} {d.day}, {d.year}" if lang == "en" else f"{d.day} de {mes} de {d.year}"


def tablero(lang, t) -> str:
    sel = lambda name, n, ops: f'<select id="{name}-{n}" name="{name}">{"".join(f"<option value=\"{v}\">{E(l)}</option>" for v, l in ops)}</select>'
    chk = lambda name, n: f'<input type="checkbox" id="{name}-{n}" name="{name}">'
    filas = ""
    for n in range(1, META + 1):
        f = t["f"]
        filas += (f'<fieldset data-n="{n}"><legend>{E(t["ent_n"].format(n=n))}</legend>'
                  f'<div class="c">{chk("hecha", n)}<label for="hecha-{n}">{f["hecha"]}</label></div>'
                  f'<div><label for="segmento-{n}">{f["segmento"]}</label>{sel("segmento", n, [(s, t["seg"][s]) for s in SEGMENTOS])}</div>'
                  f'<div><label for="dolor-{n}">{f["dolor"]}</label>{sel("dolor", n, list(enumerate(t["dol"])))}</div>'
                  f'<div><label for="proceso-{n}">{f["proceso"]}</label>{sel("proceso", n, [(p, t["pro"][p]) for p in PROCESOS])}</div>'
                  f'<div><label for="presupuesto-{n}">{f["presupuesto"]}</label>{sel("presupuesto", n, [(p, t["pre"][p]) for p in ("no_sabe", "si", "no")])}</div>'
                  f'<div class="c">{chk("decide", n)}<label for="decide-{n}">{f["decide"]}</label></div>'
                  f'<div class="c">{chk("piloto", n)}<label for="piloto-{n}">{f["piloto"]}</label></div></fieldset>')
    o = t["out"]
    salida = "".join(f'<div><dt>{o[k]}</dt><dd id="v-{i}">—</dd></div>' for k, i in (("hechas", "hechas"), ("dolor", "dolor"), ("pilotos", "pilotos"), ("presupuesto", "presupuesto"), ("segmento", "segmento")))
    casillas = "".join('<span class="casilla"></span>' for _ in range(META))
    return (f'<div class="tab"><form id="entrevistas" class="entrevistas">{filas}<button type="button" class="cta sec" id="limpiar">{t["limpiar"]}</button></form>'
            f'<div class="resultado" aria-live="polite"><div class="casillas" aria-hidden="true">{casillas}</div><dl>{salida}</dl>'
            f'<p class="k">{o["decision"]}</p><p id="v-decision" class="decision faltan">—</p><p id="v-explica"></p></div></div>')


def page(lang: str, path: str) -> str:
    t, es = T[lang], lang == "es"
    otro = "/hurricane-continuity/" if es else "/es/continuidad-huracanes/"
    slots = "".join(f'<span class="slot{" hecha" if i < ENTREVISTAS_HECHAS else ""}"></span>' for i in range(META))
    dias = (TEMPORADA - HOY).days
    datos = {"umbrales": umbrales(), "textos": {"segmento": t["seg"], "decision": t["dec"], "explica": t["exp"]}}
    hips = "".join(f"<tr><th scope=\"row\">{h}</th><td>{E(x)}</td><td>{E(s)}</td></tr>" for h, x, s in t["hips"])
    corte = "".join(f'<div class="regla"><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in t["corte"])
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    lic = "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in t["lic"])
    return head(lang, t, path) + f"""<script type="application/json" id="datos-validacion">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{otro}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><div><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p><p class="acciones"><a class="cta" href="#tablero">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div>
<div class="cuaderno"><h2>{t["board_h"]}</h2><div class="slots" role="img" aria-label="{ENTREVISTAS_HECHAS} / {META}">{slots}</div>
<dl><div><dt>{t["hechas"]}</dt><dd class="cifra">{ENTREVISTAS_HECHAS} / {META}</dd></div><div><dt>{t["hip"]}</dt><dd class="cifra">0 / {len(t["hips"])}</dd></div>
<div><dt>{t["dias"]}</dt><dd class="cifra">{dias}</dd></div><div><dt>{t["decidir"]}</dt><dd>{fecha(DECIDIR, lang)}</dd></div><div><dt>{t["precio"]}</dt><dd>{t["sin_validar"]}</dd></div></dl>
<p class="nhc">{E(t["nhc"])}</p></div></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-idea"><h2 id="h-idea">{t["idea_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["idea"])}</ol>
<p class="aviso">{E(t["idea_n"])} <a href="{PP15}{"/es/alertas-huracan/" if es else "/hurricane-alerts/"}">{t["idea_l"]}</a></p></section>
<section aria-labelledby="h-hip"><h2 id="h-hip">{t["hip_h"]}</h2><div class="tabla" tabindex="0" role="region" aria-label="{"Tabla de hipótesis" if es else "Hypotheses table"}"><table><thead><tr>{"".join(f'<th scope="col">{E(x)}</th>' for x in t["hip_th"])}</tr></thead><tbody>{hips}</tbody></table></div></section>
<section aria-labelledby="h-ent"><h2 id="h-ent">{t["ent_h"]}</h2><p class="lead">{E(t["ent"])}</p></section>
<section id="tablero" aria-labelledby="h-tab"><h2 id="h-tab">{t["tab_h"]}</h2><p class="lead">{E(t["tab_p"])}</p>{tablero(lang, t)}</section>
<section aria-labelledby="h-corte"><h2 id="h-corte">{t["corte_h"]}</h2><dl class="reglas">{corte}</dl><p class="aviso">{E(t["corte_n"])}</p></section>
<section aria-labelledby="h-precio"><h2 id="h-precio">{t["precio_h"]}</h2><p class="lead">{E(t["precio_p"])}</p></section>
<section aria-labelledby="h-lic"><h2 id="h-lic">{t["lic_h"]}</h2><p class="lead">{E(t["lic_p"])}</p><ul>{lic}</ul><p class="k">{E(t["lic_n"])}</p></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul class="docs">{docs}</ul></section>
<section aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a> · <a href="{REPO}">GitHub</a></p></section>
</main><footer class="wrap"><p>{E(t["foot"])}</p></footer><script src="/validacion.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "validacion.js", "favicon.svg", "vercel.json", "og.png"):
        if (ROOT / "web" / f).exists():
            shutil.copy(ROOT / "web" / f, SITE / f)
    (SITE / "docs").mkdir()
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    for lang, rutas in RUTAS.items():
        for r in rutas:
            (SITE / r).mkdir(parents=True, exist_ok=True)
            (SITE / r / "index.html").write_text(page(lang, "/" + (r + "/" if r else "")), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/hurricane-continuity/", "/es/continuidad-huracanes/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
