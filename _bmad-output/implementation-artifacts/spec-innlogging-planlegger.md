---
title: 'Innlogging med én planleggerrolle'
type: 'feature'
created: '2026-11-14'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
baseline_commit: '0e65985055912d21d8225bd208a0d25a0ebd740f'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Appen viser data og utfører beregninger og datasettendringer uten
innlogging. Produktbriefen krever én innlogget planlegger og en lokal demobruker.

**Approach:** Legg til lokal brukernavn/passord-innlogging med én planleggerrolle,
serverstyrt sesjon og utlogging. En tilgangskontroll kjøres før appen leser
salgsdata, åpner databasen eller oppretter arbeidsflaten. Ingen eksterne
identitetstjenester eller personlige API-nøkler kreves for lokal demonstrasjon.

## Boundaries & Constraints

**Always:** Behold dataformat, prognoser, scenarioer og datasettversjoner.
Kontroller identitet og rolle på serveren ved hver appkjøring; stol aldri på
query-parametere eller en klientstyrt «innlogget»-verdi. Serveren utsteder en
tilfeldig sesjon etter vellykket passordkontroll. Utlogging opphever sesjonen
og tømmer data og widgettilstand i den aktuelle nettleserøkten.

Passord lagres som saltede PBKDF2-HMAC-SHA256-hasher med 600000 iterasjoner;
sammenligning skjer med konstanttidsfunksjon. Aldri logg passord eller tokens.
Ett dokumentert offentlig demopassord gjelder bare demonstrasjon. En separat
konfigurasjonsmodus bruker lokalt konfigurert brukernavn og passordhash;
ufullstendig konfigurasjon avviser tilgang uten å falle tilbake til demo.
Lokal demokjøring bindes til localhost og beskrives som en demonstrasjon,
ikke som en ferdig løsning for offentlig publisering med sensitive data.

Sesjoner har maksimal levetid på åtte timer og bortfaller ved serverrestart.
En serverstyrt begrensning gir 60 sekunders pause etter fem mislykkede
innloggingsforsøk per konto. Ukjent bruker og feil passord gir samme melding.
Ingen «husk meg»-cookie, selvregistrering eller passordgjenoppretting inngår.

**Never:** Innfør KI, flere roller, godkjenning av planer eller planeksport i
denne leveransen. Eksisterende nedlasting av datasett må likevel beskyttes:
CSV-data leveres bare til innlogget klient, uten en offentlig gjenbrukbar
Streamlit-mediaadresse. Allerede nedlastede filer kan ikke tilbakekalles.

## I/O & Edge-Case Matrix

| Tilstand / handling | Forventet resultat |
|---|---|
| Ny nettleserøkt | Kun innloggingsskjerm; ingen salgsdata, databasebruk eller prognosekjøring. |
| Riktig demobruker og passord | Arbeidsflaten åpnes med identitet og planleggerrolle. |
| Feil eller tomme opplysninger | Generisk feil; fortsatt ingen tilgang til data. |
| Fem mislykkede forsøk | Ny kontroll avvises i 60 sekunder; korrekt innlogging virker etter pausen. |
| Manglende lokal konfigurasjon | Tydelig oppsettsfeil; ingen demo-fallback. |
| Utlogging / utløpt sesjon | Server avviser videre operasjoner; nytt besøk krever innlogging. |
| Ny parallell nettleserøkt | Arver ikke annen økts innlogging. |
| Direkte forsøk med falsk/tilbakekalt sesjon | Ingen data, beregninger eller databaseendringer. |

</frozen-after-approval>

## Code Map

- `app.py:15` er felles inngang før data leses; plasser innloggingsporten her.
  Nåværende versjonsnedlasting ved linje 113 bruker `st.download_button` med
  ferdige bytes. Den må erstattes slik at ingen ubeskyttet media-URL opprettes.
- `storage.py` er et lokalt bibliotek, uten egne HTTP-endepunkter; behold
  SQLite-formatet og alle versjonsregler. Rene beregningsfunksjoner i
  `forecasting.py` og `scenarios.py` beholdes uendret.
- `tests/test_sales_view.py`, `tests/test_scenarios.py`, `tests/test_storage.py`
  bruker AppTest; UI-testene må logge inn gjennom den virkelige innloggingsflyten.
- `README.md` beskriver nå app uten innlogging og må oppdateres.
- `_bmad-output/planning-artifacts/architecture/technology.md` beskriver
  Pytagoras Website V2, ikke dette prosjektet; ingen teknologivalg arves derfra.

## Tasks & Acceptance

**Execution:**

- [x] `auth.py` – implementer hasher, konfigurasjonsvalidering, kontobegrensning,
  serverlagrede sesjoner, rolle-/utløpskontroll og tilbakekalling. Beskytt delt
  sesjons- og forsøksregister mot samtidige forespørsler og rydd utløpte oppføringer.
- [x] `auth_ui.py` – lag innloggingsform og port for Streamlit; passordfeltet
  tømmes etter innsending. Ingen data i feilmeldinger eller før tilgang er gitt.
- [x] `app.py` – krev innlogging før fil-/databasebruk, vis bruker og utlogging,
  og erstatt datasettnedlasting med en kontrollert CSV-data-URI til innlogget
  klient. Kun base64-kodet innhold og kontrollert filnavn brukes i HTML-lenken.
- [x] `.streamlit/config.toml` – bind lokal demonstrasjon til localhost;
  behold XSRF-/CORS-beskyttelse og deaktiver statisk servering av prosjektfiler.
- [x] `scripts/create_password_hash.py` – generer lokal passordhash med skjult
  terminalinndata; ikke motta passord som kommandolinjeargument.
- [x] `tests/test_auth.py` – test korrekt/feil passord, mangelfull konfigurasjon,
  forsøksbegrensning, rolle, utløp, falske tokens og tilbakekalling med styrbar klokke.
- [x] `tests/test_auth_view.py` – test at anonym/utlogget økt ikke kaller
  datalesing, lagring, prognoser eller eksponerer datasettlenker; test også
  ekte innlogging, utlogging og en ny separat økt.
- [x] `tests/test_sales_view.py`, `tests/test_scenarios.py`, `tests/test_storage.py`
  – tilpass til ekte innlogging og behold alle eksisterende funksjonskontroller.
- [x] `README.md`, `ENDRINGSLOGG.md` og prosjektets statusdokumenter – dokumenter
  demobruker, lokal konfigurasjon, sesjonsgrenser og hva som fortsatt gjenstår.

**Acceptance Criteria:**

- Given en anonym økt, when appen kjøres eller beskyttede handlinger forsøkes,
  then leses ingen prosjektdata og ingen database-/prognoseoperasjoner kjøres.
- Given gyldig planleggerinnlogging, when produkt, metode og scenario endres,
  then virker eksisterende arbeidsflate og datasettversjonering som før.
- Given en innlogget økt, when brukeren logger ut, then oppheves sesjonen,
  data tømmes og den samme sesjonsidentifikatoren kan ikke gjenbrukes.
- Given en nedlastet datasettfil, when nettadresser undersøkes, then finnes
  ingen separat ubeskyttet HTTP-adresse som gir tilgang til CSV fra serveren.

## Implementation Notes

Planlegging fullført. Ingen kodeendringer er gjort. Endringen introduserer
en sikkerhetsgrense og nye moduler og følger derfor full Build-flyt.
Ingen eksisterende databaser migreres eller brukerkontoer opprettes i plansteget.

Implementasjon etter brukerens godkjenning: `auth.py`, `auth_ui.py`, lokal
serverkonfigurasjon og hashverktøy er opprettet. Appen krever innlogging før
data-/databasebruk, og datasett leveres via en base64-data-URI uten separat
mediaadresse. UI-testene bruker virkelig innlogging. Alle 25 tester bestod
før rettelsene fra den uavhengige gjennomgangen; sluttkontroll følger.

Visuell nettleserprøve ble stoppet av verktøyet fordi aktuell URL ikke kunne
fastslås sikkert. Ingen videre nettleserhandlinger ble utført. Automatisk
AppTest-verifikasjon er gjennomført; faktisk klikk/nedlasting i nettleser
er ikke bekreftet og skal ikke omtales som bestått.

## Review Triage Log

- Blind 1: `medium`, patch – `getpass` kan falle tilbake til synlig inndata;
  gjør `GetPassWarning` til feil før passordet leses.
- Blind 2: `low`, patch – PBKDF2 under sesjonslåsen forsinker normal
  sesjonskontroll og utlogging. Separat innloggingslås lar registerlåsen
  frigjøres under den dyre beregningen uten å miste forsøksbegrensningen.
- Blind 3: `medium`, patch – UI-tester arver reell lokal kontokonfigurasjon;
  isoler demokonfigurasjonen i testene og behold streng validering i appen.
- Blind 4: `maybe-false`, defer (mulig medium, ikke bekreftet) – faktisk
  klikk/nedlasting i nettleser er ikke prøvd fordi nettleserverktøyet ble
  stoppet. Payload og filnavn får automatisk kontroll; nettleseratferd må
  bekreftes i manuell prøve når verktøyet er tilgjengelig.
- Blind 5: `low`, patch – lenker fra `.logs/vsalte/` til repoets
  `_bmad-output` har ett `../` for lite; rett de to berørte lenkene.
- Blind 6: `low`, avvist som eget review-tiltak – funnet foreslår å redigere
  denne spesifikasjonen. Planleggingsnotatet bevares som historikk;
  implementasjonsstatus føres normalt i nye Implementation Notes ovenfor.
- Edge 1: `medium`, patch – samme `GetPassWarning`-tilfelle som Blind 1;
  samme rettelse og test dekker begge funn.
- Verification 1: `medium`, patch – ingen test av ukjent/tomt brukernavn
  med riktig passord; legg til avvisningskontroll slik at navn ikke kan
  ignoreres uten at testene feiler.
- Verification 2: `medium`, patch – prefixkontroll bekrefter ikke riktig
  CSV. Dekod lenken og kontroller bytes og filnavn mot valgt datasettversjon.

Alle patch-funn er rettet. Sluttkjøring 17. november 2026 bestod alle
28 tester på 21,297 sekunder; `git diff --check` bestod. Nye kontroller
dekker også skjult terminalinndata, samtidige sesjonsoperasjoner under
passordkontroll og original/rettet CSV med eksakt filnavn. Testisolasjon
er i tillegg prøvd med en simulert lokal kontokonfigurasjon i miljøet.
Den manuelle nettleserprøven er det eneste utsatte kontrollpunktet.

## Verification

- `.venv/Scripts/python.exe -m unittest discover -s tests -v` – alle eksisterende
  og nye tester skal bestå. Bruk isolerte databaser og testkontoer.
- `git diff --check` – ingen whitespace-feil.
- Uavhengig kodegjennomgang etter implementasjon, med funn kontrollert og rettet.
- Manuell lokal prøve: åpne appen uten innlogging, logg inn, åpne lagret datasett,
  last ned, logg ut og kontroller at ny økt fortsatt krever innlogging.
