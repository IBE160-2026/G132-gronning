# Innlogging med én planleggerrolle

## 2026-11-14 kl. 13:00 — Vsalte

### Oppgave
Brukeren ba om å gjennomføre anbefalt neste steg: lokal demoinnlogging,
én planleggerrolle, utlogging og tilgangskontroll.

### Plan
- Undersøk app, lagring, tester og eksisterende planleggingsgrunnlag.
- Skriv [implementasjonsspesifikasjon](../../../_bmad-output/implementation-artifacts/spec-innlogging-planlegger.md)
  gjennom BMad Build før sikkerhetsgrensen implementeres.

### Resultat
Opprettet spesifikasjon med status draft og route dispatch. Planen dekker
lokale passordhasher, demobruker, serverstyrte sesjoner, innloggingsport før
data-/databasebruk, utlogging og nødvendige regresjons-/tilgangstester.
Datasett-nedlasting inngår i tilgangsgrensen. Ingen kode eller kontoer er
endret, og ingen tester er kjørt i denne planleggingsøkten.

`technology.md` i arkitekturmappen beskriver Pytagoras Website V2, ikke denne
Streamlit-appen. Den brukes derfor ikke som arkitekturgrunnlag for innlogging.
BMad Build checkpoint 1 krever at den konkrete spesifikasjonen godkjennes
før implementasjon; neste steg er brukerens valg ved dette kontrollpunktet.

### Åpne punkter
- Godkjenne spesifikasjon og implementere innlogging; eksisterende punkt om
  innlogging og sporbar godkjenning i issues.md er fortsatt åpent.

## 2026-11-17 kl. 17:48 — Vsalte

### Oppgave
Brukeren godkjente spesifikasjonen og ba om å fortsette implementasjonen.

### Plan
- Implementer godkjent spesifikasjon med BMad Build.
- Kontroller diff, alle akseptkriterier og testmatrisen, og kjør tre
  uavhengige gjennomganger før lokal commit.

### Resultat
Implementert i commit `2f9d083`: lokal demobruker og konfigurert konto,
saltede PBKDF2-passordhasher, serverstyrt planleggersesjon, åtte timers utløp,
forsøksbegrensning og utlogging. Appen stopper før data/databasebruk uten
gyldig tilgang. Datasett-nedlasting bruker en CSV-data-URI uten separat
offentlig mediaadresse. Serverkonfigurasjonen binder lokal kjøring til
localhost. Brukerveiledning, brief og prosjektplan er oppdatert.

Alle 28 tester bestod i avsluttende komplett kjøring (21,297 sekunder).
Kontrollene dekker feil/tomme opplysninger, ukjent bruker med riktig
passord, lokal konfigurasjonsfeil, forsøksbegrensning, utløp, falske tokens,
tilbakekalling, separate økter, samtidighet, original/rettet CSV og eksisterende
appfunksjoner. `git diff --check` bestod. Tre uavhengige kontrollagenter
gjennomgikk kode, kanttilfeller og testdekning. Bekreftede funn ble rettet;
alle vurderinger er ført i spesifikasjonens Review Triage Log.

Nettleserprøven ble stoppet av verktøyet fordi aktuell URL ikke kunne
fastslås sikkert. Ingen videre UI-handlinger ble forsøkt. AppTest og
dekoding av lenken bekrefter dataflyt, CSV-bytes og filnavn, men faktisk
klikk/nedlasting i nettleser er ikke bekreftet. Ingen push utført.

### Åpne punkter
- Manuell prøve av innlogging, utlogging og faktisk datasett-nedlasting;
  registrert i issues.md og deferred-work.md.
- Sporbar godkjenning og planeksport er fortsatt eksisterende åpne oppgaver.
