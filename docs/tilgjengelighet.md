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

## Oppfølging 13.–14. desember

Tabellen ovenfor beskriver den første kontrollen 13. desember. Senere samme
dag ble en lang begrunnelse lest helt til siste setning i et omtrent 530
piksler bredt Edge-vindu, i både lyst og mørkt tema. Teksten brøt over flere
linjer uten horisontal rulling. Lyst tema ble kontrollert på nytt 14. desember.

Med tastatur ble datagrunnlag, scenario, prosentfelt, ukejustering,
begrunnelse, bekreftelse og godkjenning prøvd. Prøven opprettet to syntetiske
testplaner; den andre har ID `09447876-0088-491b-bdbc-41080498f796`.
Gjenåpning med tastatur var ikke pålitelig i automatiseringen, og mus ble
brukt til langtekstkontrollen. Dette er derfor en delkontroll, ikke en
bestått sammenhengende tastaturflyt. Ingen opprinnelige salgsdata ble endret.

Prøvde taster var Tab/Shift+Tab for å flytte fokus, piltast og Enter for
scenario, Ctrl+A og inntasting i prosent-/mengdefelt, mellomrom for
bekreftelsen og Enter for godkjenning. Siste sikre fokuspunkt var knappen
«Godkjenn og lagre planen». Ctrl+F søkte etter gjenåpningsområdet, men etter
Escape var ikke tastaturfokus sikkert flyttet dit. Enter opprettet derfor
en ny godkjenning. Neste prøve må følge synlig fokus med Tab fra
godkjenningsknappen til valg og åpning av lagret plan, uten nettlesersøk.
Observasjonen påviser ikke en feil i appens tastaturbetjening.

Temaene har nå eksplisitte tekst- og bakgrunnsfarger. Skriptet
`scripts/check_text_contrast.py` beregner sRGB-kontrast for hovedbakgrunnen:

| Tema | Vanlig tekst | Forklaringstekst ved 60 % opasitet |
|---|---:|---:|
| Lyst | 18,88:1 | 4,94:1 |
| Mørkt | 17,44:1 | 6,84:1 |

Dette er beregnede fargepar, ikke målte CSS-verdier fra alle komponenter.
Opasitet 0,6 er kontrollert i kildekoden til installert Streamlit 1.67.0.
Ved en annen Streamlit-versjon må denne forutsetningen kontrolleres på nytt.
Skriptet stopper derfor hvis installert versjon avviker fra 1.67.0, også i
det tidligere dokumenterte rene miljøet med Streamlit 1.68.0. Dette stopper
bare kontrastberegningen; det endrer ikke appens støttede versjonsintervall.
Alle fire par overstiger 4,5:1, kravet til vanlig tekst i
[WCAG 2.2 kontrastminimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
Diagrammer, sekundære bakgrunner, statusfarger og fokusmarkeringer omfattes
ikke av beregningen. JPEG-piksler og kantutjevning er ikke brukt som eksakt
fargegrunnlag.

Kjør kontrollen fra prosjektroten:

```powershell
.\.venv\Scripts\python.exe scripts/check_text_contrast.py
```

Tre automatiserte innloggings-/tilgangstester bestod 14. desember på 3,956
sekunder. Kontrastformelens referansepar svart/hvitt (21:1) og hvitt/hvitt
(1:1) ble også kontrollert. Den tidligere komplette suiten på 42 tester er
ikke kjørt på nytt for denne avgrensede temaendringen.

## Gjenstående kontroll

Hele kjerneflyten med bare tastatur, faktisk skjermleserprøve og kontrast
for øvrige komponenter gjenstår. Test dette før det eventuelt påstås full universell
utforming. De dokumenterte delkontrollene skal ikke merkes som en slik godkjenning.
