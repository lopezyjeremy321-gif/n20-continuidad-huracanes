# N20 · Hurricane continuity for resorts and free-trade zones (validation experiment)

**Not a sales page.** The audited plan turned N20 into an **EXPERIMENT** (wave 3): before building the private version (staff alerts approved by the crisis manager, shutdown checklist, day-after facility status), **five interviews** with resorts, free-trade-zone companies and a logistics operator in the Dominican Republic must pass a cut criterion. **No published prices.** Multilateral tenders come later.

Page: https://n20-continuidad-huracanes.vercel.app/hurricane-continuity/ · Español: https://n20-continuidad-huracanes.vercel.app/es/continuidad-huracanes/
Technical proof: [PP15 · hurricane alerts with human approval](https://pp15-alertas-huracan.vercel.app/hurricane-alerts/) (demo).

## Real status (2026-12-02)
| Item | Value |
|---|---|
| Interviews done | **0 of 5** (nobody contacted yet) |
| Hypotheses tested | 0 of 5 |
| Days until the 2027 season (June 1) | 181 |
| Decision deadline | March 31, 2027 (proposal) |
| Price | not validated, not published |

## What's inside
- EN/ES page with the "experiment notebook" header, the idea, hypotheses H1–H5, the interview plan, an **interview scorecard** that applies the cut criterion (go / adjust / stop), why there is no price yet, and the tender route for later.
- `negocio/`: hypotheses, interview scripts (ES and [EN](negocio/INTERVIEW-SCRIPT.md)), cut criterion, offer concept without a price, who to ask (not contacted), outreach drafts (not sent), tenders later, empty interview log and CRM templates.

## Verification (`verificacion/resultados.json`)
Scorecard = Python on fictitious go/adjust scenarios and 204 node cases · no prices on the page (test) · axe 0 violations (EN/ES, light/dark) · mobile 390 px OK · 0 JS errors · 7/7 tests.

```
pip install -r requirements.txt
python scripts/build_site.py
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Code MIT. Fonts under SIL Open Font License. Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
