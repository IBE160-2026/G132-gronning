---
title: 'CSV-eksport av godkjent plan'
type: 'feature'
created: '2026-12-08'
status: 'done'
route: 'oneshot'
baseline_commit: '491caf82cd3c128310e459922397bcbd458ef6a2'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Eksporter den åpne, lagrede godkjenningens tolv eksakte heltallsmengder som
UTF-8 CSV med komma, uten ny prognose eller avrunding. Felt er `plan_id`,
`dataset_id`, `product_id`, `week_start`, `unit`, `scenario` og
`approved_quantity`. Bevar produkt-ID og andre felt nøyaktig med korrekt
CSV-sitering. Hent snapshotet med ny serverkontroll av planleggersesjonen.
Tilby en nedlastingslenke med kontrollert UUID-basert filnavn bare ved åpnet
godkjent plan, med samme base64-data-URI som eksisterende datasetteksport.
Endring av aktivt utkast skal ikke endre eksporten. Ingen eksport av utkast
og ingen ubeskyttet mediaadresse. Test eksakte tolv rader etter gjenåpning,
endret utkast, avvist sesjon, CSV-sitering og lenkens innhold/filnavn.

</frozen-after-approval>

## Implementation Notes

Liten additiv endring uten nye domenevalg eller irreversible handlinger.
Gjenbruker `PlanStore.get` sin tilgangskontroll og åpnet plan-ID i `plan_ui`.
Ingen nye avhengigheter. Bruk `csv.DictWriter` for korrekt sitering og en
separat funksjon i `plan_export.py` for testbar eksport. Oppdater veiledning,
status og test av innlogging → lagring → godkjenning → gjenåpning → CSV.

Samlet testsamling: 41 bestod på 46,032 sekunder. Etter siste forbedring av
umiddelbar åpning/eksport bestod alle 13 berørte plantester på 28,347 sekunder.
`git diff --check` bestod. Ingen nye avhengigheter eller fjernoperasjoner.
Manuell nedlasting og visuell kontroll er fortsatt utsatt, med konkret
verktøyfeil registrert i deferred-work og issues.

## Review Triage Log

- Egen flytkontroll: medium, patch – den første godkjenningen oppdaterte ikke
  listen før neste widgethendelse. Kjør appen på nytt etter vellykket lagring,
  bevar suksessmeldingen og vis åpnet godkjenning/eksport umiddelbart.
  Eksporttesten krever nå at lenken finnes rett etter godkjenning.
- Export 1: medium, patch – linjeskift LF siterer ikke et produktnavn med
  intern CR. Bytt til CRLF og test separat CR, komma, anførselstegn og LF.
- Export 2: medium, patch – produkt-ID kan begynne med formeltegn.
  Eksportkontrakten bevarer eksakt ID; veiled tekstimport med ID som tekst
  ved bruk av regneark. Ingen endring av rå identifikator.
- Export 3: medium, patch – tjenestetest dekker avvist token, men ikke at
  åpen UI fjerner eksportlenken. Test utløp og tilbakekalling med ny appkjøring
  og bekreft at planlagringen ikke åpnes og ingen CSV-lenke vises.
- Export 4: maybe-false, defer (mulig medium, ikke bekreftet) – faktisk
  nettlesernedlasting kan ikke bekreftes fordi browser host er utilgjengelig.
  Bytes/filnavn testes automatisk; manuell prøve må bekrefte nedlastet fil.
