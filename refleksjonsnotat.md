Refleksjonsnotat – Friluft
1. Gruppeinformasjon
Gruppe: G132
Student: Vilde Gronning
E-post: vilde.gronning@outlook.com
Emne: IBE160 Programmering med KI
Semester: Høsten 2026
Dato: 15. desember 2026

Jeg utviklet Friluft med hjelp fra en KI-agent. Jeg brukte kunnskap fra logistikkstudiet til å bestemme hva appen skulle gjøre, hvordan den skulle presentere prognosene, og hvilke deler jeg ville prioritere. Agenten gjorde mye av programmeringen, feilsøkingen, testingen og dokumentasjonen. Jeg prøvde appen selv, og en person uten bakgrunn i logistikk eller KI gjennomførte også testoppgaver. Jeg ønsket å få et inntrykk av hvordan appen fungerte for en som møtte den uten mine forkunnskaper.
2. Utviklingsprosessen
2.1 Oversikt over prosjektet
Jeg ville finne ut om jeg kunne bruke det jeg hadde lært om prognoser i logistikkstudiet, til å lage et verktøy en planlegger kunne bruke. Tanken var at brukeren skulle kunne laste inn salgshistorikk, vurdere datagrunnlaget, sammenligne prognoser og til slutt godkjenne og eksportere en plan. Det jeg er mest fornøyd med, er å ha fått disse stegene til å henge sammen i én app.

Produktbriefen tok utgangspunkt i en større MRP II-løsning. Fra starten var første leveranse avgrenset til modul 4.1, etterspørselsplanlegging. Produksjonsplanlegging, materialbehov og kapasitetsberegninger var mulige utvidelser. I november beskrev briefen tre klassiske prognosemetoder, én planleggerrolle og lokal kjøring. Maskinlæring ble først utsatt. Jeg ba om å ta inn én modell 14. desember, helt mot slutten av prosjektet.

Kundeordre, kampanjesignaler og flere brukerroller ligger også utenfor leveransen. Avgrensningen ga mer tid til å jobbe med det planleggeren faktisk skulle gjøre fra import til eksport. Den har også en praktisk konsekvens. Appen kan gi et anslag på etterspørselen, mens spørsmål om hvilke materialer eller hvilken produksjonskapasitet bedriften trenger, må løses i andre deler av planleggingen.
2.2 Arbeidsmetodikk
Jeg gjennomførte prosjektet alene. I en gruppe kunne vi ha fordelt utvikling, testing og dokumentasjon mellom oss. Her måtte jeg sette ambisjonsnivået ut fra hva jeg selv hadde kapasitet til å følge opp. Derfor prioriterte jeg å få etterspørselsplanleggingen til å fungere fra import av salgshistorikk til eksport av en godkjent plan, og lot de øvrige MRP II-modulene ligge som mulige utvidelser. Jeg måtte også planlegge både tiden min og bruken av KI-verktøyet. Med én brukerkonto og en begrenset mengde tokens måtte jeg vurdere hvilke oppgaver jeg skulle bruke agenten på, og sette av kapasitet til feilsøking og testing mot slutten. Samtidig likte jeg å jobbe alene. Jeg hadde oversikt over valgene som ble tatt og kunne endre prioriteringene underveis uten å måtte samordne arbeidet med andre.

Jeg beskrev hva jeg ønsket, fikk forslag tilbake og fulgte opp med tilbakemeldinger. En del av instruksene mine handlet om hvordan fagstoffet og grafene skulle komme fram. Andre var åpne spørsmål om hva som kunne forbedres. Det var en enkel måte å komme videre på, men den gjorde også at agenten ofte definerte hvilke valg jeg fikk presentert.

Jeg kunne for eksempel ha beskrevet hva planleggeren skulle kunne avgjøre før scenariojusteringen, og deretter bedt agenten foreslå en plassering av metodeoversikten. Da ville jeg hatt et tydeligere grunnlag for å vurdere forslaget. Da jeg spurte mer generelt om neste steg, måtte jeg i større grad ta den vurderingen etter at agenten allerede hadde lagt fram en retning.

Jeg ba agenten fortsette med appen og prosjektdokumentasjonen, og holdt refleksjonsarbeidet utenfor den bestillingen. Senere tok jeg utgangspunkt i mine egne svar om hva jeg hadde gjort og lært da notatet ble skrevet. Prosjektloggene og Git-historikken viser flere av beslutningene underveis. Jeg kan ikke dokumentere at alle promptene er bevart. Neste gang ville jeg lagret dem og notert hvorfor jeg gikk videre med et forslag, særlig når det endret omfanget.
2.3 Teknologi og verktøy
- Python til beregninger og applikasjonslogikk.
- Streamlit til grensesnitt og lokal kjøring i nettleseren.
- pandas til behandling av tabeller og salgshistorikk.
- Altair til grafer for historikk, prognoser og scenarioer.
- SQLite til lokal lagring av dataversjoner og godkjente planer.
- scikit-learn til Ridge-regresjon.
- Git og GitHub til lagring og versjonshistorikk for koden.
- En KI-agent til utvikling, feilsøking, testing og dokumentasjon.
Med Python kunne vi samle databehandling, prognoser og presentasjon i samme språk. Appen kan demonstreres lokalt uten API-nøkler eller betalte tjenester. En offentlig flerbrukerløsning ville krevd vurderinger utover det som ligger i denne prototypen.

Jeg beholdt opplegget fra briefen med fem syntetiske produkter, 104 uker salgshistorikk og en prognosehorisont på tolv uker. Det ga et felles datagrunnlag for å prøve metodene og arbeidsflyten. Appen kan også importere andre salgshistorikker i CSV-format. At en fil går gjennom importkontrollen, sier likevel lite om hvor godt en bestemt prognosemetode vil fungere for den serien. Det må undersøkes med data som ligner dem appen eventuelt skal brukes på.
2.4 Utviklingsfaser
Planlegging. Produktbriefen fra september var utgangspunktet. Kravene ble presisert gjennom tilbakemeldinger, tillegg og spesifikasjoner. Min oppgave var å formidle hva planleggeren skulle kunne gjøre, og å gi føringer for hvordan siden og grafene skulle se ut. Når agenten kom med forslag, vurderte jeg dem og ga tilbakemelding før arbeidet gikk videre.

Utvikling. I november kom glidende gjennomsnitt, eksponensiell glatting og en sesongnaiv referanse på plass sammen med reglene for å sammenligne dem. Prognoser og scenarioer ble deretter samlet i én arbeidsflate, og appen fikk lokal innlogging for planleggeren.

I desember kom godkjenning og eksport på plass. Godkjenningen måtte vise hvilken lagret dataversjon planen bygde på, og justeringer i enkeltuker måtte begrunnes. En ny godkjenning skulle opprette en ny plan, slik at den forrige kunne hentes fram med de mengdene som faktisk ble godkjent. Det var her jeg så hvor mye som skulle til for å gå fra å vise en prognose i en graf til å ta vare på en beslutning.

Fra 8. til 10. desember ble innlogging, godkjenning, gjenåpning og nedlasting prøvd i nettleseren. Da ble det oppdaget en feil der gamle planverdier kunne bli stående. Feilen ble rettet og testet på nytt. Den 13. desember ble en ren installasjon prøvd, og jeg meldte også tilbake at den andre testpersonen hadde gjennomført oppgavene. Mot slutten ble kontrast, visning av tekst og veiledning forbedret. Den 14. desember ble sammenligningen av prognosemetodene flyttet fram, slik at planleggeren kunne se den før scenarioene ble justert.

Samme dag vurderte jeg om vi rakk å legge til maskinlæring før fristen, med tiden til refleksjonsnotatet og tilgjengelig kapasitet i KI-verktøyet i mente. Agenten foreslo å avgrense arbeidet til én regresjonsmodell, og jeg ba den gjennomføre forslaget. Ridge-regresjon ble den fjerde prognosemetoden. Modellen måtte fungere i den samme evalueringen og arbeidsflyten som de tre andre. Det innebar endringer i testene og i opplysningene som følger en godkjent plan, i tillegg til at eksporten måtte kontrolleres på nytt. Hvis jeg hadde tatt stilling til dette tidligere, ville jeg hatt bedre tid til å forstå modellen og vurdere hvor mye den faktisk tilførte.
3. Utfordringer og løsninger
3.1 Tekniske utfordringer
Gamle planverdier ved scenariobytte
Da appen ble prøvd i nettleseren, kunne planfeltene beholde mengder fra forrige scenario eller datagrunnlag. Selve beregningen kunne være oppdatert, mens brukeren fremdeles så de gamle tallene i feltene som skulle gjennomgås før godkjenning. Appen kunne til og med be om en begrunnelse for en endring brukeren aldri hadde gjort. Det hadde gått gjennom de automatiserte testene som fantes på det tidspunktet.

Agenten undersøkte hvordan verdiene appen holdt på i sesjonen, ble overført til nettleseren. Rettelsen sørget for at nettleseren fikk nye standardverdier når beregningsgrunnlaget endret seg. Mengder, begrunnelser og bekreftelse måtte oppdateres samlet. Hvis grunnlaget var det samme, skulle brukeren beholde justeringene som var gjort med vilje. Agenten la til en regresjonstest, og feilen ble også kontrollert med en ny nettleserprøve.

For meg gjorde dette en ganske abstrakt testdiskusjon konkret. En planlegger må kunne stole på at tallene som vises før godkjenning, er tallene som faktisk ligger til grunn for planen. Etter en slik endring ville jeg derfor ha kontrollert hele handlingen i nettleseren. Jeg ville byttet scenario, sett hvilke mengder og begrunnelser som endret seg, og kontrollert hva appen lagret ved godkjenning.
Innlogging og lokal drift
Innlogging var en av delene jeg syntes var krevende. Skjemaet var den synlige delen, men appen måtte også sjekke tilgangen når brukeren lagret, godkjente eller eksporterte en plan. Agenten implementerte en lokal løsning med serversesjon og testet både gyldige og ugyldige sesjoner.

Det jeg tok med meg, var at jeg må spørre hva appen faktisk gjør når en sesjon utløper eller oppheves. At skjemaet ser riktig ut og slipper inn en demobruker, dekker bare én del av oppgaven. Testene gir grunnlag for å beskrive hvordan den lokale demonstrasjonen fungerer. Offentlig drift med sensitive opplysninger ville krevd en egen vurdering.
Lagring, utkast og brukerflyt
Det jeg selv syntes var minst intuitivt, var lagringen. Appen skiller mellom historikken som lastes opp, lagrede dataversjoner, utkast og godkjente planer. Originalimporten beholdes, og begrunnede mengderettelser lagres som nye versjoner. Hvis problemet ligger i strukturen til filen, må brukeren rette selve CSV-filen. Fra et logistikkperspektiv er dette fornuftig. Det må være mulig å finne ut hvilke salgstall en plan bygde på, også etter at historikken er korrigert. Som bruker må man likevel forstå når man jobber i et utkast og når planen er lagret.

Veiledningen i appen ble derfor endret slik at det kom tydeligere fram hvilket datagrunnlag som var aktivt, og hva som skilte et utkast fra en godkjent plan. Rekkefølgen fram til eksport ble også gjort tydeligere. Det fikk meg til å tenke på design som mer enn hvordan grafene og siden ser ut. Hvor informasjonen står, har betydning for om planleggeren får den tidsnok til å ta et valg.

I en ny brukertest ville jeg bedt deltakeren godkjenne, gjenåpne og eksportere en plan uten hjelp. Da kunne jeg sett om personen selv forsto når planen var lagret, og hvilken versjon som ble eksportert.
3.2 Samarbeidsutfordringer
I samarbeidet med agenten var det krevende å gjøre en generell opplevelse som «lagringen er lite intuitiv» om til noe konkret å jobbe med. Det ble lettere å vurdere endringene da arbeidet ble knyttet til hva planleggeren skulle se om aktiv dataversjon, utkast og godkjenning. Tilbakemeldingen fra testpersonen var overordnet. Jeg fikk vite at oppgavene lot seg gjennomføre, men hadde lite å gå på når jeg skulle vurdere hvor i flyten veiledningen kunne bli bedre.
3.3 KI-spesifikke utfordringer
Jeg fikk ofte et ferdig forslag før jeg selv hadde prøvd flere måter å angripe problemet på. Det gjorde det lett å gå videre, særlig ved åpne spørsmål om forbedringer. Jeg kunne ha brukt agenten mer aktivt til å forklare flere mulige løsninger og deretter prøvd å begrunne mitt eget valg før jeg ba om kodeendringer.
4. Kritisk vurdering av KI sin påvirkning
4.1 Fordeler med KI-assistanse
Med KI kunne jeg bygge en mer omfattende app enn jeg tror jeg kunne ha gjennomført alene med den kodeforståelsen jeg hadde. Agenten kunne gå fra en beregning til nødvendige endringer i grensesnittet, testene og dokumentasjonen. Jeg fikk dermed brukt mer av logistikkfaget i prototypen og sett hvordan prognoser kan inngå i en faktisk planleggingsflyt.

Arbeidet med scenariobyttet viser et konkret bidrag til kvaliteten. Agenten undersøkte feilen og la til en regresjonstest som kan brukes ved senere endringer. Samtidig så jeg hvor lett det er å legge for mye i en melding om at alle testene består. Hvis testene mangler en bestemt brukerhandling, kan feilen fortsatt være der. Jeg må forstå hva som er kontrollert før jeg kan bruke resultatet som grunnlag for en vurdering.
4.2 Begrensninger og ulemper
Det samme gjelder min egen læring. Jeg kan forklare hvorfor vi sammenligner prognosemetodene på samme perioder, og hva MAE forteller meg som planlegger. Jeg trenger mer øvelse i å følge implementeringen og finne ut hvor jeg skal lete når en beregning eller visning gir et uventet svar. Tempoet gjorde det mulig å få mye på plass, og jeg merket at jeg også begynte å lene meg på agenten for forklaringer og feilsøking.

Mot slutten ba jeg om forslag til forbedringer fordi jeg ønsket en sterkere leveranse. Bestillingen var åpen, og jeg hadde verken beskrevet en konkret endring eller sagt hvordan jeg ville vurdere resultatet. Agenten foreslo blant annet en tydeligere arbeidsflyt og å vise grunnlaget for metodevalget tidligere. Det var gode innspill til appen. Fordi jeg ba om forslag før jeg selv satte opp alternativer, ble de også utgangspunktet for resten av arbeidet.

Når jeg ser tilbake, kunne jeg i større grad ha vurdert om tiden burde gå til en ny funksjon eller til å forstå, teste og forklare det vi allerede hadde. Ridge-tillegget viser hva det valget kan bety. Jeg fikk en ekstra metode å sammenligne, men måtte også bruke tid på vurdering, dokumentasjon og testing rett før innlevering. Neste gang ville jeg brukt briefen til å spørre hvilket behov en endring løser, hvor mye av appen den berører, og hvordan den skal kontrolleres innen fristen.
4.3 Sammenligning med og uten KI
Med samme tidsramme tror jeg at jeg uten agenten ville valgt CSV-import, én klassisk prognosemetode og en enkel visning av resultatet. Det ville gitt meg færre deler å holde styr på og bedre tid til å følge dataene i koden selv. Dataversjoner, scenarioer, godkjenning og eksport ville vært vanskeligere å få på plass, og jeg ville fått mindre erfaring med hvordan en plan kan dokumenteres og gjenfinnes.
4.4 Samlet vurdering
Alt i alt var KI en fordel for prosjektet. Jeg fikk prøve ut en mer helhetlig planleggingsprosess. For å få like mye igjen i form av egen kodeforståelse ville jeg lagt inn stopp underveis, der jeg selv forklarte hva som skjedde fra ett steg til det neste før jeg ba om nye funksjoner.
5. Etiske implikasjoner
5.1 Ansvar og eierskap
Når jeg leverer appen, har jeg ansvar for å forklare hva den gjør, hva som er prøvd, og hvor jeg fortsatt er usikker. Det gjelder også når agenten har skrevet det meste av koden. Hvis planfeltene viser gamle verdier, kan en planlegger ta en beslutning på feil grunnlag. I en logistikkprosess kan slike avgjørelser påvirke andre ledd. Derfor må påstandene mine om kvalitet og brukervennlighet bygge på konkrete kontroller.

Jeg har ikke gått gjennom alle rettigheter og lisenser knyttet til koden og tredjepartspakkene. Hvis løsningen skulle distribueres videre, ville jeg undersøkt vilkårene for pakkene og tatt vare på lisensopplysninger som må følge med. Det er en egen del av arbeidet med å gjøre en prototype klar til videre bruk.
5.2 Transparens
Det samme gjelder hvem som har gjort hva. Jeg bidro med fagstoff, utforming, avgrensning og oppfølging. Agenten skrev store deler av koden og bidro i arbeidet med å kontrollere den. Hvis jeg hadde utelatt den arbeidsfordelingen, ville leseren fått et feil bilde av hvilken kode jeg kan forklare og endre på egen hånd.

Jeg har skrevet refleksjonsnotatet med utgangspunkt i mine egne erfaringer fra prosjektet. Jeg brukte KI som sparringspartner for å utdype tankene mine og som støtte til struktur og formuleringer. Erfaringene, vurderingene og refleksjonene i notatet er mine egne.
5.3 Påvirkning på læring og kompetanse
Jeg kunne få store endringer gjort selv om jeg bare forsto deler av implementeringen. Det senker terskelen for å lage en prototype. Hvis jeg alltid bruker agenten på den måten, får jeg samtidig mindre trening i å lese koden, feilsøke og vurdere forslag på egen hånd. Det blir særlig tydelig hvis problemet dukker opp igjen og jeg må forklare det uten hjelp.
5.4 Arbeidsmarkedet
I logistikk kan KI gjøre det lettere for personer med fagkunnskap å prøve egne verktøy for beslutningsstøtte. Jeg tror det gjør det viktigere å kunne forklare hvilke data vi bygger på, hva prognosen sier, og når en plan bør justeres. I utviklingsarbeid ser jeg også en større plass for oppgaver som kravarbeid, gjennomgang og testing når det går fortere å få et første kodeforslag. Mitt eget mål er å kombinere logistikkforståelsen med nok teknisk kunnskap til å kunne vurdere forslagene og følge konsekvensene av en endring.
5.5 Datasikkerhet og personvern
Agenten fikk arbeide med prosjektkode, planleggingsdokumenter, syntetiske CSV-filer, tester og logger. KI-verktøy ble også brukt til nettleserprøver, kontroll mot den lokale SQLite-databasen og sammenligning av filer som faktisk ble lastet ned. Det er mer tilgang enn når jeg ber om råd i en samtale og selv velger hva jeg limer inn.

Salgsdataene i øvingsdatasettet er syntetiske og inneholder ingen reelle kundeopplysninger. Lokale databaser og miljøfiler er satt opp slik at Git ignorerer dem. Det reduserer faren for at de havner i kodebasen ved en feil. En agent med lesetilgang til prosjektmappen kan fremdeles ha tilgang til slike filer.

Appen bruker ikke et eksternt KI-API når den kjøres. Under utviklingen er spørsmålet hvilke filer agenten har tilgang til, og hvilke opplysninger verktøyet får se. Med reelle bedriftsdata ville jeg avklart dette før utviklingen startet og brukt syntetiske eller anonymiserte eksempler der det lot seg gjøre. Jeg ville gjort den samme vurderingen for logger og skjermbilder, som kan vise mer informasjon enn agenten trenger. Det er ikke gjennomført noen fullstendig sikkerhets- eller personvernrevisjon.
6. Teknologiske implikasjoner
6.1 Vedlikehold av KI-generert kode
Hvis noen skal endre appen senere, må de forstå sammenhengen mellom validering, prognose, scenario og godkjent plan. En oversikt over modulene er et godt sted å begynne. For å finne en feil må man også kunne følge hvilke data som kommer inn i en del av programmet, hva delen gjør med dem, og hvor de brukes videre.

Da Ridge ble lagt til, måtte modellen kobles til metodevalget, evalueringsvinduene og scenarioene. Opplysningene om modellen måtte følge den godkjente planen. Ved eksport skulle appen hente de lagrede mengdene uten å trene modellen på nytt. En utvikler som endrer prognosekoden senere, trenger derfor å vite hvilke deler som beregner nye tall, og hvilke deler som bare skal hente fram det som allerede er godkjent. Dokumentasjon om metode, innstillinger og dataversjon hjelper den som overtar prosjektet med å forstå tidligere planer.
6.2 Standarder og beste praksis
Etter ML-utvidelsen bestod 49 automatiserte tester. KI-verktøy ble også brukt til nettleserprøver og til å sammenligne alle tolv rader i en eksportert CSV med den lagrede planen. De kontrollene supplerer utprøvingen jeg og testpersonen gjorde. Regresjonstesten for scenariobyttet har en verdi utover det å øke antallet tester. Den viser hvilken feil som kan komme tilbake, og gir en senere utvikler et konkret tilfelle å undersøke.

En ren installasjon i et nytt miljø og en separat kildekopi ble prøvd for å se om appen fungerte uten databasen og pakkene som allerede var på utviklingsmaskinen. Under ML-arbeidet fikk den åpne serveren først en importfeil fordi en gammel prognosemodul fortsatt lå i minnet. Serveren fungerte etter omstart. Det fikk fram at jeg må ta med både koden, miljøet og den kjørende serveren når jeg leter etter årsaken til et problem.

Jeg ville derfor dokumentert oppstarten, prøvd den i et rent miljø og oppgitt hvilke versjoner og oppsett som faktisk er testet. En vellykket installasjon på utviklingsmaskinen forteller først og fremst at appen lar seg sette opp der.
6.3 Fremtidig utvikling
Ridge ble vurdert på de samme periodene og med samme feilmål som de klassiske metodene. Trening og standardisering brukte bare historikk fra før hvert prognosetidspunkt. En av kontrollene gikk ut på å endre senere observasjoner og se om en tidligere prognose endret seg. Hvis det hadde skjedd, kunne modellen ha fått informasjon planleggeren umulig kunne ha kjent da prognosen skulle lages.

Ridge hadde lavere MAE på alle fem syntetiske produktserier. Jeg ville brukt resultatet til å si hvordan metodene klarte seg på datasettet i oppgaven. Hvor godt Ridge fungerer på reelle data, er fortsatt åpent. Resultater for de klassiske metodene på de avsatte testperiodene var også vist før Ridge ble lagt inn. Det gjør det vanskelig å beskrive den siste sammenligningen som en blind ekstern validering.

MAE viser gjennomsnittlig absolutt prognosefeil i stykk. For en planlegger er det også viktig hvilken vei feilen går. En for lav plan kan gi mangel, mens en for høy plan kan binde kapital i varer. Det regnestykket gjør ikke appen. Brukeren kan selv velge metode og begrunne justeringer i enkeltuker. Høyt og lavt scenario er antakelser brukeren legger inn i planleggingen. Appen beregner ingen statistiske intervaller for dem, og den separate marginen dekker bare en del av det en sikkerhetslagerberegning ville krevd.

For framtidige prosjekter tror jeg utviklere vil bruke mer tid på å formulere krav, kontrollere hvilke data en løsning faktisk bruker, og vurdere hvordan kodeendringer slår ut for brukeren. Det er oppgaver jeg ville beholdt tett på utviklingen også når agenten gjør mye av kodingen.

Kontrast og visning av lange begrunnelser er forbedret. Jeg ville fortsatt undersøkt om hele flyten kan gjennomføres med bare tastatur, og hvordan den fungerer med skjermleser. De to kontrollene er ikke gjennomført i sin helhet.
7. Konklusjon og læring
7.1 Det viktigste jeg lærte
1. En tydelig avgrensning gjør det lettere å forstå sammenhengen mellom funksjonene jeg faktisk skal levere.
2. Når jeg bestemmer hva som skal være oppfylt før agenten starter, får jeg et bedre grunnlag for å vurdere resultatet.
3. En prognose må kontrolleres hele veien fra beregning til visning og lagring hvis den skal fungere som beslutningsstøtte.
4. Jeg kan få på plass ny funksjonalitet raskt med KI. For å lære av den må jeg sette av tid til å prøve den selv og forklare hvordan den virker.
7.2 Hva jeg ville gjort annerledes
Jeg ville startet med å få én prognose helt fra CSV-import til lagret plan. Før jeg utvidet, ville jeg gått gjennom koden og forsøkt å forklare hvordan tallene flyttes mellom stegene. Jeg ville også tatt stilling til ML tidligere, slik at jeg kunne planlegge tiden til modellforståelse, testing og refleksjon.

Jeg ville dokumentert brukertesten bedre. Tilbakemeldingen var at personen kom gjennom oppgavene og at det gikk fint. Jeg satt igjen med lite informasjon om hvor deltakeren nølte, trengte hjelp eller brukte mest tid. Neste gang ville jeg gitt testpersonen konkrete oppgaver og skrevet ned hva personen faktisk gjorde, særlig ved godkjenning, gjenåpning og eksport.
7.3 Anbefalinger
Jeg ville rådet andre studenter til å gi KI én avgrenset oppgave først. Prøv løsningen, forklar hva den gjør med egne ord og behold prompten og begrunnelsen for valget. Når appen får flere deler som virker sammen, er det verdt å prøve hele brukerhandlingen i nettleseren, også når de automatiserte testene består.
7.4 Personlig refleksjon
Jeg er mest fornøyd med å ha brukt logistikkfaget til å utvikle noe jeg kunne prøve i praksis. Jeg har fått et bedre bilde av hvordan jeg kan bidra med faglige krav og utforming i et utviklingsprosjekt. Jeg har også sett konkret hvor jeg trenger å bli bedre. Det neste jeg vil kunne gjøre mer selvstendig, er å følge salgstallene fra import gjennom beregningen og fram til den lagrede planen, og forklare hvor jeg ville undersøkt saken hvis tallene ikke stemte.
8. Vedlegg
Prosjektloggene oppsummerer arbeidet. Arkitekturbeskrivelsen ble skrevet etter at mye av funksjonaliteten var på plass.
- Produktbrief med datert ML-tillegg
- Beviskart: krav, beslutninger, kode og tester
- Spesifikasjon og retting av gamle planfelt
- Forbedring av arbeidsflyt og metodepresentasjon
- ML-spesifikasjon og gjennomgang
- Modellkontrakt, resultater og begrensninger
- ML-logg med installasjon, tester og faktisk eksport
- Arkitektur og modulansvar
- Avgrenset tilgjengelighetskontroll
- Kodebase, oppstart og brukerveiledning
Ordantall i del 1–7 Omtrent 3760 ord.