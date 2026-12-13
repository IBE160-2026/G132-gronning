# Brukertest av Friluft

Status: Gjennomført ifølge brukerens tilbakemelding 13. desember 2026.
Brukeren opplyser at en annen person gjennomførte alle oppgavene og at det
gikk fint. Detaljerte observasjoner og eventuell hjelp er ikke registrert.
Eksakt testdato, initialer og testet kodeversjon er ikke oppgitt.

Dato og nettleser: ___
Testperson (initialer holder): ___
Kodeversjon ved test: ___ (klargjort fra `82e3da6`)
Observatør: ___

## Gjennomføring

Start appen på http://127.0.0.1:8501. Gi testpersonen README-delen
«Manuell leveringsprøve» og demokontoen `planlegger` / `Friluft-demo-2026`.
Bruk syntetiske data. Testen oppretter lokale dataversjoner og en godkjent
plan som beholdes i databasen. Observatøren håndterer serveromstarten.

La testpersonen arbeide uten muntlig veiledning. Be personen si hva hen
prøver å gjøre. Noter spørsmål og handlinger før du eventuelt hjelper.
Registrer hjelp; en oppgave løst med hjelp er ikke løst uten hjelp.

| Oppgave fra README | Resultat: uten hjelp / med hjelp / stoppet | Observasjon og eventuell hjelp |
|---|---|---|
| 1. Finn innlogging og logg inn | Gjennomført ifølge bruker | |
| 2. Last opp, lagre og gjenåpne datasettet | Gjennomført ifølge bruker | |
| 3. Velg produkt, metode, høy +20 % og margin +10 % | Gjennomført ifølge bruker | |
| 4. Juster første uke til 25, begrunn og godkjenn | Gjennomført ifølge bruker | |
| 5. Endre utkast og gjenåpne godkjent plan | Gjennomført ifølge bruker | |
| 6. Last ned plan-CSV og kontroller innholdet | Gjennomført ifølge bruker | |
| 7. Logg ut, prøv privat økt og gjenåpne etter serveromstart | Gjennomført ifølge bruker | |
| 8. Prøv ugyldig import og les forklaringen | Gjennomført ifølge bruker | |
| 9. Finn alle uker/kolonner i smalt vindu og begge temaer | Gjennomført ifølge bruker | |

Dataversjons-ID: ___
Plan-ID: ___
Kontrollverdier: 19 per uke før justering; 25 første uke og elleve ganger
19 etter justering, totalt 234. Plan-CSV skal ha tolv datarader.

## Etter testen

Spør testpersonen: Hva var vanskeligst å finne? Var noe uklart?
Hva ville du endret først?

Svar: ___

| Funn | Faktisk handling og observert resultat | Hindrer oppgaven? | Tiltak og kontroll etter retting |
|---|---|---|---|
| Fyll ut etter testen | | | |

Beslutning etter testen: Brukeren rapporterer at alle oppgaver ble gjennomført.
Åpne funn før levering: Ingen problemer meldt. Dette er brukerens rapport,
ikke en ny observert kontroll utført av agenten.

Ikke merk testen bestått før resultatene og eventuell hjelp er registrert.
