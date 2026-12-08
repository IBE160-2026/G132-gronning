---
title: 'Synkroniser planfelt ved endret beregningsgrunnlag'
type: 'bugfix'
created: '2026-12-08'
status: 'done'
route: 'oneshot'
baseline_commit: '647fe4e02d0360240260ae2e2cc016658becea2a'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Faktisk nettleserprøve viser at beregningen oppdateres når scenario eller
dataversjon endres, mens alle tolv redigeringsfelt kan beholde gamle mengder.
Appen krever da feilaktig begrunnelse for hver uke og sperrer godkjenning.
Nullstill mengder, begrunnelser og bekreftelse ved endret grunnlag og send de
nye standardverdiene uttrykkelig til nettleseren. Uendret utkast skal beholde
bevisste ukejusteringer. Bevar lagrede dataversjoner og godkjenninger samt
eksisterende prosent-/avrundingsregler. Kontroller den reelle nettleserflyten
og legg til regresjonstest som dekker overføring av nye feltverdier til
klienten, ikke bare AppTests interne standardverdier.

</frozen-after-approval>

## Implementation Notes

Ingen åpne intensjonsvalg eller irreversible dataendringer i selve rettelsen.
Avgrenset til `plan_ui.py`, regresjonstest og dokumentasjon.
`reset_adjustments` sletter session state, men frontend kan fortsatt sende
forrige widgetverdi med samme nøkkel. Sett nye session-verdier eksplisitt
før widgetene opprettes, slik at Streamlit sender en verdioppdatering.
Fjern samtidig konkurrerende `value`-argument fra mengdefeltene.

Native Edge-prøve etter rettelsen: original dataversjon, MA(4), Høy +20 %,
margin +10 % gir alle tolv felt = 19 uten falske begrunnelsesfeil. Første uke
endret til 25 krever begrunnelse, deretter godkjent som
`30aed956-33e8-4d09-a16d-dc5c288330a9`. Faktisk nedlastet CSV er kontrollert
mot SQLite-snapshotet: tolv eksakte mengder og total 234.
Liten hjelpetekst skiller historisk mengderettelse fra fremtidig ukejustering.

## Review Triage Log

- Reset 1: medium, patch – sletting ved kort/ugyldig import beholdt gammelt
  fingeravtrykk, slik at initialisering kunne hoppes over ved retur. Nullstill
  fingeravtrykket sammen med feltene. Regresjonstest inkluderer retur fra
  ugyldig import og eksisterende test dekker kort historikk.
- Reset 2: medium, patch – den første nye testen dekket bare uendret utkast
  ved scenariobytte. Utvidet med egendefinert mengde/begrunnelse/bekreftelse,
  eksplisitte klientoppdateringer av alle tre og bytte av lagret dataversjon.
  Alle fem godkjenningsvisningstester bestod på 23,310 sekunder.

Samlet sluttkontroll: 42 tester bestod på 49,139 sekunder. `git diff --check`
bestod. Rettelsen er bekreftet med faktisk scenariobytte, ukejustering,
godkjenning og CSV-nedlasting i native Edge. Ingen kildeversjoner ble slettet.
