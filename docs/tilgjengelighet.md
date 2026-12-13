# Tilgjengelighetskontroll

Kontrollert 13. desember 2026 i Edge på Windows. Dette er avgrensede
observasjoner, ikke en full WCAG-revisjon eller skjermlesergodkjenning.

| Område | Faktisk kontroll | Resultat og grense |
|---|---|---|
| Innlogging | Tab fra sidens overskriftslenke til brukernavn, tastet demokonto, Tab til passord, Enter sendte skjemaet | Innlogging gjennomført uten museklikk i skjemaet. Ikke hele appflyten. |
| Etiketter | Nettleserens tilgjengelighetstre viste Brukernavn, Passord, Godkjent plan og navngitte knapper | Etiketter ble eksponert. Dette er ikke en skjermleserprøve. |
| Godkjent plan | Ny tekstvisning åpnet for en allerede lagret plan i omtrent 530 pikslers vindu i mørkt tema | Alle tolv datoer/mengder og begrunnelser fantes som tekstnoder, ikke bare canvas-tabell. Ingen plan opprettet eller endret. |
| Åpne/lukke tekstvisning | Etter at panelet fikk fokus, lukket og åpnet Enter panelet | Bekreftet for dette panelet. Full tabulatorrekkefølge fram til panelet er ikke prøvd. |
| Lange begrunnelser | Eksisterende AppTest for godkjenning/gjenåpning utvidet med lang begrunnelse og kontroll av alle tolv tekstlinjer | Alle fem plantester bestod på 23,182 sekunder. Lang begrunnelse er ikke visuelt prøvd i nettleseren i denne runden. |
| Tema og responsivitet | Tidligere faktisk kontroll 10. og 13. desember, se [logg](../.logs/vsalte/995-2026-12-08-plangodkjenning.md) og [sluttkontroll](../.logs/vsalte/994-2026-12-13-leveringskontroll.md) | Begge temaer og smalt vindu prøvd. Ingen numerisk kontrastmåling. |

## Forbedringen

«Les ukemengder og begrunnelser som tekst» bruker samme snapshot som
godkjenningstabellen. Hver uke har dato, endelig mengde og full begrunnelse.
Innholdet vises med Streamlits tekstkomponent, uten å tolke begrunnelsen som
Markdown eller HTML. Dette gir et alternativ til avkortede celler og
horisontal tabellnavigasjon; det erstatter ikke selve beregningstabellen.

## Gjenstående kontroll

Hele kjerneflyten med bare tastatur, faktisk skjermleserprøve og målt
kontrast gjenstår. Test dette før det eventuelt påstås full universell
utforming. De dokumenterte delkontrollene skal ikke merkes som en slik godkjenning.
