# Arkitekturgjennomgang: grenser og faktisk kode

Kontrollert 13. desember 2026 mot auth.py, auth_ui.py, plans.py,
storage.py, plan_storage.py, plan_export.py og plan_ui.py.

Ingen vesentlig motstrid i AD-1–AD-4 funnet. Originalimport, nye UUID-er,
rettelsesforelder, serverbygget snapshot, validert godkjenner, eksport fra
snapshot og prosesslokale sesjoner samsvarer med implementasjonen.

Én liten presisering anbefales i avhengighetsdiagrammet: `storage.py`
importerer `sales_data.validate_csv`, `plan_storage.py` importerer
`plans.require_identity`, og `plans.py` importerer `auth`. Diagrammet
viser foreløpig bare UI → logikk og UI → lagring. Dersom pilene skal være
en komplett regel for tillatte avhengigheter, må lagring → domenelogikk
og planlogikk → auth vises eller uttrykkelig tillates i teksten.

Ingen krav om nye funksjoner eller omlegging av appen følger av dette.
