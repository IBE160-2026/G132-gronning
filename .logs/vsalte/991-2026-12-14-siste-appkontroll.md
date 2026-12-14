# Siste appkontroll før levering

14. desember 2026, Edge på Windows, lyst tema, omtrent 530 pikslers
vindusbredde. Kodeversjon `6e1c219bca466677289e6123728426f292984580`.
Dette er en faktisk nettleserprøve utført med automatiseringsverktøy,
ikke en ny test utført av en uavhengig person eller en full tastaturprøve.

| Handling | Faktisk resultat |
|---|---|
| Velge metode | Sesongnaiv valgt for Telt, 2 personer (P01) |
| Åpne lagret dataversjon | `5b26bc8e-6ed3-41bf-bff7-aa203843471a`, syntetiske eksempeldata; status viste lagret datagrunnlag og ikke godkjent utkast |
| Endre første planuke | 29.12.2025 endret fra 16 til 17 stykk |
| Forsøke uten begrunnelse | Synlig feil om påkrevd begrunnelse; godkjenningsknappen deaktivert |
| Begrunne og bekrefte | «Manuell demoprøve 14. desember 2026: én ekstra enhet for kontroll av godkjenning og CSV-eksport.»; godkjenningsknappen aktiv etter avkrysning |
| Godkjenne | Én ny testplan, ID `736bf6d8-bc1f-4800-a348-44f153351684` |
| Velge og gjenåpne | Ny testplan valgt eksplisitt i listen og åpnet; plan-ID, metode, scenario og dataversjon bekreftet |
| Lese tekstalternativ | Alle tolv datoer/mengder og første ukes fulle begrunnelse fantes som tekst; første mengde fortsatt 17 |
| Eksportere | Faktisk Edge-nedlasting av `plan-736bf6d8-bc1f-4800-a348-44f153351684.csv` |
| Kontrollere filen | 1 346 byte, tolv rader, total 248 stykk. Samtlige eksportfelter i hver rad likt lagret snapshot ved separat lesekontroll mot SQLite |
| Logge ut | Innloggingsskjemaet kom tilbake; plan-ID og eksportlenke ikke lenger synlige |

Testplanen beholdes som dokumentert syntetisk prøve. Ingen historiske
salgsverdier ble endret. Klikk og tastatur ble kombinert; dette lukker
ikke det gjenstående punktet om en sammenhengende tastaturflyt. Ikke ny
full prøve av mørkt tema, skjermleser eller alle komponentfarger.

Ingen appkode ble endret i denne sluttprøven. Siste samlede testsuite før
prøven: 43 tester bestod på 46,790 sekunder; se forrige sesjonslogg.
Det er ikke kjørt en identisk suite igjen uten kodeendringer.

Refleksjonsrapporten er ikke skrevet. Studentens egne erfaringer er
etterspurt. Godkjenning av bortvalgt ML og samsvar med det opprinnelig
godkjente oppgaveomfanget er fortsatt ikke dokumentert.
