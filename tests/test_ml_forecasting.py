"""ML-trening, rekursjon og tidslekkasje mot kontrollerbare eksempler."""
import math
import unittest
from unittest.mock import Mock, patch

import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from forecasting import ML_METHOD, forecast, evaluate, _ridge_forecast


class MLForecastTest(unittest.TestCase):
    def setUp(self):
        _ridge_forecast.cache_clear()
        self.addCleanup(_ridge_forecast.cache_clear)

    def test_training_rows_and_recursive_clipping(self):
        model = Mock()
        model.predict.side_effect = [[-3], [9], [11]]
        with patch('forecasting.make_pipeline', return_value=model) as pipeline:
            result = forecast(list(range(1, 53)), horizon=3)[ML_METHOD]
        self.assertEqual(result, [0, 9, 11])
        self.assertIsInstance(pipeline.call_args.args[0], StandardScaler)
        self.assertIsInstance(pipeline.call_args.args[1], Ridge)
        features, targets = model.fit.call_args.args
        self.assertEqual(len(features), 48)
        self.assertEqual(features[0][:4], [4, 3, 2, 1])
        self.assertEqual(features[-1][:4], [51, 50, 49, 48])
        self.assertAlmostEqual(features[0][4], math.sin(2 * math.pi * 4 / 52))
        self.assertEqual(list(targets), list(range(5, 53)))
        predicted_lags = [call.args[0][0][:4] for call in model.predict.call_args_list]
        self.assertEqual(predicted_lags, [[52, 51, 50, 49], [0, 52, 51, 50], [9, 0, 52, 51]])

    def test_first_prediction_matches_independent_ridge_equations(self):
        values = [20 + 0.2 * i + 5 * math.sin(2 * math.pi * i / 52) for i in range(68)]
        # Uavhengig løsning av Ridge-normal­ligningene etter standardisering.
        def row(t):
            return [values[t - lag] for lag in (1, 2, 3, 4)] + [
                math.sin(2 * math.pi * t / 52), math.cos(2 * math.pi * t / 52)]
        x = np.array([row(t) for t in range(4, 68)])
        y = np.array(values[4:])
        mean, scale = x.mean(axis=0), x.std(axis=0)
        z = (x - mean) / scale
        coefficients = np.linalg.solve(z.T @ z + np.eye(6), z.T @ (y - y.mean()))
        expected = max(0, y.mean() + ((np.array(row(68)) - mean) / scale) @ coefficients)
        actual = forecast(values)[ML_METHOD][0]
        self.assertAlmostEqual(actual, expected, places=8)

    def test_no_test_values_enter_training_at_any_origin(self):
        original = [20 + (i % 13) + i / 10 for i in range(104)]
        _, reference = evaluate(original)
        for origin in (68, 80, 92):
            changed = original[:origin] + [9999] * (104 - origin)
            _, altered = evaluate(changed)
            select = lambda rows: [r['Prognose'] for r in rows
                                   if r['Metode'] == ML_METHOD and r['Trening til uke'] == origin]
            self.assertEqual(select(reference), select(altered))

    def test_reproducible_finite_forecasts_at_minimum_history(self):
        for values in ([0] * 52, [7] * 52, list(range(52)), list(reversed(range(52)))):
            predictions = forecast(values)[ML_METHOD]
            self.assertEqual(predictions, forecast(values)[ML_METHOD])
            self.assertEqual(len(predictions), 12)
            self.assertTrue(all(math.isfinite(v) and v >= 0 for v in predictions))
        self.assertEqual(forecast([0] * 52)[ML_METHOD], [0] * 12)
        self.assertTrue(all(abs(v - 7) < 1e-10 for v in forecast([7] * 52)[ML_METHOD]))

    def test_cache_reuses_training_without_sharing_mutable_predictions(self):
        values = list(range(52))
        with patch('forecasting.make_pipeline', wraps=make_pipeline) as train:
            first = forecast(values)[ML_METHOD]
            expected = list(first)
            first[0] = -999
            self.assertEqual(forecast(values)[ML_METHOD], expected)
            self.assertEqual(train.call_count, 1)
            values[-1] += 1
            forecast(values)
            self.assertEqual(train.call_count, 2)
