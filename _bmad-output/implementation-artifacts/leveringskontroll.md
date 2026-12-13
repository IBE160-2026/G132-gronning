# Leveringskontroll

Mål: ferdig app 14. desember 2026 og levering 15. desember 2026.

## Krav oppgitt av faglærer

Gjengitt fra meldingen brukeren delte 13. desember:

- Gruppeinnlevering. Kodebasen teller 70 %, refleksjonsrapporten 30 %.
- Koden skal ligge på GitHub. Faglærer lager tag av repoet 15. desember;
  gruppen trenger ikke opprette tag eller laste opp kode til WISEflow.
- Refleksjonsrapporten leveres som Markdown (`.md`) i WISEflow 15. desember.
- Publisert nettside er ikke nødvendig og gir ingen fordel.
- API-nøkler skal ikke lastes opp; nødvendige nøkler skal dokumenteres.
  Denne appen kjører lokalt uten API-nøkler, slik README beskriver.
- Appen skal fungere etter kriteriene fra PRD-en. Hele den opprinnelige
  kriterielisten er ikke vedlagt meldingen; sluttkontroll må skille mellom
  prosjektets avtalte v1-omfang og eventuelle øvrige fagkrav.
- Refleksjonsrapporten skal være personlig og skrevet med studentenes egne ord.

Eksakt fristklokkeslett og eventuell lengdegrense er ikke oppgitt.

## Før appen regnes som ferdig

- [x] Tidligere faktisk nettleserprøve av godkjenning, gjenåpning, eksport,
  originaldatasett, innlogging/utlogging og smal visning i begge temaer loggført.
- [x] Brukeren bekrefter 13. desember at en annen person gjennomførte alle
  testoppgavene og at det gikk fint. Ingen detaljerte funn meldt.
- [x] Ny samlet automatisk sluttkontroll: 42 tester bestod 13. desember
  på 71,610 sekunder utenfor sandkassen. Første eskalerte kjøring hadde
  ett oppstartstidsavbrudd; de tre innloggingstestene og deretter hele
  samlingen bestod ved ny kjøring uten kodeendringer.
- [ ] Sammenhold ferdig funksjonalitet med avtalte v1-krav og oppgitte fagkrav.
- [x] Lokal helseadresse svarte `ok` 13. desember, `pip check` fant ingen
  ødelagte avhengigheter. README beskriver oppstart, demokonto og ingen
  nødvendige API-nøkler. Ingen ny installasjon på en annen maskin er prøvd.
- [ ] Commit og push av sluttendringene; kontroller synkronisert Git-status.

## Refleksjonsrapport etter ferdig app

Studenten beskriver med egne ord hva hen lærte, konkrete valg og problemer,
hvordan KI ble brukt og kontrollert, og hva hen ville gjort annerledes.
Git-historikk og testlogger kan underbygge hendelser, men dokumenterer ikke
personlige erfaringer. Vi må innhente disse før vi utformer rapportteksten.

- [ ] Samle studentens egne erfaringer og eventuelle rapportkrav.
- [ ] Skriv og kontroller rapporten som `.md`.
- [ ] Studenten leser og godkjenner at teksten uttrykker egne erfaringer.
- [ ] Last opp korrekt `.md` i WISEflow og kontroller innleveringskvitteringen.

## Sporbarhet til avtalt v1

Prosjektets avtalte omfang står i product brief og addendum under
`_bmad-output/planning-artifacts/briefs/brief-ai-mrp-ii-2026-09-22/`.
Dette er ikke en bekreftelse på faglærers godkjenning av endret omfang.

| Avtalt funksjon | Kontrollgrunnlag |
|---|---|
| Fem produkter, 104 uker, CSV-validering | `tests/test_sales_data.py`, `tests/test_sales_view.py`, syntetiske data |
| MA(4), glatting alfa 0,3, sesongnaiv og MAE | `tests/test_forecasting.py`, `tests/test_scenarios.py` |
| Scenario og separat margin | `tests/test_scenarios.py`, faktisk visningsprøve loggført |
| Bevare original og begrunnede rettelser | `tests/test_storage.py`, faktisk nedlasting sammenlignet byte for byte |
| Uforanderlig godkjenning og tolv eksakte eksportmengder | `tests/test_plans.py`, `tests/test_plan_view.py`, `tests/test_plan_export.py`, faktisk nettleserprøve |
| Innlogging og serverkontroll av tilgang | `tests/test_auth.py`, `tests/test_auth_view.py`, utlogging og InPrivate-prøve |
| Lokal kjøring uten API-nøkler | README og `requirements.txt` |

Avgrensninger som må beskrives ærlig: syntetiske data, lokal demoinnlogging,
ingen KI-funksjonalitet i appens v1, ingen produksjonsklar offentlig tjeneste
og ingen garanti for prognosekvalitet på reelle bedriftsdata.
