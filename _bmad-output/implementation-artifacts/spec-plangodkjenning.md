---
title: 'Sporbar godkjenning av en 12-ukersplan'
type: 'feature'
created: '2026-12-08'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
baseline_commit: '2f9d08314c71d9fcb16cae0d7664443698189ebf'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Planen beregnes bare som et midlertidig utkast. Planleggeren kan
ikke godkjenne et varig resultat eller dokumentere beslutningsgrunnlaget.

**Approach:** Vis et godkjenningsutkast for valgt produkt og alle tolv uker,
med hele enheter og valgfrie begrunnede ukejusteringer. En uttrykkelig
godkjenning lagrer et uforanderlig snapshot som kan åpnes etter omstart.
CSV-eksport bygges som neste leveranse fra det lagrede snapshotet.

## Boundaries & Constraints

**Beslutninger godkjent 8. desember 2026:** Avrund hver uke til nærmeste
heltall med 0,5 opp etter scenario og margin. Ukejusteringer angis som hele
enheter. Datasettet må lagres eksplisitt før godkjenning; automatisk lagring
av ulagret opplasting eller eksempeldata inngår ikke.

**Always:** Bevar eksisterende import, dataversjoner, prognoser, MAE og
scenarioberegninger. Beregn scenario og separat margin før ukejusteringer;
behold desimalene i grunnlaget og vis godkjente heltall separat. Vis alle
endelige mengder og begrunnelser før godkjenning. Endrede ukemengder krever
en ikke-tom begrunnelse; uendrede uker trenger ingen. Mengder må være
endelige, ikke-negative heltall. Avvis feil samlet uten delvis lagring.

Snapshotet skal inneholde UUID, dataversjons-ID, produkt-ID/navn, enhet
`units`, metode og dens faste parametere/beregningsversjon, prognosetidspunkt,
scenario, alle prosentsatser, de tolv ukedatoene, uavrundet prognose,
scenario/margin/plan, avrundingsregel, ukejusteringer og begrunnelser,
endelige mengder, godkjenner fra serversesjonen og UTC-godkjenningstidspunkt.
Kildeversjonen og dens rettelseskjede bevares i samme lokale database.

Kontroller serveridentiteten før lagring og gjenåpning. Godkjenner og
tidspunkt skal aldri hentes fra redigerbare klientfelt. Nye godkjenninger
får egne ID-er; eksisterende godkjenninger kan verken redigeres eller
overskrives gjennom appen. SQLite-tabellen opprettes additivt; eksisterende
datasett endres ikke. Vis databasefeil forståelig uten suksessmelding.

**Never:** Ingen KI, nye roller, masseplan for flere produkter, sletting,
redigering av godkjente planer, produksjonssetting eller endring av
eksisterende beregningsregler. Ingen offentlig mediaadresse for plandata.
CSV-eksport følger etter at godkjenning er implementert og kontrollert.

## I/O & Edge-Case Matrix

| Tilstand / handling | Forventet resultat |
|---|---|
| Gyldig utkast og godkjenning | Tolv uker lagres med grunnlag og validert identitet. |
| Endret ukemengde uten begrunnelse | Tydelig feil; ingen plan lagres. |
| Negativ, desimal eller ikke-endelig overstyring | Avvis uten delvis lagring. |
| Produkt/metode/scenario/prosent/dataversjon endres | Vis nytt utkast; gamle justeringer kan ikke følge med skjult. |
| Anonym, falsk eller utløpt sesjon | Ingen godkjenning eller lesing av godkjente planer. |
| Gjenåpning etter omstart og ny innlogging | Identiske lagrede mengder og metadata. |
| Ny godkjenning etter endrede valg | Ny ID; tidligere plan og datagrunnlag er uendret. |
| Historikk er for kort eller import ugyldig | Ingen godkjenningsknapp for et ugyldig utkast. |

</frozen-after-approval>

## Code Map

- `app.py`: behold returverdien fra `require_planner`; bygg godkjenningsfelt
  fra gjeldende kilde, produkt, metode og scenario etter 12-ukerstabellen.
  Gjenåpning vises uavhengig av gjeldende utkast og kort historikk.
- `auth_ui.py`: eksisterende port stanser dataaksess og tømmer sesjon ved
  utlogging. `auth.service.validate` og `load_account` gir ny operasjonskontroll.
- `storage.py`: `DatasetStore.get/connect` og forelderlenker gir kildeversjon
  og SQLite-transaksjoner. Rene lagringsbiblioteker har ingen HTTP-endepunkter.
- `forecasting.py`, `scenarios.py`: gjenbruk `forecast`, metodeparametere og
  `calculate_scenarios`; endre ikke resultatene eller MAE.
- `tests/test_storage.py`, `tests/test_auth_view.py`, `tests/auth_helpers.py`:
  isolert database, ekte AppTest-innlogging og avvisning før dataaksess.

## Tasks & Acceptance

**Execution:**
- [x] `plans.py`: valider og bygg snapshot på serveren fra lagret kilde;
  beregn alle tolv uker, avrunding, begrunnede overstyringer og metadata.
- [x] `plan_storage.py`: additiv SQLite-tabell med kilde-FK, innsetting,
  liste og gjenåpning; ingen oppdaterings- eller slettefunksjon.
- [x] `plan_ui.py`, `app.py`: synlig forhåndsvisning, ukejusteringer,
  bekreftelse, godkjenning og gjenåpning; isoler utkasttilstand ved nye valg.
- [x] `tests/test_plans.py`: håndregnede scenario-/avrundingseksempler,
  feiltilfeller, atomisitet, rettet kilde og uforanderlighet etter omstart.
- [x] `tests/test_plan_view.py`, `tests/test_auth_view.py`: komplett innlogget
  godkjenningsflyt, utkastbytte og blokkering av uautoriserte operasjoner.
- [x] `README.md`, `ENDRINGSLOGG.md`, statusdokumenter: forklar godkjenning,
  avrunding, kildeversjoner og gjenværende eksport/nettleserprøve.

**Acceptance Criteria:**
- Given en godkjent plan, when utkastvalg eller salgsdata endres, then beholder
  den godkjente planen sine opprinnelige verdier og sporbare kilde.
- Given en lokal database med datasett, when planfunksjonen tas i bruk, then
  kan eksisterende datasett og rettelser fortsatt åpnes uendret.
- Given en lagret godkjenning, when neste eksportleveranse leser den, then
  finnes alle tolv eksakte heltallsmengder og nødvendig sporbarhet uten ny prognose.

## Implementation Notes

Arbeidet er additivt og bruker isolerte testdatabaser. Ingen eksisterende
brukerdata migreres manuelt eller godkjennes under utviklingsarbeidet.
Eksisterende ucommittede loggendringer bevares etter brukerens godkjenning.

Samlet kontroll 8. desember 2026: 36 tester bestod på 36,984 sekunder.
Matrisen dekkes av test_plans, test_plan_view og eksisterende import-/tilgangstester.
Godkjente mengder og metadata gjenåpnes identisk etter ny innlogging og
ny butikk-instans; tidligere kildeversjoner er uendret. Visuell kontroll gjenstår.

## Spec Change Log

Sluttkontroll etter review-rettelser: 39 tester bestod på 42,062 sekunder.
Alle patch-funn er rettet og kontrollert; `git diff --check` bestod.
Ny nettleserprøve 8. desember bekreftet fortsatt utilgjengelig browser host;
visuell kontroll og faktisk filnedlasting er ikke bekreftet.

## Review Triage Log

- Blind 1: low, patch – ugyldig forhåndsvisning endrer mengde, men lar
  ukejusteringen stå på null. Beregn delta også når begrunnelse mangler.
- Blind 2: low, avvist – tjenesten tillater større heltall enn widgeten,
  men appens beregnede maksimum er godt under widgetgrensen og widgeten
  begrenser egne inndata. En ny domenebegrensning/valideringsflate for
  hypotetiske direkte bibliotekskall er ikke nødvendig i vanlig lokal bruk.
- Blind 3: low, avvist – listen leser hele snapshot for hver kjøring.
  Lokal studentprototype har begrenset historikk; paginering og ny metadata-API
  er mer kompleksitet enn funnets praktiske konsekvens tilsier.
- Blind 4: false – godkjenning etter lagring krever et nytt uttrykkelig
  knappetrykk og uendret bekreftet utkast; endrede verdier nullstiller
  bekreftelsen. At boksen fortsatt er krysset av, gir ikke automatisk lagring.
- Blind 5: medium, patch – testen har revoked i navnet, men mangler direkte
  avvisning av tilbakekalt token for godkjenning, liste og gjenåpning.
- Blind 6: medium, patch – ny kontroll rett før innsetting er implementert,
  men mangler regresjonstest for tilbakekalling under beregningen.
- Blind 7: false – loggen beskriver den tidligere planleggingsøkten og
  pushen, ikke nåværende implementeringsstatus. Historikken beholdes;
  ny sluttstatus legges til når denne leveransen avsluttes.
- Blind 8: low, patch – prosjektplanens neste steg har reelt ødelagte
  norske tegn. Rett tegnene uten å endre innholdet.
- Edge: ingen funn.
- Verification 1: medium, patch – eksisterende UI-tester bekrefter ikke
  hele kjeden med andre høy-/lavprosenter enn standard. Legg til test av
  forhåndsvisning og alle tolv lagrede mengder ved ikke-standard prosenter.

## Verification

- `.venv/Scripts/python.exe -m unittest discover -s tests -v`: alle tester bestått.
- `git diff --check`: ingen whitespace-feil.
- Nettleser: prøv godkjenning, gjenåpning, smal skjerm og lyst/mørkt tema.
  Hvis verktøyet er blokkert, dokumenter det uten å påstå visuell verifikasjon.
