---
title: 'Tydelig beslutningsgrunnlag fra data til godkjent plan'
type: 'feature'
created: '2026-12-14'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent">

## Intent

Gjør den eksisterende planflyten lettere å forstå: synlig rekkefølge fra
datagrunnlag via metodevurdering og justering til godkjenning/eksport,
tydelig forskjell mellom aktivt utkast og tidligere lagret plan. Løft fram
utviklingsvinduene som beslutningsgrunnlag for manuelt metodevalg, med
forklaring av MAE. Behold separat holdout tilgjengelig som sluttkontroll.
Ingen automatisk metodevelger, nye metoder, endrede beregningsregler,
databaseendringer eller arbeid på refleksjonsrapporten.

</frozen-after-approval>

## Implementation Notes

- Ingen uavklarte valg eller irreversible handlinger. Avgrenset til
  `app.py`, `plan_ui.py`, relevante UI-tester og brukerdokumentasjon.
- Gjenbruk `evaluate` uendret. Utviklingsscore er gjennomsnitt av de to
  like lange 12-ukersvinduene, gruppert per metode. Holdout holdes utenfor.
- Ingen ny offentlig API eller avhengighet. Valgt metode endres bare av
  brukeren. Kort historikk beholder dagens informative validering.
- Prøv scoregrunnlag mot uavhengig beregning, produktbytte, uendret valgt
  metode, utkaststatus og lagret plan; kjør eksisterende suite.
- Implementert i app.py og plan_ui.py; metodegrunnlaget rendres i en
  plassholder etter datastatus og før graf/scenario. Ingen widgetnøkler
  eller beregningsmoduler endret. README og sesjonslogg oppdatert.
- 43 tester bestod etter gjennomgangens rettelser på 46,790 sekunder.
  Edge, lyst tema, omtrent 530 piksler: veiledning, metodeoversikt,
  datoperioder og ny rekkefølge kontrollert. Ingen testgodkjenning opprettet.

## Review Triage Log

- medium, patch: Fremhevet evaluering manglet begrensningen til første
  104 uker. Flyttet forklaringen fram og lagt til faktiske datoer for
  utviklingsperioden og holdout. Selve evalueringsregelen er uendret.
- low, patch: Metodegrunnlaget kom etter scenariojusteringene, i strid med
  veiledningens rekkefølge. Rendres nå etter valg/datastatus, før grafen
  og justeringene. Bekreftet faktisk rekkefølge i Edge.
- low, patch: Ny resultattekst var ikke kontrollert ved metode-/produktbytte.
  Testen varierer nå utviklingsresultatene per produkt og kontrollerer
  nøyaktig valgt metodenavn og MAE for to metoder på to produkter.
