# Lokal Ridge-regresjon: modell og evaluering

Tillegg bestilt og implementert 14. desember 2026. Dette erstatter den
tidligere utsettelsen av ML, uten å omskrive den historiske beslutningen.
Formålet er å sammenligne en liten trent modell med tre klassiske metoder,
ikke å garantere bedre prognoser eller automatisere metodevalget.

## Modellkontrakt

- Én modell trenes lokalt per produkt og prognosetidspunkt.
- For målet salg i uke t brukes salg i t−1, t−2, t−3 og t−4 samt
  sin(2πt/52) og cos(2πt/52). Indeks t starter ved første historikkuke.
  Dette er relativ syklusposisjon, ikke kalenderens ISO-ukenummer.
- StandardScaler lærer gjennomsnitt/standardavvik bare fra treningsradene.
  Ridge lærer koeffisienter og intercept med fast alfa 1 og SVD-løser.
  [Ridge-dokumentasjonen](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html)
  og [StandardScaler-dokumentasjonen](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html)
  beskriver bibliotekets beregninger.
- Modellen beregner tolv uker rekursivt. Etter første uke brukes tidligere
  prognoser som nye lagverdier. Faktisk salg fra testukene brukes aldri
  i prognosene. Negative prognoser settes til null før neste steg.
- Minimum 52 historikkuker gir 48 treningsrader; 104 gir 100. Ingen
  tilfeldige splitter, automatisk parameterjakt eller ekstern API-tjeneste.
- Nye ML-godkjenninger lagrer innstillinger, treningsantall og bibliotekversjon
  med `calculation_version=forecasting-ridge-v1`. Eksport bruker lagrede
  mengder; ingen ny trening eller endring av tidligere planer.

Modelltype, alfa, lag og syklus ble fastsatt før resultatene nedenfor ble
lest. Ingen etterfølgende tuning er gjort. Klassiske holdout-resultater
var allerede vist tidligere i utviklingen; dette er ikke en ny blind,
ekstern validering.

## Resultater på medfølgende syntetiske data

Kilde: uendret `data/synthetic/sales_history_clean.csv`, fem produkter,
104 uker. `forecasting.evaluate` bruker trening til uke 68/80/92 og
tolv etterfølgende testuker. Tabellen viser MAE i stykk, avrundet til to
desimaler. Utvikling er gjennomsnittet for de to like lange første vinduene.
Kjørt med scikit-learn 1.10.0, Python 3.14.7 den 14. desember.

| Produkt | Utvikling MA(4) | Utvikling glatting | Utvikling sesongnaiv | Utvikling ML | Holdout MA(4) | Holdout glatting | Holdout sesongnaiv | Holdout ML |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P01 | 9,90 | 11,05 | 5,38 | 3,90 | 10,38 | 11,30 | 4,75 | 3,54 |
| P02 | 11,81 | 11,90 | 6,75 | 5,54 | 10,42 | 12,61 | 4,50 | 4,01 |
| P03 | 13,38 | 14,37 | 7,42 | 6,09 | 8,33 | 9,70 | 10,92 | 7,24 |
| P04 | 8,65 | 10,28 | 6,67 | 4,40 | 12,58 | 13,25 | 6,25 | 4,00 |
| P05 | 11,25 | 11,60 | 9,21 | 5,98 | 8,83 | 11,48 | 7,00 | 4,49 |

ML har lavest MAE i denne sammenligningen. Datasettet er lite og konstruert
med årlig sesongvariasjon; modellens kjente 52-ukerssyklus passer denne
øvelsen. Dette dokumenterer ikke kvalitet på ukjente bedrifter, kampanjer,
brå etterspørselsskifter eller andre sesonglengder. Rekursive prognoser kan
forsterke feil, og modellen gir ingen statistiske usikkerhetsintervaller.
Scenariobåndet er fortsatt bare brukerens planleggingsantakelser.

For å gjenta kontrollen: kjør appen med eksempeldata, velg produkt og les
metodesammenligningen, holdout og «Alle beregninger og testvinduer».
De samme tallene kan beregnes ved å sende produktets sorterte
`quantity_sold` til `forecasting.evaluate`. Lokalt rettede dataversjoner
kan gi andre resultater enn denne tabellen.

Skriv ut den komplette sammenligningstabellen fra prosjektroten:

```powershell
.\.venv\Scripts\python.exe -m scripts.report_forecast_scores
```

ML-prognoser mellomlagres i prosessminnet for inntil åtte kombinasjoner av
historikk og horisont, slik at scenariojusteringer ikke trener modellen
om igjen. Cache har historikk som nøkkel og uforanderlige prognosetall, ingen modellfil,
og forsvinner ved serveromstart. Modellinnstillingene er faste i kildekoden;
etter kode- eller pakkeoppdatering må Streamlit-serveren startes på nytt.

Tester dekker uavhengig løsning av Ridge-ligningene, treningsrader,
rekursjon/klipping, endring av testdata ved alle tre opprinnelser,
konstant/nullsalg, minimumslengde, determinisme, scenario, snapshot og CSV.
