# N20 · Continuidad ante huracanes para resorts y zonas francas (experimento de validación)

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Todos los servicios](https://jeiperd-servicios.vercel.app/es/todos-los-servicios/) · [English](https://jeiperd-servicios.vercel.app/all-services/)

**No es una página de venta.** La lista auditada convirtió N20 en un **EXPERIMENTO** (oleada 3): antes de construir la versión privada (avisos internos aprobados por el gerente de crisis, lista de cierre y estado de instalaciones el día después) hay que hacer **5 entrevistas** a resorts, empresas de zona franca y un operador logístico en RD, y aplicar un criterio de corte. **Sin precios publicados.** Las licitaciones de organismos multilaterales quedan para después.

Página: https://n20-continuidad-huracanes.vercel.app/es/continuidad-huracanes/ · English: https://n20-continuidad-huracanes.vercel.app/hurricane-continuity/ · [English README](README.en.md)
Prueba técnica: [PP15 · alertas de huracán con aprobación humana](https://pp15-alertas-huracan.vercel.app/es/alertas-huracan/) (demo).

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Tablero de entrevistas](docs/capturas/tablero.png)

## Estado real (2026-12-02)
| Qué | Valor |
|---|---|
| Entrevistas hechas | **0 de 5** (nadie contactado todavía) |
| Hipótesis probadas | 0 de 5 |
| Días hasta la temporada 2027 (1 de junio) | 181 |
| Fecha límite para decidir | 31 de marzo de 2027 [inferencia] |
| Precio | sin validar, no publicado |

## Qué hay
- **Página EN/ES** con la cabecera «cuaderno del experimento» (5 casillas vacías, datos reales), la idea, las hipótesis H1–H5, el guion, el **tablero de entrevistas** que aplica el criterio de corte (seguir / ajustar / cortar), por qué no hay precio y la vía de licitaciones para después.
- **Negocio** (`negocio/`): [hipótesis](negocio/HIPOTESIS.md), [guion de entrevistas ES](negocio/GUION-ENTREVISTAS.md) y [EN](negocio/INTERVIEW-SCRIPT.md), [criterio de corte](negocio/CRITERIO-CORTE.md), [concepto de la oferta sin precio](negocio/OFERTA-CONCEPTO.md), [a quién pedir entrevistas](negocio/ACTORES-RD.md), [mensajes borrador](negocio/MENSAJES-BORRADOR.md) (sin enviar), [licitaciones después](negocio/LICITACIONES-DESPUES.md), plantillas `REGISTRO-ENTREVISTAS.csv` y `CRM.csv` (vacías).

## Resultados de la verificación (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Tablero con un escenario ficticio «seguir» (3 con dolor, 2 pilotos, 1 presupuesto) | «Seguir», igual que Python |
| Mismo escenario sin pilotos | «Ajustar», igual que Python |
| Vaciar | vuelve a «Todavía no: menos de 5 entrevistas» |
| Tablero JS = Python | 204 casos con node |
| Página y documentos sin precios (salvo cifras de mercado citadas del encargo) | sí (test) |
| Accesibilidad (axe WCAG 2.2 AA + buenas prácticas; EN/ES, claro/oscuro, vacío y lleno) | 0 violaciones |
| Móvil 390 px sin scroll horizontal · errores JS | sí · 0 |
| Pruebas | 7/7 OK |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_site.py
python scripts/verify_site.py      # puerto 4651
python -m unittest discover -s tests -t .
```

Comandos y reglas: [AGENTS.md](AGENTS.md) · Decisiones: [DECISIONES.md](DECISIONES.md) · Pendientes: [PENDIENTES.md](PENDIENTES.md)

Código MIT. Fuentes Spectral, Commissioner y Victor Mono bajo SIL Open Font License.
Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
