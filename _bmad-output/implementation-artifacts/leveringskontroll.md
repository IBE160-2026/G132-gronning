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

## Siste oppfølging 14. desember

Senere samme dag bestilte brukeren én ML-kandidat. Lokal Ridge-regresjon
er lagt til som fjerde metode med samme evaluerings- og godkjenningsflyt.
Dette erstatter bare den tidligere utsettelsen av ML; historiske
v1-avgrensninger nedenfor er bevart. 49 tester bestod etter gjennomgangen,
ren installasjon er kontrollert, og en ML-plan ble faktisk godkjent,
gjenåpnet og eksportert med tolv korrekte CSV-rader. Se
[ML-kontrollen](../../.logs/vsalte/990-2026-12-14-ml-regresjon.md) og
[modellkontrakten](../../docs/ml-prognose.md). Faglærers godkjenning av
samlet prosjektomfang påstås fortsatt ikke.

- Forbedret veiledning og metodepresentasjon ligger på GitHub i commit
  `6e1c219bca466677289e6123728426f292984580`. Alle 43 tester bestod etter
  endringene på 46,790 sekunder.
- Ny faktisk Edge-prøve gjennomførte metodevalg, åpning av lagret grunnlag,
  begrunnet ukejustering, godkjenning, eksplisitt gjenåpning, CSV-nedlasting
  og utlogging. CSV-feltene i alle tolv rader stemte med lagret plan.
  Se [siste appkontroll](../../.logs/vsalte/991-2026-12-14-siste-appkontroll.md).
- Kontrastpar og langtekst er kontrollert med avgrensningene i
  [tilgjengelighetskontrollen](../../docs/tilgjengelighet.md). Full
  tastaturflyt og skjermleserprøve er fortsatt åpne punkter.
- Refleksjonsrapporten gjenstår. Studentens egne erfaringer er etterspurt.
  Opprinnelig godkjent omfang og senere bortvalg av ML må fortsatt avklares.

## Før appen regnes som ferdig

- [x] Tidligere faktisk nettleserprøve av godkjenning, gjenåpning, eksport,
  originaldatasett, innlogging/utlogging og smal visning i begge temaer loggført.
- [x] Brukeren bekrefter 13. desember at en annen person gjennomførte alle
  testoppgavene og at det gikk fint. Ingen detaljerte funn meldt.
- [x] Ny samlet automatisk sluttkontroll: 42 tester bestod 13. desember
  på 71,610 sekunder utenfor sandkassen. Første eskalerte kjøring hadde
  ett oppstartstidsavbrudd; de tre innloggingstestene og deretter hele
  samlingen bestod ved ny kjøring uten kodeendringer.
- [x] Ferdig funksjonalitet kartlagt mot avtalt v1 og de sju kriteriene
  i sensorveiledningen nedenfor. Opprinnelig godkjent proposal er ikke
  kontrollert som et separat dokument; godkjenning av redusert omfang påstås ikke.
- [x] Lokal helseadresse svarte `ok` 13. desember, `pip check` fant ingen
  ødelagte avhengigheter. README beskriver oppstart, demokonto og ingen
  nødvendige API-nøkler. Ingen ny installasjon på en annen maskin er prøvd.
- [x] Dokumentasjonsretting og ren installasjonsprøve inngår i sluttleveransen.
  Commit og synkronisering kontrolleres ved avsluttende Git-status.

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

## Kontroll mot sensorveiledning del 1, 13. desember

Kilde: brukerens lokale PDF «Sensorveiledning IBE160 - Del 1 applikasjon og
prosess.pdf», sju sider. Vektene nedenfor gjelder internt i del 1 (70 % av
samlet karakter). Veiledningen er et grunnlag for faglig skjønn, ikke en
garanti for karakter. Den dekker ikke rapportkravene for del 2.

| Kriterium | Vekt | Foreløpig kontroll og gjenstående arbeid |
|---|---|---|
| Prosess og KI-styring | 30 % | Historikk, specs og logger finnes. README bør gi en tydelig vei til konkrete beslutninger og rettelser av KI-forslag. Ikke framstill oppsummeringer som ordrette prompts. |
| Funksjonalitet og omfang | 20 % | Kjerneflytene er testet. Endringen fra bred MRP II-/KI-ambisjon til lokal v1 er dokumentert; må sammenholdes med godkjent proposal. |
| Kvalitetssikring og testing | 15 % | 42 tester bestod 13. desember, manuelle prøver og synkroniseringsfeil/retting er loggført. Ett tidligere oppstartstidsavbrudd er også oppgitt. |
| Design og brukeropplevelse | 10 % | Begge temaer og smal visning prøvd. Tastaturinnlogging og Enter på tekstpanelet prøvd 13. desember; godkjent plan har tekstalternativ. Full tastaturflyt, skjermleser og målt kontrast gjenstår. Se docs/tilgjengelighet.md. |
| Kodekvalitet og arkitektur | 10 % | Egen Friluft-arkitektur er dokumentert fra kildekoden og uavhengig kontrollert. technology.md er merket som ekstern historisk referanse. |
| README og kjørbarhet | 10 % | README har moduloversikt og lenker til prosess/arkitektur. Ren installasjon, oppstart og 42 tester bestod; se kontrollen nedenfor. |
| Ryddighet i repoet | 5 % | Lokale databaser, miljø og tmp/ er ignorert. Ingen slike artefakter er sporet. Avgrenset historikksøk etter vanlige nøkkelformater ga ingen treff; ingen fullstendig sikkerhetsrevisjon påstås. |

## Ren installasjonsprøve og dokumentasjonsretting

Gjennomført 13. desember 2026. Laget nytt Python-miljø uten systempakker,
installerte kun `requirements.txt` med pip og pakket ut committet kildekode
fra Git i en separat mappe uten eksisterende lokal database. Nye avhengigheter:
Python 3.14.7, Streamlit 1.68.0, pandas 3.1.2 og Altair 6.4.0.
`pip check` rapporterte ingen ødelagte avhengigheter. Alle 42 tester bestod
på 48,828 sekunder i den separate kopien. Streamlit startet på 127.0.0.1:8502
(egen port for å unngå den åpne appen), og helseadressen svarte `ok`.
Dette var ikke en ny visuell nettleserprøve eller test på en annen maskin.
Temp-/nettverkstilgang krevde kjøring utenfor sandkassen.

README har nå mappeoversikt, prosesslenker, konkrete eksempler på KI-styring
og kjente avgrensninger. Tolv lokale lenker ble kontrollert uten manglende
mål før lenken til denne kontrollen ble lagt til. Ny arkitektur beskriver
eksisterende kode, ikke en plan som påstås å ha vært skrevet før utvikling.
To uavhengige gjennomganger fant én presisering av avhengighetsdiagrammet;
den ble rettet. Arkitekturlint bestod uten funn.

Ingen appkode eller refleksjonsrapport er endret. Bevar faktisk historikk;
ikke konstruer tidligere prompts, samarbeid eller godkjenninger i etterkant.
