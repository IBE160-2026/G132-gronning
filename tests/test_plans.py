"""Håndregning, tilgangskontroll og varige, atomiske snapshot."""
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from auth import DEMO_PASSWORD, DEMO_USERNAME, SESSION_SECONDS, load_account, service
from auth_helpers import isolate_demo_auth
from forecasting import METHODS, ML_METHOD
from plan_storage import PlanStore
from plans import approve_plan, build_draft
from storage import DatasetStore


class PlansTest(unittest.TestCase):
    def setUp(self):
        isolate_demo_auth(self)
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'test.db'
        self.datasets = DatasetStore(self.path)
        # 52 weeks, last four sum to 42: forecast 10.5, half-up = 11.
        quantities = [10] * 48 + [10, 10, 11, 11]
        content = 'product_id,week_start,quantity_sold,unit\n' + ''.join(
            f'X,{date(2024, 1, 1) + timedelta(weeks=i)},{q},units\n' for i, q in enumerate(quantities))
        self.version = self.datasets.save_original(content.encode(), 'Test')
        self.store = PlanStore(self.datasets)
        self.token = service.login(DEMO_USERNAME, DEMO_PASSWORD, load_account())
        self.addCleanup(lambda: service.revoke(self.token))
        self.choices = dict(dataset_id=self.version, product_id='X', product_name='Testprodukt', method=METHODS[0])

    def test_hand_calculated_rounding_scenario_and_margin(self):
        normal = build_draft(self.datasets, **self.choices)
        self.assertEqual(len(normal['weeks']), 12)
        row = normal['weeks'][0]
        self.assertEqual((row['forecast'], row['rounded'], row['quantity']), (10.5, 11, 11))
        self.assertEqual(row['week_start'], '2024-12-30')
        high = build_draft(self.datasets, **self.choices, scenario='Høy', high_pct=100, margin_pct=50)
        row = high['weeks'][0]
        self.assertEqual((row['scenario'], row['margin'], row['planned'], row['rounded']), (21, 10.5, 31.5, 32))
        low = build_draft(self.datasets, **self.choices, scenario='Lav', low_pct=100)
        self.assertEqual(low['weeks'][0]['quantity'], 0)
        for method in METHODS:
            choices = dict(self.choices, method=method)
            self.assertTrue(build_draft(self.datasets, **choices)['parameters'])

    def test_invalid_adjustments_are_atomic_and_aggregated(self):
        weeks = build_draft(self.datasets, **self.choices)['weeks']
        for value in (-1, 1.5, float('inf'), float('nan'), True, '12', None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                approve_plan(self.store, self.token, **self.choices,
                             adjustments={weeks[0]['week_start']: {'quantity': value, 'reason': 'Test'}})
        invalid = {row['week_start']: {'quantity': 12, 'reason': '  '} for row in weeks[:2]}
        with self.assertRaises(ValueError) as error:
            approve_plan(self.store, self.token, **self.choices, adjustments=invalid)
        self.assertIn(weeks[0]['week_start'], str(error.exception))
        self.assertIn(weeks[1]['week_start'], str(error.exception))
        self.assertEqual(self.store.list_plans(self.token), [])
        with self.assertRaises(ValueError):
            approve_plan(self.store, self.token, **dict(self.choices, dataset_id=None))

    def test_ml_snapshot_records_training_parameters_and_stays_immutable(self):
        snapshot = approve_plan(self.store, self.token, **dict(self.choices, method=ML_METHOD))
        self.assertEqual(snapshot['calculation_version'], 'forecasting-ridge-v1')
        parameters = snapshot['parameters']
        self.assertEqual(parameters['alpha'], 1.0)
        self.assertEqual(parameters['lags'], 4)
        self.assertEqual(parameters['training_samples'], 48)
        self.assertEqual(parameters['scaling'], 'StandardScaler')
        self.assertTrue(parameters['fit_intercept'])
        self.assertTrue(parameters['scikit_learn_version'])
        self.datasets.correct_quantity(self.version, 'X', '2024-12-23', 99, 'Ny observasjon')
        with patch('plans.forecast', side_effect=AssertionError('Gjenåpning skal ikke trene')):
            self.assertEqual(PlanStore(DatasetStore(self.path)).get(snapshot['id'], self.token), snapshot)

    def test_snapshot_survives_restart_corrections_and_mutation(self):
        week = build_draft(self.datasets, **self.choices)['weeks'][0]['week_start']
        plan = approve_plan(self.store, self.token, **self.choices,
                            adjustments={week: {'quantity': 20, 'reason': 'Kampanje'}})
        self.assertEqual(plan['approver'], DEMO_USERNAME)
        self.assertTrue(plan['approved_at'].endswith('+00:00'))
        self.assertEqual(plan['weeks'][0]['adjustment'], 9)
        corrected = self.datasets.correct_quantity(self.version, 'X', '2024-12-23', 99, 'Rettet')
        second = approve_plan(self.store, self.token, **dict(self.choices, dataset_id=corrected))
        self.assertNotEqual(plan['id'], second['id'])
        service.revoke(self.token)
        self.token = service.login(DEMO_USERNAME, DEMO_PASSWORD, load_account())
        reopened = PlanStore(DatasetStore(self.path))
        self.assertEqual(reopened.get(plan['id'], self.token), plan)
        plan['weeks'][0]['quantity'] = 999
        self.assertEqual(reopened.get(plan['id'], self.token)['weeks'][0]['quantity'], 20)
        self.assertEqual(self.datasets.get(corrected)['parent_id'], self.version)
        self.assertEqual(len(self.datasets.list_versions()), 2)
        self.assertFalse(hasattr(reopened, 'update'))
        self.assertFalse(hasattr(reopened, 'delete'))

    def test_anonymous_forged_expired_and_revoked_operations(self):
        plan = approve_plan(self.store, self.token, **self.choices)
        for token in (None, 'forged'):
            with patch.object(self.datasets, 'get') as read:
                with self.assertRaises(ValueError):
                    approve_plan(self.store, token, **self.choices)
                read.assert_not_called()
            with self.assertRaises(ValueError):
                self.store.get(plan['id'], token)
            with self.assertRaises(ValueError):
                self.store.list_plans(token)
        now = service.clock()
        with patch.object(service, 'clock', return_value=now + SESSION_SECONDS):
            with self.assertRaises(ValueError):
                approve_plan(self.store, self.token, **self.choices)
            with self.assertRaises(ValueError):
                self.store.get(plan['id'], self.token)
        self.assertEqual(len(self.store.list_plans(service.login(DEMO_USERNAME, DEMO_PASSWORD, load_account()))), 1)

    def test_database_failure_does_not_report_success(self):
        import sqlite3
        with patch.object(self.store, '_insert', side_effect=sqlite3.OperationalError('låst')):
            with self.assertRaises(sqlite3.OperationalError):
                approve_plan(self.store, self.token, **self.choices)
        self.assertEqual(self.store.list_plans(self.token), [])

    def test_revoked_token_blocks_before_source_or_snapshot_access(self):
        plan = approve_plan(self.store, self.token, **self.choices)
        service.revoke(self.token)
        with patch.object(self.datasets, 'get') as source, patch.object(self.datasets, 'connect') as database, patch.object(self.store, '_insert') as insert:
            with self.assertRaises(ValueError):
                approve_plan(self.store, self.token, **self.choices)
            with self.assertRaises(ValueError):
                self.store.list_plans(self.token)
            with self.assertRaises(ValueError):
                self.store.get(plan['id'], self.token)
            source.assert_not_called()
            database.assert_not_called()
            insert.assert_not_called()

    def test_revocation_during_calculation_blocks_insert(self):
        def calculate_then_revoke(*args, **kwargs):
            draft = build_draft(*args, **kwargs)
            service.revoke(self.token)
            return draft
        with patch('plans.build_draft', side_effect=calculate_then_revoke) as calculate, patch.object(self.store, '_insert') as insert:
            with self.assertRaises(ValueError):
                approve_plan(self.store, self.token, **self.choices)
            calculate.assert_called_once()
            insert.assert_not_called()
