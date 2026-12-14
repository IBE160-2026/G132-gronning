# Gruppe G132

Gruppeprosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

Repoet inneholder gruppens applikasjon og dokumentasjon av utvikling, testing og kvalitetssikring med KI.

Friluft er en lokal prototype for en etterspørselsplanlegger som vil gå fra
ukentlig salgshistorikk til en godkjent tolvukersplan. Appen er utviklet med
KI-assistanse. Appen sammenligner tre klassiske prognosemetoder med én
lokalt trent ML-modell (Ridge-regresjon). Ingen ekstern KI-tjeneste eller
API-nøkkel kreves.

Se [endringsoversikten](ENDRINGSLOGG.md) for historikk fra prosjektstart,
commit-lenker, berørte filer og hjelp til å finne endringer ved feil.

## Finn fram som sensor

Start gjerne med [beviskartet fra beslutninger til kode og tester](docs/prosess-og-kravbevis.md).
Det viser konkrete iterasjoner og omfangsendringer, og skiller dokumenterte
fakta fra manglende proposal-godkjenning og sparsomme brukertestopplysninger.
Se også [avgrenset tilgjengelighetskontroll](docs/tilgjengelighet.md) for
utførte tastaturprøver, tekstalternativet og hva som ennå ikke er testet.

| Hva du vil kontrollere | Start her |
|---|---|
| Avtalt omfang og avgrensninger | [Produktbrief](_bmad-output/planning-artifacts/briefs/brief-ai-mrp-ii-2026-09-22/forecaster%20demand/brief.md) og [beregningsregler](_bmad-output/planning-artifacts/briefs/brief-ai-mrp-ii-2026-09-22/addendum.md) |
| Faktisk arkitektur og modulansvar | [Friluft-arkitekturen](_bmad-output/planning-artifacts/architecture/architecture-G132-gronning-2026-12-13/ARCHITECTURE-SPINE.md) |
| Designvalg | [Designgjennomgang](outputs/designforslag/designgjennomgang.md) |
| Konkrete utviklings- og testbevis | [Godkjenning, eksport og nettleserprøver](.logs/vsalte/995-2026-12-08-plangodkjenning.md) og [sluttkontroll 13. desember](.logs/vsalte/994-2026-12-13-leveringskontroll.md) |
| Brukertest og resterende leveringsarbeid | [Brukertest](_bmad-output/implementation-artifacts/brukertest.md) og [leveringskontroll](_bmad-output/implementation-artifacts/leveringskontroll.md) |

Prosessloggene er oppsummeringer av arbeidet, ikke fullstendige ordrette
KI-samtaler. Konkrete eksempler på styring og korrigering av KI-assistert arbeid:

- [Avgrensning av v1 uten KI i appen](.logs/vsalte/997-2026-11-14-12-52-53-v1-uten-ki.md):
  brukerens daværende beslutning avgrenset den opprinnelige MRP II-/KI-ambisjonen.
  Brukeren bestilte et avgrenset ML-tillegg 14. desember; se
  [spesifikasjonen](_bmad-output/implementation-artifacts/spec-ml-regresjon.md).
  Dette påstår ikke faglærers godkjenning av endringen.
- [Godkjenningsspesifikasjonen](_bmad-output/implementation-artifacts/spec-plangodkjenning.md)
  fastsatte eksplisitt lagret kilde og avrunding før implementering;
  implementasjonen kom i commit `491caf8`.
- [Feilen med gamle planfelt](_bmad-output/implementation-artifacts/spec-nullstill-planfelt.md)
  ble funnet i faktisk nettleserbruk etter automatiserte kontroller.
  Commit `0d84cb9` rettet synkronisering av klientverdier og la til regresjonskontroll.
  Hendelsen viser hvorfor automatiserte tester og manuell prøving ble kombinert.

## Mappe- og moduloversikt

| Fil eller mappe | Ansvar |
|---|---|
| `app.py` | Streamlit-arbeidsflate, produktvalg, import og koordinering |
| `sales_data.py`, `forecasting.py`, `scenarios.py` | Validering, prognoser, MAE, scenario og margin |
| `auth.py`, `auth_ui.py` | Lokal konto, serversesjon, innloggingsskjerm og CSV-lenker |
| `storage.py` | Originaldata og uforanderlige rettelsesversjoner i SQLite |
| `plans.py`, `plan_storage.py`, `plan_ui.py`, `plan_export.py` | Godkjenningsregler, snapshot, UI og eksport |
| `data/synthetic/` | Medfølgende testdata, produktkatalog og generator |
| `tests/` | Beregnings-, lagrings-, tilgangs- og automatiserte UI-tester |
| `_bmad-output/`, `.logs/`, `outputs/` | Krav, spesifikasjoner, prosessbevis og design |
| `data/local/`, `.venv/`, `tmp/` | Lokal database, miljø og arbeidsfiler; ignoreres av Git |

`technology.md` under arkitekturmappen er en tydelig merket ekstern
historisk referanse til et annet prosjekt. Den er ikke Frilufts arkitektur.

## Medlemmer

- Vilde Gronning

## Kjør appen lokalt

Åpne PowerShell i prosjektmappen. Python 3.11 eller nyere er nødvendig.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Åpne adressen som vises i terminalen, vanligvis http://localhost:8501.
Stopp serveren med `Ctrl+C`. Ved neste oppstart trenger du bare den siste kommandoen.

Ren installasjon ble prøvd 13. desember 2026 med Python 3.14.7 på Windows,
Streamlit 1.68.0, pandas 3.1.2 og Altair 6.4.0, installert med kommandoen
ovenfor i et nytt miljø. En separat kopi fra Git startet uten eksisterende
database, helseadressen svarte `ok`, og alle 42 tester bestod på 48,828
sekunder. Dette er en kontroll på samme maskin, ikke en prøve på alle
Python-versjoner eller operativsystemer. Se også
[leveringskontrollen](_bmad-output/implementation-artifacts/leveringskontroll.md).

ML-tillegget ble installert fra `requirements.txt` i et nytt miljø
14. desember: Python 3.14.7, Streamlit 1.68.0, pandas 3.1.2, Altair 6.4.0,
scikit-learn 1.10.0 og SciPy 1.18.1. Separat kildekopi uten eksisterende
database bestod 48 tester på 54,004 sekunder før siste gjennomgang.
De fem ML-testene bestod også etter cacheendringen i samme miljø.
Utviklingsmiljøet bestod den endelige samlingen på 49 tester.
`pip check` bestod i begge miljøer. Andre Python-versjoner er ikke prøvd;
pip kan velge en eldre kompatibel scikit-learn innenfor intervallet på
Python 3.11. Start serveren på nytt etter kode-/pakkeoppdatering.

Appen viser en produktvelger, salgsgraf, tabell og total solgt mengde for fem
friluftsprodukter over 104 uker. Du kan også laste opp egen CSV og sammenligne
fire prognosemetoder med historisk MAE. Eksempeldataene i `data/synthetic/` er konstruerte
øvingsdata, ikke faktisk salgshistorikk fra en bedrift.

Arbeidsflaten samler produkt- og metodevalg øverst. Hovedgrafen viser siste
24 historikkuker, valgt prognose, lav–høy scenario uten margin og plan med
margin for de neste 12 ukene. Juster scenario og prosenter ved siden av grafen;
tabellen viser alle 12 planuker. «Vurder metode før du godkjenner» viser
gjennomsnittlig MAE fra de to like lange utviklingsvinduene (uke 69–80 og
81–92), med forklaring og resultat for valgt metode. Du velger metoden selv.
Holdout-MAE for valgt produkt finnes separat under «Sluttkontroll – separat
holdout (uke 93–104)». Kort historikk gir forklaring når
prognoser eller evaluering ikke kan beregnes.

«Datagrunnlag og import» samler opplasting, lagring og rettelser. Aktiv
datakilde og importfeil vises utenfor det sammenfoldede feltet.
Veiledningen øverst viser rekkefølgen fra datagrunnlag til eksport. Status
forklarer om aktivt datagrunnlag er lagret før godkjenning. Et åpnet
godkjent snapshot merkes som separat fra utkastet; eksporten gjelder dette
snapshotet, selv om du senere endrer utkastet.
«Alle beregninger og testvinduer» viser alle fire prognoser, formler og feil
bak MAE; «Hele salgshistorikken» viser alle uker og salgssummen.
Total planlagt mengde og planrader vises med én desimal; beregningene bruker
uavrundede verdier, så summen av avrundede rader kan avvike fra vist total.
Appen bruker Streamlits tema, som velges under menyen øverst til høyre →
Theme (System, Light eller Dark). Kolonnene stables på smal skjerm.

CSV-opplasting krever UTF-8, komma og kolonnene i denne rekkefølgen:
`product_id,week_start,quantity_sold,unit`. Dato er mandag i format
`YYYY-MM-DD` mellom 1900 og 2100, mengde et heltall fra 0 til 1000000000,
og enhet `units`. Duplikater og manglende uker mellom første og siste registrering
per produkt avvises. Manglende verdi er forskjellig fra nullsalg.
Uvanlig høye verdier gir varsel uten automatisk endring. Rett feil i originalfilen
og last opp på nytt. Ingen automatisk retting utføres.

## Godkjenning av en tolvukersplan

Lagre datasettet eksplisitt, åpne den lagrede versjonen og fjern eventuell
opplasting før godkjenning. Under «Godkjenn planen» vises alle tolv uker med
uavrundet prognose, scenario, separat margin, avrundet mengde, ukejustering,
begrunnelse og endelig heltallsmengde. Hver uke avrundes til nærmeste heltall
etter scenario og margin, med 0,5 opp. Mengdene må være ikke-negative heltall.
Endret mengde krever en begrunnelse; uendrede uker trenger ingen.

Kontroller tabellen, kryss av bekreftelsen og trykk «Godkjenn og lagre planen».
Endring av ukemengde eller begrunnelse krever ny bekreftelse. Nye produkt-,
metode-, scenario-, prosent- eller kildevalg nullstiller justeringene.
Feil avvises samlet uten delvis lagring.

«Godkjente planer» åpner lagrede snapshot uavhengig av gjeldende utkast,
også etter omstart og ny innlogging. Hver godkjenning får egen UUID og lagrer
dataversjon, produkt, metodeparametere og beregningsversjon, prognosetidspunkt,
prosenter, avrundingsregel, tolv eksakte mengder og begrunnelser samt godkjenner
fra serversesjonen og godkjenningstidspunkt i UTC. Planer kan ikke redigeres
eller overskrives i appen. Kildeversjonen og dens rettelseskjede beholdes i
samme lokale database. Den nye SQLite-tabellen endrer ikke eksisterende datasett.

Under «Les ukemengder og begrunnelser som tekst» vises samme godkjente plan
som vanlig tekst. Her kan alle tolv mengder og hele begrunnelsene leses
uten å bruke datarutenettet eller utvide avkortede tabellceller.

Åpne en godkjent plan og trykk «Last ned godkjent plan (CSV)». Filen inneholder
de tolv lagrede heltallsmengdene; gjeldende utkast påvirker ikke eksporten.
CSV bruker UTF-8, komma og feltene `plan_id,dataset_id,product_id,week_start,unit,scenario,approved_quantity`.
Dato er `YYYY-MM-DD`, enhet er `units` og mengde er et heltall. Plan-ID og
dataversjon knytter eksporten til godkjenningen og dens beregningsgrunnlag.
Dette er planeksport, ikke salgshistorikk til CSV-importfeltet.
Ved åpning i regneark bruker du tekst/CSV-import og setter `product_id`
til tekst, slik at identifikatorer bevares som tekst fremfor å tolkes som formler.

Manuell prøve i Edge er dokumentert 8.–10. desember 2026: godkjenning,
gjenåpning etter serveromstart, faktisk plan-CSV-nedlasting, utlogging og
innloggingskrav i separat InPrivate-økt. Visningen er kontrollert i lyst og
mørkt tema ved omtrent 530 pikslers vindusbredde. Alle tolv planuker og
tabellkolonner nås ved vertikal og horisontal rulling inne i tabellen.
Lange begrunnelser forkortes i cellene. Brukeren bekrefter 13. desember at
en annen person gjennomførte alle testoppgavene og at det gikk fint;
detaljerte observasjoner og eventuell hjelp er ikke registrert.
Se sesjonsloggen i `.logs/vsalte/995-2026-12-08-plangodkjenning.md`.

## Lagring av dataversjoner

Åpne «Lagre, åpne og rette datasett» og trykk «Lagre datasettet» for å lagre
gyldig CSV eller eksempeldata. Originalfilen bevares byte for byte med UUID og
tidspunkt. Velg en lagret versjon og «Åpne valgt versjon» for å bruke den igjen,
også etter at appen er startet på nytt. Opplastet fil har forrang til den fjernes.
«Vis eksempeldata» går tilbake til demo når opplastingen er fjernet.

På en lagret versjon kan du velge produkt og uke, angi ny heltallsmengde og
begrunnelse, og lagre rettelsen som en ny versjon. Historikken viser forelder,
gammel/ny mengde, begrunnelse og tidspunkt i UTC. Tidligere versjoner og originalen
overskrives ikke av appen. Originalen kan åpnes og lastes ned fra versjonslisten.
Feil i CSV-struktur eller manglende uker må fortsatt rettes før import.

Databasen ligger i `data/local/datasets.sqlite3` og er ignorert av Git. For en
annen lokal plassering kan `FORECAST_DB_PATH` settes før oppstart. Ta sikkerhetskopi
av databasefilen når appen er stoppet. Filer synkroniseres ikke gjennom GitHub.
Dette er en lokal demonstrasjon med innlogging, ikke en ferdig løsning for offentlig
publisering med sensitive data. Godkjente planer lagres i samme database.

## Prognoser og faglig grunnlag

[SCM200 våren 2026](https://www.himolde.no/studier/emner/log/2026/var/scm200.html)
nevner glidende gjennomsnitt, eksponensiell glatting og vurdering gjennom måltall.
Appen bruker glidende gjennomsnitt over fire uker og enkel glatting med alfa 0,3,
initialisert med første observasjon. Flerstegsprognosene er flate. Sesongnaiv
referanse gjentar siste 52-ukerssyklus. Dette er de tre klassiske metodene.
Parametere og MAE er prosjektvalg, ikke bekreftede krav fra pensumboken.
Se [metodereferansen](https://otexts.com/fpp3/exponential-smoothing.html).

Den fjerde metoden, **Ridge-regresjon (ML)**, trener en lokal modell per
produkt. Den lærer fra fire foregående salgstall samt sin/cos av posisjonen
i en 52-ukerssyklus regnet fra første historikkuke. Egenskapene
standardiseres med StandardScaler, og Ridge bruker fast alfa 1, intercept
og SVD-løser. Modellen trenes på historikken før prognosestart, og beregner
tolv uker rekursivt med egne prognoser som nye lagverdier. Negative
prognoser settes til null før neste steg. Ingen hyperparametere tunes.
Se [Ridge](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html)
og [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html).
Se [modellkontrakt, resultater og begrensninger](docs/ml-prognose.md).

Minst 52 uker trengs for fireveis sammenligning, og 104 for evaluering.
Ved 52 uker får ML-modellen 48 treningsrader; ved 104 får den 100.
Trening avsluttes ved uke 68, 80 og 92 med påfølgende 12-ukers testvinduer.
Holdout 93–104 vises separat. Ingen automatisk tuning eller metodevalg.
For lengre historikk beholdes disse testvinduene, mens fremtidsprognosen bruker
hele historikken. MAE måles per produkt i stykk uten heltallsavrunding.
Ingen av metodene garanterer gode resultater på reelle sesongdata.
Skaler og ML-modell tilpasses på nytt bare på treningsdelen i hvert
evalueringsvindu. Faktisk salg fra testvinduene brukes bare til å beregne
feil, aldri som lagverdier eller treningsdata for det samme vinduet.
ML trenger ikke å slå de klassiske metodene. Holdout-resultater har allerede
vært vist under utviklingen; det sene ML-tillegget er ikke en ny blind,
ekstern validering. Nye ML-godkjenninger lagrer modellinnstillinger,
treningsantall og scikit-learn-versjon i snapshotet; gamle godkjenninger
beholdes, og CSV-eksport trener aldri modellen på nytt.

## Scenarioer

Velg prognosemetode øverst i arbeidsflaten og scenario under «Juster planen». Normal bruker
punktprognosen; høy og lav starter på henholdsvis +10 % og −10 %.
Lavjustering kan være 0–100 %, høyjustering og margin 0–1000 %.
Velg et scenario og legg eventuelt til en separat margin (standard 0 %).
Eksempel: prognose 100, høy +20 % og margin +10 % gir 120 + 12 = 132.
Graf og tabell viser antakelser og mengdevirkning. Produktbytte beholder
prosentvalgene, men beregner verdiene på nytt. Dette er planleggingsantakelser,
ikke statistiske intervaller eller sikkerhetslager. Utkastet blir først en
permanent, godkjent plan når du bruker «Godkjenn og lagre planen».

Kjør alle beregnings-, import- og visningstester:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```


## Innlogging for lokal demonstrasjon

Serveren bindes til 127.0.0.1. Logg inn som `planlegger` med det offentlige
**demopassordet** `Friluft-demo-2026`. Dette passordet brukes bare til demonstrasjon.
Ingen eksterne identitetstjenester eller personlige API-nøkler trengs.

For en egen lokal konto, kjør `.\.venv\Scripts\python.exe scripts/create_password_hash.py`.
Skriv passordet i de skjulte terminalfeltene. Sett deretter miljøvariablene
`FORECAST_AUTH_MODE` til `local`, `FORECAST_AUTH_USERNAME` til ønsket brukernavn
og `FORECAST_AUTH_PASSWORD_HASH` til den genererte hashverdien før serverstart.
Bruk en enkeltanført PowerShell-streng for hashen slik at `$` bevares.
Ufullstendig eller ugyldig konfigurasjon avviser tilgang uten demofallback.
Passord hashes med unik salt og PBKDF2-HMAC-SHA256, 600000 iterasjoner.

Hver nettleserøkt har en separat serversesjon med planleggerrolle i maksimalt
åtte timer. Serverrestart opphever alle sesjoner. Fem mislykkede forsøk gir
60 sekunders pause for kontoen; ukjent bruker og feil passord har samme melding.
«Logg ut» opphever sesjonen og tømmer data og widgetvalg i nettleserøkten.
Ingen husk meg-funksjon, selvregistrering eller passordgjenoppretting inngår.
CSV-nedlasting leveres som en data-URI til den innloggede klienten uten en
separat offentlig Streamlit-mediaadresse. Allerede nedlastede filer kan ikke
kalles tilbake. Godkjente planer eksporteres med samme beskyttede nedlastingsmønster.

## Manuell leveringsprøve

Denne prøven er en sjekkliste, ikke et bestått testresultat. Bruk medfølgende
syntetiske data og en egen nettleserøkt. Noter dato, nettleser, kodeversjon
(`git rev-parse HEAD`) og eventuelle avvik. Godkjenningene beholdes i den
lokale databasen; bruk begrunnelsen «Manuell demoprøve» på ukejusteringen.

1. Åpne appen uten innlogging. Bare innloggingsskjermen skal vises.
   Logg inn med demokontoen ovenfor.
2. Last opp `data/synthetic/sales_history_clean.csv`, trykk «Lagre datasettet»,
   fjern opplastingen og åpne den lagrede versjonen. Noter dataversjonens ID.
3. Velg «Telt, 2 personer» (P01), «Glidende gjennomsnitt», scenario «Høy»,
   høyjustering 20 % og margin 10 %. Siste fire salg er 10, 19, 13 og 17;
   prognosen er 14,75. Uavrundet plan blir 19,47 per uke, og godkjenningsutkastet
   skal vise 19 hele enheter per uke. Prognoseukene er 29.12.2025–16.03.2026;
   de følger datasettet, ikke dagens dato.
4. Sett første ukes endelige mengde til 25. Uten begrunnelse skal godkjenning
   være deaktivert. Skriv «Manuell demoprøve», kontroller alle tolv rader,
   kryss av bekreftelsen og godkjenn. Noter plan-ID. Forventet endelig mengde
   er 25 første uke og 19 i hver av de elleve øvrige ukene, totalt 234.
5. Endre scenario eller margin. Åpne den lagrede godkjenningen igjen;
   mengdene og den opprinnelige dataversjonen skal være uendret.
6. Last ned godkjent plan. Kontroller filnavnet `plan-<plan-ID>.csv`,
   tolv datarader, riktig plan-/dataversjons-ID og mengdene 25, 19, …, 19.
   Ved bruk av regneark importeres produkt-ID som tekst. Ikke last planfilen
   opp i feltet for salgshistorikk.
7. Logg ut. Salgstall og nedlastingslenker skal forsvinne. En separat privat
   nettleserøkt skal kreve egen innlogging. Start deretter appen på nytt,
   logg inn og kontroller at samme godkjente plan kan åpnes og eksporteres.
8. Prøv `sales_history_validation.csv`. Importen skal avvises med forklaring,
   og det skal ikke være mulig å godkjenne et nytt utkast fra den ugyldige filen.
   Tidligere godkjente planer skal fortsatt kunne åpnes.
9. Gjenta visningskontrollen i lyst og mørkt tema og med et smalt vindu.
   Kontroller lesbare tekster og grafer, synlige knapper og tilgang til alle
   tolv planuker. Registrer konkret hvor du må lete eller noe er vanskelig å lese.

La gjerne en annen person utføre trinnene uten muntlig hjelp. Noter hvor
vedkommende stopper opp; bruk funnene til feilretting før leveringen.
