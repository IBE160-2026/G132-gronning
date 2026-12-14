# Fra krav og KI-styring til levert app

Sammenstilt 13. desember 2026 fra eksisterende Git-historikk, spesifikasjoner
og logger. Dette er en etterfølgende leserveiledning til bevisene, ikke en
ny historikk eller en samling ordrette prompts. Ingen karakter påstås.

Oppfølging 14. desember: Brukeren bestilte én lokal ML-kandidat etter
sluttkontrollen av den klassiske v1-appen. Ridge-regresjon er nå fjerde
metode med samme evaluering og planflyt. Se
[ML-spesifikasjonen](../_bmad-output/implementation-artifacts/spec-ml-regresjon.md).
Novemberbeslutningen om v1 uten ML bevares som historikk. Tillegget er
ikke dokumentasjon på faglærers godkjenning av hele prosjektomfanget.

## Konkrete iterasjoner

| Styring eller kontroll | Endring og resultat | Spor i repoet |
|---|---|---|
| Faglærer støttet modul 4.1-avgrensningen, men anbefalte enklere roller/input og avklaring av datasettet | Syntetiske data og én planlegger ble fastsatt; kundeordre og andre input ble utsatt | [Tilbakemelding](../_bmad-output/planning-artifacts/briefs/brief-ai-mrp-ii-2026-09-22/forecaster%20demand/tilbakemelding-product-brief.md), [commit](https://github.com/IBE160-2026/G132-gronning/commit/e403e668045c8e71e82fa976fb9ecbf88b1c3449) |
| Brukeren valgte SCM200-metoder og utsatte regresjon | MA(4), glatting alfa 0,3 og sesongnaiv ble implementert. Håndregning og tidslekkasje kontrolleres | [Spec](../_bmad-output/implementation-artifacts/spec-scm200-prognoser.md), [kode](../forecasting.py), [tester](../tests/test_forecasting.py), [commit](https://github.com/IBE160-2026/G132-gronning/commit/5971ea29805a654f09c358f37ca9dfa6d80644e9) |
| Brukeren avgrenset appen til ingen KI-funksjonalitet i v1 | Brief og addendum ble samordnet. KI-assistert utvikling skilles fra KI i produktet | [Beslutningslogg](../.logs/vsalte/997-2026-11-14-12-52-53-v1-uten-ki.md), [commit](https://github.com/IBE160-2026/G132-gronning/commit/8229fb95cf86fad7623ec9a5d5835aa6323bb65f) |
| Samlet arbeidsflate ble gjennomgått før implementering | Produkt/metodevalg, graf, scenariofelt og detaljer ble ordnet i en felles flyt | [Design](../outputs/designforslag/designgjennomgang.md), [spec](../_bmad-output/implementation-artifacts/spec-samlet-arbeidsflate.md), [commit](https://github.com/IBE160-2026/G132-gronning/commit/aaf13d8611cd6f14a38d6ef326403ae7e4641f9d) |
| Godkjenning krevde avklaring av avrunding og kilde | 0,5 opp og eksplisitt lagret dataversjon ble fastsatt før implementering | [Spec](../_bmad-output/implementation-artifacts/spec-plangodkjenning.md), [planlegging](https://github.com/IBE160-2026/G132-gronning/commit/82509a566101131f6400449ffb1bb2b3ad927bbe), [implementering](https://github.com/IBE160-2026/G132-gronning/commit/491caf82cd3c128310e459922397bcbd458ef6a2) |
| Faktisk nettleserbruk avslørte gamle planverdier etter scenariobytte selv om automatiserte tester hadde bestått | Eksplisitte klientverdier og nullstilling av fingeravtrykk ble rettet; regresjonstest lagt til | [Feilbeskrivelse](../_bmad-output/implementation-artifacts/spec-nullstill-planfelt.md), [kode](../plan_ui.py), [tester](../tests/test_plan_view.py), [retting](https://github.com/IBE160-2026/G132-gronning/commit/0d84cb904a8f899ea46632d8a6fa4e633ea52b2d) |
| En fungerende eksportlenke ble ikke regnet som nok testbevis | Originaldatasettet ble faktisk lastet ned i Edge og sammenlignet byte for byte med SQLite-originalen | [Prøvelogg](../.logs/vsalte/995-2026-12-08-plangodkjenning.md), [commit](https://github.com/IBE160-2026/G132-gronning/commit/82e3da6d9442653aec74443448fabc4695c6920e) |
| Sluttkontroll prøvde oppskriften med nye pakker | Nytt miljø og separat Git-kopi: 42 tester bestod, avhengigheter og serverhelse kontrollert | [Kontroll](../_bmad-output/implementation-artifacts/leveringskontroll.md), [commit](https://github.com/IBE160-2026/G132-gronning/commit/160148d6cc06ec83bc10b0b19c6871f4e3c6257f) |

Tabellen dokumenterer konkrete beslutninger og korrigeringer i KI-assistert
arbeid. Den viser ikke at hvert opprinnelig KI-svar er bevart. Brukerutsagn
i logger er oppsummeringer med mindre kilden uttrykkelig sier noe annet.

## Omfang: tidlig ambisjon og faktisk leveranse

Ingen separat godkjent proposal-fil er funnet i repoet. Tabellen bruker
[første brief i Git](https://github.com/IBE160-2026/G132-gronning/commit/4e454462d0ef3534e9828e49f641701500a70f62),
faglærertilbakemeldingen og den senere produktbriefen som kilder. Den
erstatter ikke sammenligning med det dokumentet faglærer faktisk godkjente.

| Område | Levert v1 og begrunnet avgrensning | Kontrollgrunnlag |
|---|---|---|
| MRP II som langsiktig visjon | Første brief avgrenset allerede MVP til modul 4.1. Produksjon, kapasitet, innkjøp og økonomi er fortsatt framtidig omfang; dette var ikke en senere reduksjon av MVP | [Gjeldende brief](../_bmad-output/planning-artifacts/briefs/brief-ai-mrp-ii-2026-09-22/forecaster%20demand/brief.md) og første brief lenket ovenfor |
| Salgshistorikk og kundeordre | Ukentlig salgshistorikk via CSV; kundeordre og kampanjeintegrasjon er utsatt for å unngå uavklarte regler og dobbelttelling | [Addendum](../_bmad-output/planning-artifacts/briefs/brief-ai-mrp-ii-2026-09-22/addendum.md), [importtester](../tests/test_sales_data.py) |
| ML-/KI-prognose | Klassiske metoder var avgrensningen i november. Brukeren bestilte lokal Ridge-regresjon som fjerde metode 14. desember, etter at faglærer tidligere hadde anbefalt en ML-kandidat. Ingen automatisk tuning eller språkmodell | Historisk beslutningslogg ovenfor og ML-spesifikasjonen lenket i oppfølgingen |
| Flere roller og ekstern drift | Én lokal planleggerrolle, lokal SQLite og offentlig demokonto. Ingen produksjonspublisering | [Arkitektur](../_bmad-output/planning-artifacts/architecture/architecture-G132-gronning-2026-12-13/ARCHITECTURE-SPINE.md), [tilgangstester](../tests/test_auth_view.py) |
| Godkjenning og eksport | Implementert med lagret kilde, uforanderlig snapshot, begrunnede justeringer og tolv eksakte eksportmengder | [Plantester](../tests/test_plans.py), [eksporttester](../tests/test_plan_export.py), prøvelogg |

## Hva testbevisene faktisk sier

- Beregningstester kontrollerer formler og håndregnede eksempler, ikke
  prognosekvalitet for reelle bedrifter. Datasettet er syntetisk.
- AppTest kontrollerer UI-tilstand og serversamspill. Nettleserfeilen med
  gamle planfelt viste at dette ikke erstatter faktisk klientprøving.
- Manuelle nettleserprøver dokumenterer nedlasting, gjenåpning, utlogging,
  separat økt, temaer og smal visning; se datoene i loggen.
- [Brukertesten](../_bmad-output/implementation-artifacts/brukertest.md) og
  [leveringsloggen](../.logs/vsalte/994-2026-12-13-leveringskontroll.md)
  registrerer brukerens rapport 13. desember om at en annen person fullførte oppgavene
  og at det gikk fint. Initialer, eksakt testdato, hjelp og detaljerte
  observasjoner er ikke oppgitt. Ingen slike opplysninger er konstruert.
- Ny arkitekturbeskrivelse og dette beviskartet er skrevet etter
  implementering. Tidspunktet skjules ikke.

## Supplerende tilbakemelding fra testpersonen

For å styrke brukertestbeviset kan testpersonen fortsatt svare på:
Hva var vanskeligst å finne? Trengte du hjelp? Hva ville du endret først?
Før bare inn faktiske svar i [brukertesten](../_bmad-output/implementation-artifacts/brukertest.md).
Manglende svar er et dokumentasjonsgap, ikke et bestått tilgjengelighetsresultat.
