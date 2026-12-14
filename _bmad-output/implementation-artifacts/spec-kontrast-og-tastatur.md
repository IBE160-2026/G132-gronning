---
title: 'Kontrast og tastaturkontroll før levering'
type: 'chore'
created: '2026-12-13'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent">

## Intent

Kontroller tastaturbetjening av planflyten og lesing av lang begrunnelse på
smal skjerm. Rett konkret svak kontrast i forklaringstekst i lyst tema.
Dokumenter målte/beregnede fargepar, faktiske manuelle prøver og grenser.
Ingen påstand om full WCAG- eller skjermlesergodkjenning, ingen nye
prognosefunksjoner og ingen endring i refleksjonsnotatet.

</frozen-after-approval>

## Implementation Notes

Kilden StreamlitMarkdown i installert Streamlit 1.67.0 setter caption-opacity
til opacities.secondary, som er 0,6. Skjermprøven viser dempet tekst rundt
gråverdi 128–140 på hvitt; JPEG/kantutjevning gjør dette til indikasjon,
ikke en eksakt CSS-måling. Konfigurer eksplisitte tekst-/bakgrunnsfarger
for lyst og mørkt tema og beregn kontrast for opak tekst og 60 %-tekst.
Ingen nye appavhengigheter. Temaene beholdes som lyst og mørkt.

Lang testbegrunnelse er faktisk vist i begge temaer ved omtrent 530 piksler.
Tastatur: datagrunnlag, lagret kilde, scenario, prosentfelt, ukejustering,
begrunnelse, bekreftelse og godkjenning prøvd. To godkjenninger ble opprettet
under prøven; begge er syntetiske testplaner og beholdes. Gjenåpning/valg
med tastatur var ikke pålitelig i denne automatiserte prøven; mus ble brukt
for langtekstkontrollen. Ikke merk hele flyten som tastaturgodkjent.

Ferdigstilt 14. desember: tre tilgangstester bestod på 3,956 sekunder,
konfigurasjonen ble lest med Streamlits config-API, kontrastskriptet og
referansepar 21:1/1:1 bestod. Visuell kontroll av lyst tema gjentatt.
Skriptet krever den kildekontrollerte Streamlit-versjonen 1.67.0 og stopper
ved andre versjoner for å unngå en uverifisert opasitetsforutsetning.
Samlet tastaturflyt og skjermleserprøve er fortsatt åpent arbeid i
`deferred-work.md`; kontrolloppgaven er avsluttet med dokumenterte grenser.

## Review Triage Log

- medium, patch: Hardkodet opasitet med åpent Streamlit-intervall kunne gi
  feilaktig trygghet ved oppdatering. Lagt til eksplisitt versjonskontroll;
  andre versjoner stopper med beskjed om ny kildekontroll.
- low, patch: Tastaturprøven manglet reproduksjonstrinn. Dokumentert taster,
  siste sikre fokus på godkjenningsknappen og Ctrl+F/Escape-usikkerheten.
  Ingen bekreftet feil i appens tastaturbetjening; full prøve står åpen.
- low, patch: Status var fortsatt in-progress under sluttkontrollen.
  Satt done etter gjennomgang og dokumentert gjenværende kontrollarbeid.
