"""Criterio de corte del experimento N20 (fuente única; web/validacion.js repite la lógica y los tests comparan con node).
Los umbrales son una propuesta [inferencia]: Jeremy debe aprobarlos antes de la primera entrevista y no cambiarlos a mitad."""
from __future__ import annotations

META = 5                  # entrevistas antes de decidir
UMBRAL_DOLOR = 2          # dolor 0-3: 2 = «nos costó dinero o un susto real la última temporada»
MIN_DOLOR_SEGUIR = 3      # de 5
MIN_PILOTOS_SEGUIR = 2    # aceptan un piloto con fecha antes del 1 de junio
MIN_PRESUPUESTO_SEGUIR = 1
MIN_DOLOR_AJUSTAR = 2
SEGMENTOS = ("resort", "zona_franca", "logistica")
PROCESOS = ("ninguno", "papel", "whatsapp", "sistema")
PRESUPUESTO = ("si", "no", "no_sabe")


def limpiar(e: dict) -> dict:
    d = e.get("dolor", 0)
    d = d if isinstance(d, int) and not isinstance(d, bool) else 0
    return {"segmento": e.get("segmento") if e.get("segmento") in SEGMENTOS else "resort", "dolor": max(0, min(3, d)),
            "proceso": e.get("proceso") if e.get("proceso") in PROCESOS else "ninguno", "decide": bool(e.get("decide")),
            "presupuesto": e.get("presupuesto") if e.get("presupuesto") in PRESUPUESTO else "no_sabe", "piloto": bool(e.get("piloto"))}


def evaluar(entrevistas: list[dict]) -> dict:
    es = [limpiar(e) for e in entrevistas if e.get("hecha")][:META]
    con_dolor = sum(1 for e in es if e["dolor"] >= UMBRAL_DOLOR)
    pilotos = sum(1 for e in es if e["piloto"] and e["dolor"] >= UMBRAL_DOLOR)
    presupuesto = sum(1 for e in es if e["presupuesto"] == "si")
    decisores = sum(1 for e in es if e["decide"])
    segmentos = {s: sum(1 for e in es if e["segmento"] == s and e["dolor"] >= UMBRAL_DOLOR) for s in SEGMENTOS}
    if len(es) < META:
        decision = "faltan"
    elif con_dolor >= MIN_DOLOR_SEGUIR and pilotos >= MIN_PILOTOS_SEGUIR and presupuesto >= MIN_PRESUPUESTO_SEGUIR:
        decision = "seguir"
    elif con_dolor >= MIN_DOLOR_AJUSTAR:
        decision = "ajustar"
    else:
        decision = "cortar"
    mejor = max(SEGMENTOS, key=lambda s: (segmentos[s], -SEGMENTOS.index(s))) if any(segmentos.values()) else None
    return {"hechas": len(es), "con_dolor": con_dolor, "pilotos": pilotos, "presupuesto": presupuesto, "decisores": decisores,
            "segmento_con_mas_dolor": mejor, "decision": decision}


def umbrales() -> dict:
    return {"META": META, "UMBRAL_DOLOR": UMBRAL_DOLOR, "MIN_DOLOR_SEGUIR": MIN_DOLOR_SEGUIR, "MIN_PILOTOS_SEGUIR": MIN_PILOTOS_SEGUIR,
            "MIN_PRESUPUESTO_SEGUIR": MIN_PRESUPUESTO_SEGUIR, "MIN_DOLOR_AJUSTAR": MIN_DOLOR_AJUSTAR}
