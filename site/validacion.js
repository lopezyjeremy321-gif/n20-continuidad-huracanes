// N20 · Tablero de validación: anota las 5 entrevistas y aplica el criterio de corte (seguir / ajustar / cortar).
// Misma lógica que validacion/criterio.py (los tests comparan con node). No se envía nada a ningún servidor.
"use strict";
const N20 = {
  SEGMENTOS: ["resort", "zona_franca", "logistica"],
  PROCESOS: ["ninguno", "papel", "whatsapp", "sistema"],
  PRESUPUESTO: ["si", "no", "no_sabe"],
  limpiar(e) {
    let d = e.dolor === undefined ? 0 : e.dolor;
    d = typeof d === "number" && Number.isInteger(d) ? d : 0;
    return {
      segmento: N20.SEGMENTOS.includes(e.segmento) ? e.segmento : "resort",
      dolor: Math.max(0, Math.min(3, d)),
      proceso: N20.PROCESOS.includes(e.proceso) ? e.proceso : "ninguno",
      decide: Boolean(e.decide),
      presupuesto: N20.PRESUPUESTO.includes(e.presupuesto) ? e.presupuesto : "no_sabe",
      piloto: Boolean(e.piloto),
    };
  },
  evaluar(u, entrevistas) {
    const es = entrevistas.filter((e) => e.hecha).map(N20.limpiar).slice(0, u.META);
    const conDolor = es.filter((e) => e.dolor >= u.UMBRAL_DOLOR).length;
    const pilotos = es.filter((e) => e.piloto && e.dolor >= u.UMBRAL_DOLOR).length;
    const presupuesto = es.filter((e) => e.presupuesto === "si").length;
    const decisores = es.filter((e) => e.decide).length;
    const seg = {};
    N20.SEGMENTOS.forEach((s) => { seg[s] = es.filter((e) => e.segmento === s && e.dolor >= u.UMBRAL_DOLOR).length; });
    let decision;
    if (es.length < u.META) decision = "faltan";
    else if (conDolor >= u.MIN_DOLOR_SEGUIR && pilotos >= u.MIN_PILOTOS_SEGUIR && presupuesto >= u.MIN_PRESUPUESTO_SEGUIR) decision = "seguir";
    else if (conDolor >= u.MIN_DOLOR_AJUSTAR) decision = "ajustar";
    else decision = "cortar";
    let mejor = null;
    if (Object.values(seg).some((v) => v > 0)) mejor = N20.SEGMENTOS.reduce((a, s) => (seg[s] > seg[a] ? s : a), N20.SEGMENTOS[0]);
    return { hechas: es.length, con_dolor: conDolor, pilotos, presupuesto, decisores, segmento_con_mas_dolor: mejor, decision };
  },
};
if (typeof module !== "undefined") module.exports = N20;

if (typeof document !== "undefined" && document.getElementById("datos-validacion")) {
  const D = JSON.parse(document.getElementById("datos-validacion").textContent);
  const f = document.getElementById("entrevistas");
  const leer = () => [...f.querySelectorAll("fieldset[data-n]")].map((fs) => {
    const v = (k) => fs.querySelector(`[name="${k}"]`);
    return { hecha: v("hecha").checked, segmento: v("segmento").value, dolor: Number(v("dolor").value), proceso: v("proceso").value,
      decide: v("decide").checked, presupuesto: v("presupuesto").value, piloto: v("piloto").checked };
  });
  const pintar = () => {
    const r = N20.evaluar(D.umbrales, leer());
    document.getElementById("v-hechas").textContent = `${r.hechas} / ${D.umbrales.META}`;
    document.getElementById("v-dolor").textContent = String(r.con_dolor);
    document.getElementById("v-pilotos").textContent = String(r.pilotos);
    document.getElementById("v-presupuesto").textContent = String(r.presupuesto);
    document.getElementById("v-segmento").textContent = r.segmento_con_mas_dolor ? D.textos.segmento[r.segmento_con_mas_dolor] : "—";
    const dec = document.getElementById("v-decision");
    dec.textContent = D.textos.decision[r.decision];
    dec.className = "decision " + r.decision;
    document.getElementById("v-explica").textContent = D.textos.explica[r.decision];
    document.querySelectorAll(".casilla").forEach((c, i) => c.classList.toggle("hecha", i < r.hechas));
  };
  f.addEventListener("input", pintar);
  f.addEventListener("change", pintar);
  document.getElementById("limpiar").addEventListener("click", () => { f.reset(); pintar(); });
  pintar();
}
