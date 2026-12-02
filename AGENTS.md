# AGENTS.md · N20 Continuidad ante huracanes (experimento de validación)

Negocio asociado a la prueba técnica PP15 (`pp15-alertas-huracan`). Lista auditada: EXPERIMENTO, oleada 3, precio sin validar.

| Qué | Dónde / comando |
|---|---|
| Criterio de corte (fuente única) | `validacion/criterio.py`; `web/validacion.js` repite la lógica y los tests comparan con node |
| Página | `python scripts/build_site.py` → `site/` (Vercel `n20-continuidad-huracanes`, Root Directory `site`) |
| Estado real del experimento | `ENTREVISTAS_HECHAS` en `scripts/build_site.py` (actualizar a mano con `negocio/REGISTRO-ENTREVISTAS.csv`) |
| Verificación | `python scripts/verify_site.py` (puerto 4651) → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Negocio | `negocio/` |

## Reglas
- **No publicar precios** hasta que el criterio diga «seguir» y Jeremy los apruebe (test `SinPrecios`).
- **No contactar a nadie**: los mensajes de `MENSAJES-BORRADOR.md` y la lista de `ACTORES-RD.md` esperan a Jeremy.
- No cambiar los umbrales a mitad del experimento.
- No registrarse en portales de procuración ni aceptar términos.
- Los escenarios del tablero en `verify_site.py` son ficticios; nunca presentarlos como entrevistas reales.
