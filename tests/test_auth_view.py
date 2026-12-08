import base64
import re
from storage import DatasetStore
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from auth_helpers import login, isolate_demo_auth
from auth import service

ROOT = Path(__file__).resolve().parents[1]

class AuthViewTest(unittest.TestCase):
    def setUp(self):
        isolate_demo_auth(self)

    def app(self):
        return AppTest.from_file(str(ROOT/'app.py')).run()

    def test_anonymous_invalid_and_logout_do_not_access_data(self):
        with patch('pandas.read_csv') as read, patch('storage.DatasetStore') as store, patch('forecasting.forecast') as forecast, patch('scenarios.calculate_scenarios') as scenarios, patch('plan_storage.PlanStore') as plans:
            app = self.app()
            app.button[0].click().run()
            self.assertTrue(app.error)
            self.assertFalse(app.exception)
            app.text_input[0].set_value('unknown')
            app.text_input[1].set_value('wrong')
            app.button[0].click().run()
            self.assertTrue(app.error)
            self.assertFalse(app.exception)
            for operation in (read,store,forecast,scenarios,plans): operation.assert_not_called()
            self.assertFalse(app.dataframe)
            self.assertFalse(any('data:text/csv' in m.value for m in app.markdown))

    def test_login_logout_and_separate_browser(self):
        with TemporaryDirectory() as directory, patch.dict('os.environ',{'FORECAST_DB_PATH':str(Path(directory)/'test.db')}):
            app = login(self.app())
            self.assertFalse(app.exception)
            self.assertTrue(app.dataframe)
            token = app.session_state['_auth_token']
            next(b for b in app.button if b.label=='Lagre datasettet').click().run()
            store = DatasetStore(Path(directory)/'test.db')
            original = app.session_state['active_dataset_id']
            def assert_download(version):
                link = next(m.value for m in app.markdown if 'data:text/csv;base64,' in m.value)
                encoded = re.search(r'href="data:text/csv;base64,([A-Za-z0-9+/=]+)"', link).group(1)
                self.assertEqual(base64.b64decode(encoded, validate=True), store.get(version)['csv'])
                self.assertIn(f'download="dataset-{version}.csv"', link)
            assert_download(original)
            import pandas as pd
            from io import BytesIO
            row = pd.read_csv(BytesIO(store.get(original)['csv'])).iloc[0]
            corrected = store.correct_quantity(original, row.product_id, row.week_start,
                                               int(row.quantity_sold) + 1, 'Test')
            app.run()
            app.selectbox(key='saved_version').select(corrected)
            next(b for b in app.button if b.label == 'Åpne valgt versjon').click().run()
            self.assertEqual(app.session_state['active_dataset_id'], corrected)
            assert_download(corrected)
            self.assertFalse(app.get('download_button'))
            separate = self.app()
            self.assertFalse(separate.dataframe)
            with patch('pandas.read_csv') as read, patch('storage.DatasetStore') as store, patch('forecasting.forecast') as forecast:
                next(b for b in app.button if b.label=='Logg ut').click().run()
                self.assertFalse(app.exception)
                for operation in (read,store,forecast): operation.assert_not_called()
            self.assertFalse(app.dataframe)
            self.assertNotIn(token, service._sessions)
            self.assertNotIn('active_dataset_id',app.session_state)
            app.session_state['_auth_token'] = token
            app.run()
            self.assertFalse(app.dataframe)

    def test_expired_forged_and_incomplete_config_block_all_operations(self):
        from auth import SESSION_SECONDS
        with TemporaryDirectory() as directory, patch.dict('os.environ', {'FORECAST_DB_PATH': str(Path(directory)/'test.db')}):
            app = login(self.app())
            self.assertTrue(app.dataframe)
            now = service.clock()
            with patch.object(service, 'clock', return_value=now + SESSION_SECONDS), patch('pandas.read_csv') as read, patch('storage.DatasetStore') as store, patch('forecasting.forecast') as forecast, patch('scenarios.calculate_scenarios') as scenario:
                app.run()
                self.assertFalse(app.dataframe)
                self.assertFalse(app.exception)
                for operation in (read, store, forecast, scenario): operation.assert_not_called()
            app.session_state['_auth_token'] = 'forged'
            with patch('pandas.read_csv') as read, patch('storage.DatasetStore') as store:
                app.run()
                self.assertFalse(app.dataframe)
                read.assert_not_called()
                store.assert_not_called()
            with patch.dict('os.environ', {'FORECAST_AUTH_MODE': 'local', 'FORECAST_AUTH_USERNAME': '', 'FORECAST_AUTH_PASSWORD_HASH': ''}), patch('pandas.read_csv') as read, patch('storage.DatasetStore') as store:
                app.run()
                self.assertTrue(app.error)
                self.assertFalse(app.text_input)
                read.assert_not_called()
                store.assert_not_called()
