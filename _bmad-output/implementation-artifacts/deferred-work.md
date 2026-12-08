- source_spec: `spec-innlogging-planlegger.md`
  summary: Bekreft innlogging og faktisk datasett-nedlasting manuelt i nettleser.
  evidence: Nettleserverktøyet stoppet fordi aktuell URL ikke kunne fastslås sikkert. En mulig feil i rendering/klikk/nedlasting er ikke bekreftet (mulig medium). AppTest og dekoding av lenken kan kontrollere data, men en nettleserprøve må bekrefte fil og filnavn ved faktisk nedlasting.

- source_spec: `spec-planeksport.md`
  summary: Bekreft faktisk nedlasting av godkjent plan og visuell brukerflyt i nettleser.
  evidence: Browser host er utilgjengelig 8. desember 2026. HTML-lenke, filnavn, tolv eksakte mengder og sesjonskontroll testes automatisk; faktisk nedlastingsatferd og smal skjerm/temaer må fortsatt prøves manuelt (mulig medium, ikke bekreftet feil).
