"""Innlogget godkjenning, nye utkast og uavhengig gjenåpning."""
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest
from auth_helpers import isolate_demo_auth, login
from plan_storage import PlanStore
from storage import DatasetStore

ROOT = Path(__file__).resolve().parents[1]


def button(app, label):
    return next(b for b in app.button if b.label == label)


class PlanViewTest(unittest.TestCase):
    def setUp(self):
        isolate_demo_auth(self)
        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / 'test.db'
        env = patch.dict('os.environ', {'FORECAST_DB_PATH': str(self.path)})
        env.start()
        self.addCleanup(env.stop)

    def app(self):
        return login(AppTest.from_file(str(ROOT / 'app.py')).run())

    def test_approval_adjustment_reopen_and_new_selection(self):
        app = self.app()
        self.assertFalse(any(b.label == 'Godkjenn og lagre planen' for b in app.button))
        button(app, 'Lagre datasettet').click().run()
        self.assertFalse(app.exception)
        preview = next(f.value for f in app.dataframe if 'Avrundet mengde' in f.value.columns)
        week = preview.iloc[0]['Uke']
        quantity = int(preview.iloc[0]['Endelig mengde']) + 10
        app.number_input(key=f'plan_quantity_{week}').set_value(quantity).run()
        self.assertTrue(app.error)
        self.assertTrue(button(app, 'Godkjenn og lagre planen').disabled)
        invalid_preview = next(f.value for f in app.dataframe if 'Avrundet mengde' in f.value.columns)
        self.assertEqual(invalid_preview.iloc[0]['Endelig mengde'], quantity)
        self.assertEqual(invalid_preview.iloc[0]['Ukejustering'], 10)
        app.text_input(key=f'plan_reason_{week}').set_value('Kampanje').run()
        app.checkbox(key='plan_confirm').check().run()
        app.text_input(key=f'plan_reason_{week}').set_value('Kontrollert kampanje').run()
        self.assertFalse(app.checkbox(key='plan_confirm').value)
        app.checkbox(key='plan_confirm').check().run()
        button(app, 'Godkjenn og lagre planen').click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any('godkjent og lagret' in message.value for message in app.success))
        token = app.session_state['_auth_token']
        plans = PlanStore(DatasetStore(self.path)).list_plans(token)
        self.assertEqual(len(plans), 1)
        self.assertEqual(plans[0]['weeks'][0]['quantity'], quantity)
        app.selectbox(key='selected_scenario').select('Høy').run()
        self.assertFalse(app.checkbox(key='plan_confirm').value)
        self.assertEqual(app.text_input(key=f'plan_reason_{week}').value, '')
        self.assertNotEqual(app.number_input(key=f'plan_quantity_{week}').value, quantity)
        app.checkbox(key='plan_confirm').check().run()
        button(app, 'Godkjenn og lagre planen').click().run()
        self.assertEqual(len(PlanStore(DatasetStore(self.path)).list_plans(token)), 2)
        reopened = self.app()
        reopened.selectbox(key='saved_plan').select(plans[0]['id']).run()
        button(reopened, 'Åpne godkjent plan').click().run()
        table = next(f.value for f in reopened.dataframe if 'Endelig mengde' in f.value.columns and 'Begrunnelse' in f.value.columns)
        self.assertEqual(table.iloc[0]['Endelig mengde'], quantity)
        upload = BytesIO(b'product_id,week_start,quantity_sold,unit\nX,2024-01-01,2,units\n')
        upload.name = 'short.csv'
        with patch('streamlit.file_uploader', return_value=upload):
            reopened.run()
            self.assertFalse(reopened.exception)
            self.assertTrue(any('Endelig mengde' in f.value.columns and 'Begrunnelse' in f.value.columns for f in reopened.dataframe))
            self.assertFalse(any(b.label == 'Godkjenn og lagre planen' for b in reopened.button))

    def test_database_error_shown_without_success(self):
        import sqlite3
        app = self.app()
        button(app, 'Lagre datasettet').click().run()
        app.checkbox(key='plan_confirm').check().run()
        with patch('plan_storage.PlanStore._insert', side_effect=sqlite3.OperationalError('låst')):
            button(app, 'Godkjenn og lagre planen').click().run()
        self.assertFalse(app.exception)
        self.assertTrue(app.error)
        self.assertFalse(any('godkjent og lagret' in message.value for message in app.success))

    def test_non_default_percentages_preview_and_persistence(self):
        from decimal import Decimal, ROUND_HALF_UP
        app = self.app()
        button(app, 'Lagre datasettet').click().run()
        app.number_input(key='high_pct').set_value(25.0)
        app.number_input(key='low_pct').set_value(35.0)
        app.number_input(key='margin_pct').set_value(15.0).run()
        for scenario, multiplier in [('Høy', Decimal('1.25')), ('Lav', Decimal('0.65'))]:
            with self.subTest(scenario=scenario):
                app.selectbox(key='selected_scenario').select(scenario).run()
                # Et tidligere åpnet snapshot vises først; utkastet vises sist.
                preview = [f.value for f in app.dataframe if 'Avrundet mengde' in f.value.columns][-1]
                self.assertEqual(len(preview), 12)
                expected = [int((Decimal(str(value)) * multiplier * Decimal('1.15')).quantize(
                    Decimal('1'), rounding=ROUND_HALF_UP)) for value in preview['Uavrundet prognose']]
                self.assertEqual(preview['Avrundet mengde'].tolist(), expected)
                self.assertEqual(preview['Endelig mengde'].tolist(), expected)
                app.checkbox(key='plan_confirm').check().run()
                button(app, 'Godkjenn og lagre planen').click().run()
                self.assertFalse(app.exception)
                saved = next(p for p in PlanStore(DatasetStore(self.path)).list_plans(
                    app.session_state['_auth_token']) if p['scenario'] == scenario)
                self.assertEqual((saved['high_pct'], saved['low_pct'], saved['margin_pct']), (25.0, 35.0, 15.0))
                self.assertEqual(len(saved['weeks']), 12)
                self.assertEqual([row['quantity'] for row in saved['weeks']], expected)

    def test_product_method_percent_and_source_reset_adjustments(self):
        app = self.app()
        button(app, 'Lagre datasettet').click().run()
        def customize():
            table = next(f.value for f in app.dataframe if 'Avrundet mengde' in f.value.columns)
            week = table.iloc[0]['Uke']
            app.number_input(key=f'plan_quantity_{week}').set_value(int(table.iloc[0]['Avrundet mengde']) + 1)
            app.text_input(key=f'plan_reason_{week}').set_value('Endring').run()
            app.checkbox(key='plan_confirm').check().run()
            return week
        def assert_reset(week):
            self.assertFalse(app.exception)
            self.assertEqual(app.text_input(key=f'plan_reason_{week}').value, '')
            self.assertFalse(app.checkbox(key='plan_confirm').value)
            table = next(f.value for f in app.dataframe if 'Avrundet mengde' in f.value.columns)
            self.assertEqual(table.iloc[0]['Endelig mengde'], table.iloc[0]['Avrundet mengde'])
        week = customize()
        import pandas as pd
        product = pd.read_csv(ROOT / 'data/synthetic/products.csv').product_id.iloc[1]
        app.selectbox(key='selected_product').select(product).run()
        assert_reset(week)
        week = customize()
        app.selectbox(key='scenario_method').select_index(1).run()
        assert_reset(week)
        week = customize()
        app.number_input(key='margin_pct').set_value(20.0).run()
        assert_reset(week)
        week = customize()
        # Et mellomliggende kort, ulagret datasett må også forkaste endringene.
        upload = BytesIO(b'product_id,week_start,quantity_sold,unit\nX,2024-01-01,2,units\n')
        upload.name = 'short.csv'
        with patch('streamlit.file_uploader', return_value=upload):
            app.run()
        app.run()
        assert_reset(week)
