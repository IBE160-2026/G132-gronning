# Leveringskontroll 13. desember 2026

## Oppgave og plan

Ferdigstill appen innen 14. desember, deretter personlig refleksjonsrapport
som Markdown til WISEflow 15. desember. Registrer brukerens testresultat,
kjør sluttkontroll og samle leveringskrav.

## Resultat

Brukeren bekrefter at en annen person gjennomførte alle testoppgavene og
at det gikk fint. Skjemaet var ikke forstått og var fortsatt tomt; det er
nå fylt med den rapporterte statusen uten å dikte observasjoner eller hjelp.

42 tester bestod på 71,610 sekunder. Første kjøring i sandkassen ble
hindret av Temp-tilgang. Første eskalerte kjøring hadde 41 beståtte tester
og ett oppstartstidsavbrudd etter tre sekunder. De tre innloggingstestene
bestod ved ny kjøring, deretter hele samlingen uten kodeendringer.
`pip check` rapporterte ingen ødelagte avhengigheter, lokal helseadresse
svarte `ok`, og diffkontroll bestod. Ingen appkode er endret.

Faglærerens melding er gjengitt som leveringskrav i leveringskontroll.md:
GitHub-kode, automatisk tag 15. desember, personlig `.md` i WISEflow,
70/30 vekting, ingen publisert nettside nødvendig og ingen API-nøkler
skal lastes opp. Appen trenger ingen slike nøkler.

## Åpne punkter

Hele den opprinnelige faglige kriterielisten er ikke oppgitt i meldingen;
avtalt v1-omfang er kartlagt, men faglærers godkjenning av omfangsendringen
påstås ikke. Rapportens personlige innhold må innhentes fra studenten.
Fristklokkeslett og eventuelle lengdekrav må sjekkes i WISEflow.

## Ferdigstilling etter sensorveiledningen

Brukeren ba om alt leveringsarbeid uten refleksjonsnotatet. Leste den
lokale sensorveiledningen (sju sider). Bevarte technology.md som tydelig
merket ekstern referanse og dokumenterte Frilufts faktiske arkitektur
fra kildekoden. To uavhengige gjennomganger og arkitekturlint gjennomført;
en presisering av modulavhengigheter ble innarbeidet.

README har oversikt over moduler, lenker til krav/arkitektur/prosess/tester
og konkrete eksempler på avgrensning og korrigering av KI-assistert arbeid.
Historiske logger er ikke framstilt som ordrette prompts. Utdaterte status-
formuleringer om manuell kontroll er oppdatert.

Ren prøve: nytt Python 3.14.7-miljø, pip install fra requirements.txt,
committet kildekopi uten lokal database. Installerte Streamlit 1.68.0,
pandas 3.1.2 og Altair 6.4.0. Alle 42 tester bestod på 48,828 sekunder,
pip check var ren, og Streamlit svarte ok på 127.0.0.1:8502.
Testserveren ble stoppet etter prøven. Eksisterende app ble ikke stoppet.
Dette er samme Windows-maskin, ikke en ren maskin eller ny visuell prøve.

Ingen lokale miljøer/databaser/byggeartefakter er sporet i Git. Et avgrenset
historikksøk etter vanlige nøkkelformater og private nøkkelblokker ga ingen
treff. Dette er ikke en fullstendig sikkerhetsrevisjon. tmp/ ignoreres.
Ingen appkode eller refleksjonsnotat er endret.
