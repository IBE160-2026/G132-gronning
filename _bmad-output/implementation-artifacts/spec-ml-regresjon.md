---
title: 'Lokal ML-regresjon som fjerde prognosemetode'
type: 'feature'
created: '2026-12-14'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent">

## Intent

Legg til én enkel trent regresjonsmodell som fjerde metode i den eksisterende
appen. Den skal bruke samme datagrunnlag, tolvukershorisont, tidsordnede
evalueringsvinduer og MAE som de klassiske metodene. Koble den til graf,
scenario, justering, godkjenning, lagret snapshot og eksport. Forklar at ML
ikke nødvendigvis er bedre, og behold manuelt metodevalg. Ingen API-tjeneste,
automatisk tuning, modelljakt, endring i tidligere godkjenninger eller
arbeid på refleksjonsrapporten. Dette er en ny beslutning 14. desember,
ikke en omskriving av novemberbeslutningen om v1 uten ML.

</frozen-after-approval>

## Implementation Notes

- Ingen uavklarte valg eller irreversible endringer. Lokal Ridge-regresjon
  med fast alfa 1, standardisering, fire salgslag og sin/cos for periode
  52. Egenskaper og alfa bestemmes før ML-resultater inspiseres; ingen tuning.
- Hver treningsrad for uke t bruker bare salg før t og kjent syklusposisjon.
  Skaler og modell trenes kun på treningsdelen. Rekursiv prognose bruker
  egne tidligere prognoser, aldri faktisk salg i testvinduet. Negative
  prognoser settes til null før neste steg. Ingen forhåndstrent modellfil.
- Behold minimum 52 historikkuker (48 treningsrader for Ridge) og minimum
  104 for evaluering. Samme første 104 uker og horisonter for alle metoder.
- `forecasting.py`: isolert trenings-/prognosefunksjon og metodekonstanter.
  `plans.py`: eksplisitte ML-parametere, pakkeversjon og beregningsversjon
  for nye ML-snapshot. Eksisterende snapshot leses uendret.
- `app.py`, tester og requirements: fjerde metode, forklaring og installasjon.
  README/kravbevis/brief-addendum/arkitektur får datert oppfølging som
  skiller opprinnelig v1 fra ML-tillegget. Historiske logger beholdes.
- Kontroller tidslekkasje ved alle tre opprinnelser, lag/rekursjon, null og
  konstant salg, determinisme, 52-ukersgrense, alle produkter, ML-scenario,
  godkjenning/eksport, pakkeinstallasjon og faktisk nettleserflyt.
- Tidligere holdout-resultater for klassiske metoder er allerede vist.
  Ikke framstill denne sene utvidelsen som en ny blind ekstern validering.
- Implementert med scikit-learn 1.10.0. Eksplisitt fit_intercept=True og
  versjonsmetadata i ML-snapshot. Begrenset prosesscache for åtte
  historikk/horisont-par returnerer kopierte prognoselister; innstillinger
  er faste i kildekoden, og kode-/pakkeendringer krever serveromstart.
- Før gjennomgang bestod 48 tester i utviklingsmiljøet (47,448 sekunder)
  og i nytt miljø/separat kildekopi (54,004 sekunder). Etter rettelsene
  bestod 49 tester i utviklingsmiljøet (46,005 sekunder) og fem ML-tester
  i det nye miljøet (0,083 sekunder). pip check bestod i begge.
- Publisert MAE-tabell er gjenskapt med scripts.report_forecast_scores og
  alle fem produktradene sammenlignet med dokumentet uten avvik.
- Faktisk Edge-prøve av ML, Høy +20 %, margin +10 %, første uke 21→22 med
  begrunnelse, godkjenning, eksplisitt gjenåpning og CSV-nedlasting.
  Snapshot fe66090e-d7bb-4c8b-9c06-43d0ec66f1e4 beholdes som syntetisk test.
  Alle feltene i tolv CSV-rader stemte med lagret snapshot: 1 322 byte,
  total 330 stykk. Lyst tema og omtrent 530 piksler; ikke ny full
  tastatur-/skjermleserprøve. Serveren ble startet på nytt etter gammel
  import i den åpne Streamlit-prosessen.

## Review Triage Log

- medium, patch: Gammel UI-tekst sa at ingen trent modell brukes. Teksten
  skiller nå tre klassiske metoder fra lokalt trent Ridge.
- low, defer: Klassisk godkjenning kaller fortsatt det felles grensesnittet
  for alle metoder. Ekstra trening er reell ved første kall; en gyldig
  inndata som får ML til å feile særskilt er ikke funnet. Valgt-metode-API
  er utsatt som intern videreutvikling i deferred-work.md.
- low, patch: Scenariojusteringer trente ML om igjen på samme historikk.
  Cache er lagt til; test bekrefter gjenbruk, ny trening ved historikkendring
  og at endring av en returnert liste ikke endrer mellomlagrede verdier.
- low, patch: fit_intercept var implisitt. Satt eksplisitt i Ridge og
  lagret/kontrollert i ML-snapshot.
- low, patch: Publisert resultattabell manglet kjørbar gjenskaping.
  Ny rapportkommando validerer/sorterer medfølgende CSV og gjenskaper alle
  fire metoders utviklings-/holdout-resultater. Fem produktrader kontrollert.
