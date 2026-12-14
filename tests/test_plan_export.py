"""Eksporten følger lagret godkjenning og krever gyldig sesjon."""
import base64
import csv
from io import StringIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest
from auth import service, SESSION_SECONDS
from auth_helpers import isolate_demo_auth, login
from plan_export import export_plan, FIELDS
from plan_storage import PlanStore
from storage import DatasetStore
from forecasting import ML_METHOD

ROOT = Path(__file__).resolve().parents[1]


def button(app, label):
    return next(b for b in app.button if b.label == label)


class PlanExportTest(unittest.TestCase):
    def setUp(self):
        isolate_demo_auth(self)

    def test_complete_flow_exports_saved_quantities_after_draft_change_and_logout(self):
        with TemporaryDirectory() as directory, patch.dict('os.environ', {
                'FORECAST_DB_PATH': str(Path(directory) / 'test.db')}):
            app = login(AppTest.from_file(str(ROOT / 'app.py')).run())
            self.assertFalse(any('download="plan-' in m.value for m in app.markdown))
            app.selectbox(key='scenario_method').select(ML_METHOD).run()
            button(app, 'Lagre datasettet').click().run()
            preview = next(f.value for f in app.dataframe if 'Avrundet mengde' in f.value.columns)
            week = preview.iloc[0]['Uke']
            app.number_input(key=f'plan_quantity_{week}').set_value(321)
            app.text_input(key=f'plan_reason_{week}').set_value('Kampanje').run()
            app.checkbox(key='plan_confirm').check().run()
            button(app, 'Godkjenn og lagre planen').click().run()
            self.assertFalse(app.exception)
            self.assertTrue(any('download="plan-' in m.value for m in app.markdown))
            store = PlanStore(DatasetStore(Path(directory) / 'test.db'))
            token = app.session_state['_auth_token']
            saved = store.list_plans(token)[0]
            self.assertEqual(saved['method'], ML_METHOD)
            self.assertEqual(saved['parameters']['training_samples'], 100)
            app.selectbox(key='scenario_method').select('Sesongnaiv').run()
            app.selectbox(key='selected_scenario').select('Høy').run()
            button(app, 'Logg ut').click().run()
            self.assertFalse(any('download="plan-' in m.value for m in app.markdown))
            app = login(AppTest.from_file(str(ROOT / 'app.py')).run())
            app.selectbox(key='saved_plan').select(saved['id']).run()
            button(app, 'Åpne godkjent plan').click().run()
            app.number_input(key='margin_pct').set_value(75.0).run()
            self.assertFalse(app.exception)
            link = next(m.value for m in app.markdown if 'download="plan-' in m.value)
            self.assertIn(f'download="plan-{saved["id"]}.csv"', link)
            encoded = re.search(r'href="data:text/csv;base64,([A-Za-z0-9+/=]+)"', link).group(1)
            content = base64.b64decode(encoded, validate=True)
            token = app.session_state['_auth_token']
            with patch('plans.forecast', side_effect=AssertionError('Eksport skal ikke beregne')):
                self.assertEqual(content, export_plan(store, saved['id'], token))
            reader = csv.DictReader(StringIO(content.decode('utf-8')))
            rows = list(reader)
            self.assertEqual(reader.fieldnames, list(FIELDS))
            self.assertEqual(len(rows), 12)
            self.assertEqual([int(r['approved_quantity']) for r in rows],
                             [w['quantity'] for w in saved['weeks']])
            self.assertEqual(rows[0]['approved_quantity'], '321')
            self.assertEqual([r['week_start'] for r in rows], [w['week_start'] for w in saved['weeks']])
            for row in rows:
                for field in ('product_id', 'unit', 'scenario', 'dataset_id'):
                    self.assertEqual(row[field], saved[field])
                self.assertEqual(row['plan_id'], saved['id'])
            self.assertFalse(app.get('download_button'))
            for invalid in (None, 'forged'):
                with self.assertRaises(ValueError):
                    export_plan(store, saved['id'], invalid)
            with patch.object(service, 'clock', return_value=service.clock() + SESSION_SECONDS):
                with self.assertRaises(ValueError):
                    export_plan(store, saved['id'], token)
                with patch('plan_storage.PlanStore') as plan_access:
                    app.run()
                    self.assertFalse(app.exception)
                    self.assertFalse(any('data:text/csv' in m.value for m in app.markdown))
                    plan_access.assert_not_called()
            app = login(app)
            app.selectbox(key='saved_plan').select(saved['id']).run()
            button(app, 'Åpne godkjent plan').click().run()
            token = app.session_state['_auth_token']
            service.revoke(token)
            with patch.object(store.datasets, 'connect') as database:
                with self.assertRaises(ValueError):
                    export_plan(store, saved['id'], token)
                database.assert_not_called()
            with patch('plan_storage.PlanStore') as plan_access:
                app.run()
                self.assertFalse(app.exception)
                self.assertFalse(any('data:text/csv' in m.value for m in app.markdown))
                plan_access.assert_not_called()

    def test_csv_quoting_preserves_product_id(self):
        from unittest.mock import Mock
        for product_id in ('Tur, "blå"\nmodell', 'Tur\rmodell'):
            with self.subTest(product_id=product_id):
                snapshot = dict(id='plan', dataset_id='source', product_id=product_id,
                                unit='units', scenario='Høy', weeks=[dict(week_start='2026-01-05', quantity=12)])
                store = Mock()
                store.get.return_value = snapshot
                result = export_plan(store, 'plan', 'token')
                rows = list(csv.DictReader(StringIO(result.decode('utf-8'), newline='')))
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]['product_id'], product_id)
                self.assertEqual(rows[0]['approved_quantity'], '12')
                store.get.assert_called_once_with('plan', 'token')
