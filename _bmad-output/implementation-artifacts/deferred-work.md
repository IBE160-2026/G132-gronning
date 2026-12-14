- source_spec: `spec-innlogging-planlegger.md`
  summary: Bekreft innlogging og faktisk datasett-nedlasting manuelt i nettleser.
  evidence: Nettleserverktøyet stoppet fordi aktuell URL ikke kunne fastslås sikkert. En mulig feil i rendering/klikk/nedlasting er ikke bekreftet (mulig medium). AppTest og dekoding av lenken kan kontrollere data, men en nettleserprøve må bekrefte fil og filnavn ved faktisk nedlasting.

- source_spec: `spec-planeksport.md`
  summary: Bekreft faktisk nedlasting av godkjent plan og visuell brukerflyt i nettleser.
  evidence: Browser host er utilgjengelig 8. desember 2026. HTML-lenke, filnavn, tolv eksakte mengder og sesjonskontroll testes automatisk; faktisk nedlastingsatferd og smal skjerm/temaer må fortsatt prøves manuelt (mulig medium, ikke bekreftet feil).

## Oppdatert kontrollstatus 10. desember 2026

Planeksportpunktet ovenfor er lukket: faktisk plan-CSV-nedlasting, gjenåpning,
utlogging, separat InPrivate-økt og smal visning i begge temaer er prøvd i Edge.
Alle tolv planuker og kolonner nås ved rulling. Innloggingspunktets separate
krav om faktisk nedlasting av originalt datasett står fortsatt åpent;
planeksport er en annen filtype. En annen persons brukertest gjenstår.

Senere kontroll samme dag lukket også datasett-nedlastingen: originalversjon
`9e376b0c-c5e5-4b0b-b734-cd933f89fedc` ble åpnet i Edge og faktisk lastet
ned som `dataset-9e376b0c-c5e5-4b0b-b734-cd933f89fedc.csv`. Filen i Downloads
var byteidentisk med SQLite-originalen: 12 518 byte, 520 datarader, fem produkter.

- source_spec: `spec-sporbar-leveranse.md`
  summary: Fullfør tastaturflyt, skjermleser-/kontrastkontroll og visuell prøve med en lang begrunnelse i godkjent plans tekstalternativ.
  evidence: Innlogging med tastatur og Enter på tekstpanelet er faktisk prøvd. Lang begrunnelse og tolv tekstlinjer er automatisk kontrollert. Visuell langtekstprøve i nettleser er ikke utført; ingen påstand om full tilgjengelighetsgodkjenning.

## Oppdatert kontrollstatus 14. desember 2026

Visuell langtekstprøve i punktet ovenfor er utført i Edge ved omtrent 530
pikslers vindusbredde i begge temaer. Beregnet kontrast for hovedtekst og
forklaringstekst på hovedbakgrunnen består. Sammenhengende tastaturflyt,
skjermleserprøve og øvrige komponentfarger står fortsatt åpne; se
[tilgjengelighetskontrollen](../../docs/tilgjengelighet.md).

- source_spec: `spec-ml-regresjon.md`
  summary: Vurder et eget grensesnitt for beregning av bare valgt metode ved godkjenning.
  evidence: Felles forecast returnerer alle fire metoder, også ved klassisk plangodkjenning. Ny cache unngår gjentatt ML-trening for uendret historikk, men første kall er fortsatt koblet til ML. Ingen gyldig inndata som får Ridge til å feile mens klassiske metoder lykkes er påvist. Uavhengig beregning krever endring i funksjonsgrensesnitt og er utsatt som intern videreutvikling, ikke registrert som en bekreftet brukerfeil.
