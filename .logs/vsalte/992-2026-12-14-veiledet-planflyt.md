# Veiledet planflyt og metodevurdering

14. desember 2026. Brukeren ba om forbedringer av appen før levering og
godkjente arbeid med tydeligere arbeidsflyt og metodepresentasjon.

- Synlig rekkefølge fra datagrunnlag til godkjenning/eksport, med beskjed
  om aktiv dataversjon er lagret før godkjenning.
- Lagret godkjent plan merkes som separat fra utkastet, med produkt,
  metode og scenario. Godkjenningsområdet forklarer hvor eksporten finnes.
- Utviklingsvinduene 69–80 og 81–92 vises først, som gjennomsnittlig MAE
  per metode. Like lange vinduer gir lik vekt. Holdout 93–104 er tilgjengelig
  separat som sluttkontroll. Ingen automatisk metodevelger eller endring
  i prognose-, scenario-, godkjennings- eller eksportregler.
- Ny test gir holdout helt andre feilverdier enn utviklingsvinduene og
  kontrollerer at sammenligningen bare bruker utviklingsresultater. Valgt
  metode beholdes ved prøving på to produkter. Eksisterende femprodukttest
  kontrollerer fortsatt faktisk holdout mot beregningsmodulen.
- Første samlede kjøring feilet fordi eksisterende test fant den nye
  tabellen med samme kolonneoverskrifter, og ny test antok at AppTest
  støttet dataframe-nøkkeloppslag. Tydeligere kolonnenavn og innholdsbasert
  oppslag rettet dette. Ingen prognoseformler ble endret.
- Før gjennomgang: 43 tester bestod på 41,715 sekunder utenfor sandkassen.
- Edge ved omtrent 530 pikslers vindusbredde i lyst tema: innlogging,
  innledende veiledning og den nye metodepresentasjonen ble visuelt
  kontrollert. Ingen plan ble godkjent i denne prøven. Dette er ikke en
  ny full tastatur-, tema- eller skjermleserprøve.
- Gjennomgangen førte til at metodegrunnlaget ble flyttet foran grafen
  og scenariojusteringene. Begrensningen til første 104 uker og faktiske
  evalueringsdatoer er nå synlige sammen med resultatene. Ny test
  kontrollerer også resultatteksten ved metode- og produktbytte.
- Endelig sluttkontroll: 43 tester bestod på 46,790 sekunder etter disse
  rettelsene. Ny rekkefølge og datoperioder ble deretter bekreftet i Edge.

Refleksjonsnotatet er ikke endret. Spørsmålet om godkjent opprinnelig
omfang/ML er fortsatt uavklart; denne visningsendringen avklarer ikke det.
