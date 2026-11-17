from unittest.mock import patch
from auth import DEMO_USERNAME, DEMO_PASSWORD

def login(app):
    app.text_input[0].set_value(DEMO_USERNAME)
    app.text_input[1].set_value(DEMO_PASSWORD)
    next(b for b in app.button if b.label == 'Logg inn').click().run()
    return app


def isolate_demo_auth(test):
    environment = patch.dict('os.environ', {
        'FORECAST_AUTH_MODE': 'demo',
        'FORECAST_AUTH_USERNAME': '',
        'FORECAST_AUTH_PASSWORD_HASH': '',
    })
    environment.start()
    test.addCleanup(environment.stop)
