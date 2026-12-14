---
name: Friluft v1
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: layered
scope: Lokal etterspørselsplanlegging, lagring, godkjenning og eksport
status: final
created: 2026-12-13
updated: 2026-12-14
binds: [import, forecasting, scenarios, approval, export, authentication]
sources: [app.py, auth.py, plans.py, storage.py, plan_storage.py]
companions: [.memlog.md]
---

# Friluft v1: faktisk arkitektur

Dette er en dokumentasjon av eksisterende kode per 13. desember 2026,
ikke en påstand om at dokumentet styrte tidligere implementasjon.
Oppdatert 14. desember med brukerbestilt lokal ML-kandidat; tidligere
logger/specs om v1 uten ML beskriver beslutningen før dette tillegget.

## Design Paradigm

Lagdeling i én lokal Python-prosess: Streamlit viser og koordinerer,
beregningsmodulene validerer og beregner, lagringsmodulene eier SQLite.
UI-adapterne kan avhenge av domenelogikken; beregningsmodulene skal ikke
avhenge av Streamlit eller nettlesertilstand.

```mermaid
flowchart TD
  Browser[Nettleser] --> UI[app.py / auth_ui.py / plan_ui.py]
  UI --> Auth[auth.py]
  UI --> Logic[sales_data.py / forecasting.py / scenarios.py / plans.py]
  UI --> Store[storage.py / plan_storage.py]
  Store --> Logic
  Logic --> Auth
  Store --> DB[(Lokal SQLite)]
  Logic --> Source[Valgt lagret dataversjon ved godkjenning]
```

## Invariants & Rules

### AD-1 — [ADOPTED] Lagret kilde eier godkjenningens datagrunnlag

- **Binds:** import, approval, export
- **Prevents:** At et klientutkast eller en senere rettelse endrer en godkjent plan.
- **Rule:** Godkjenning leser dataversjonen på serveren og beregner et nytt
  snapshot. Originalimport bevares som byte; rettelser får ny UUID og forelder.
  Godkjenninger får ny UUID og overskrives ikke gjennom appen. Planeksport
  leser de tolv heltallsmengdene fra det lagrede snapshotet.

### AD-2 — [ADOPTED] Sesjonsidentitet kommer fra serveren

- **Binds:** authentication, approval, export, data access
- **Prevents:** At klienten kan oppgi en vilkårlig godkjenner eller gjenbruke en utlogget sesjon.
- **Rule:** UI krever gyldig planlegger før datatilgang. Planoperasjoner
  kontrollerer sesjon på serveren. En sesjon varer maksimalt åtte timer,
  oppheves ved utlogging og går tapt ved serverrestart. Godkjenner hentes
  fra validert sesjon. CSV leveres til klienten som data-URI uten en egen
  offentlig medieadresse. Allerede nedlastede filer kan ikke trekkes tilbake.

### AD-3 — [ADOPTED] Beregningsreglene er felles for visning og snapshot

- **Binds:** forecasting, scenarios, approval
- **Prevents:** Ulike beregninger i forhåndsvisning og eksport.
- **Rule:** Prognoser bruker MA(4), enkel glatting med alfa 0,3 og
  sesongnaiv referanse med periode 52 samt lokal Ridge-regresjon med fire
  salgslag og sin/cos for 52-ukerssyklus, StandardScaler og fast alfa 1.
  ML trenes bare på tidligere observasjoner og predikerer rekursivt med
  negative mengder satt til null. Horisonten er tolv uker etter siste
  observasjon. Scenario anvendes før separat margin. Godkjente ukemengder
  avrundes med 0,5 opp; endringer krever begrunnelse. MAE bruker desimaler.
  Ingen automatisk modellvalg, tuning eller ekstern KI-tjeneste inngår.
  ML-snapshot lagrer parametere, treningsantall og pakkeversjon; gjenåpning
  og eksport bruker lagrede verdier uten å trene modellen på nytt.

### AD-4 — [ADOPTED] Lokal demonstrasjon er driftsgrensen

- **Binds:** all
- **Prevents:** At lokal demoinnlogging blir behandlet som en offentlig flerbrukertjeneste.
- **Rule:** Serveren bindes til 127.0.0.1. SQLite er lokal og følger ikke med
  Git. Ingen eksterne API-nøkler eller tjenester kreves. Sikkerhetskopi tas
  av databasefilen med serveren stoppet. Offentlig drift krever et nytt
  sikkerhets- og driftsdesign før publisering.

## Consistency Conventions

| Område | Konvensjon |
|---|---|
| CSV-import | UTF-8, komma, product_id/week_start/quantity_sold/unit; mandag YYYY-MM-DD; units; nullsalg er 0 |
| Identifikatorer | UUID for lagrede datasett og godkjenninger |
| Tidspunkt | Lagret godkjenning og versjonstid i UTC |
| Feil | Ugyldig import blokkeres; ingen automatisk reparasjon eller delvis godkjenning |
| Utkast | Streamlit session_state; endret kilde/produkt/metode/scenario nullstiller ukejusteringer |

## Stack

Observerte versjoner i eksisterende utviklingsmiljø 13. desember 2026.
Dette er kontrollbevis, ikke nye minimumskrav eller en komplett pakkelås.
`requirements.txt` er installasjonskontrakten; SQLite følger Python.

| Name | Version |
|---|---|
| Python | 3.14.7 |
| Streamlit | 1.67.0 |
| pandas | 3.1.1 |
| Altair | 6.3.0 |

ML-tillegget 14. desember er kontrollert med scikit-learn 1.10.0 og
SciPy 1.18.1. Nytt installasjonsmiljø og avgrensninger er dokumentert i README.

## Structural Seed

| Ansvar | Kode |
|---|---|
| Arbeidsflate og kildevalg | app.py |
| Innlogging, sesjoner og CSV-lenker | auth.py, auth_ui.py |
| CSV-validering | sales_data.py |
| Prognoser, historiske testvinduer og MAE | forecasting.py |
| Scenario og margin | scenarios.py |
| Dataversjoner og rettelseskjede | storage.py |
| Godkjenningsregler og snapshot | plans.py |
| Godkjente planer, UI og CSV | plan_storage.py, plan_ui.py, plan_export.py |

Standarddatabase: `data/local/datasets.sqlite3`, overstyrbar med
`FORECAST_DB_PATH`. Tabellene `datasets` og `approved_plans` deler database;
godkjenningen peker på dataversjonen. Lokal konto kan konfigureres med
`FORECAST_AUTH_MODE`, `FORECAST_AUTH_USERNAME` og `FORECAST_AUTH_PASSWORD_HASH`.
Ufullstendig lokal konfigurasjon avvises. Demokontoen er offentlig testdata.

## Deferred

- Offentlig drift, flere roller, ekstern identitet og database: vurderes før eventuell publisering.
- MRP II utenfor etterspørselsmodulen: krever egne krav før implementering.
- KI/ML-prognoser og språkmodellfunksjoner: framtidig omfang, ikke del av v1.
- Komplett tilgjengelighetsrevisjon og prøving på andre operativsystemer: ikke dokumentert som gjennomført.
