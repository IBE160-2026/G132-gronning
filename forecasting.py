"""Klassiske og ML-baserte prognoser med felles, tidsordnet evaluering."""

import math
from functools import lru_cache
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ML_METHOD = 'Ridge-regresjon (ML)'
METHODS = ('Glidende gjennomsnitt', 'Eksponensiell glatting', 'Sesongnaiv', ML_METHOD)
HORIZON = 12
WINDOW = 4
ALPHA = 0.3
ORIGINS = (68, 80, 92)
ML_LAGS = 4
ML_ALPHA = 1.0
SEASON_LENGTH = 52


def _ml_features(past, week):
    """Bare observerte/tidligere predikerte salg og kjent syklusposisjon."""
    phase = 2 * math.pi * (week % SEASON_LENGTH) / SEASON_LENGTH
    return [past[week - lag] for lag in range(1, ML_LAGS + 1)] + [math.sin(phase), math.cos(phase)]


@lru_cache(maxsize=8)
def _ridge_forecast(values, horizon):
    """Tren én gang på historikken og prediker rekursivt uten framtidssalg."""
    features = [_ml_features(values, week) for week in range(ML_LAGS, len(values))]
    model = make_pipeline(StandardScaler(), Ridge(alpha=ML_ALPHA, solver='svd', fit_intercept=True))
    model.fit(features, values[ML_LAGS:])
    past = list(values)
    predictions = []
    for _ in range(horizon):
        prediction = float(model.predict([_ml_features(past, len(past))])[0])
        if not math.isfinite(prediction):
            raise ValueError('ML-prognosen ga en ikke-endelig mengde.')
        prediction = max(0.0, prediction)
        predictions.append(prediction)
        past.append(prediction)
    return tuple(predictions)


def forecast(values, horizon=HORIZON):
    """Prognoser fra ett tidspunkt, uten tilgang til fremtidige observasjoner.

    Gjennomsnitt og enkel glatting gir flate flerstegsprognoser.
    Sesongnaiv gjentar siste 52-ukerssyklus. Ridge trenes lokalt per produkt.
    """
    values = [float(value) for value in values]
    if not values or any(not math.isfinite(value) or value < 0 for value in values):
        raise ValueError('Salgshistorikken må inneholde endelige, ikke-negative tall.')
    if len(values) < 52:
        raise ValueError('Minst 52 sammenhengende uker kreves for sammenligning av alle fire metoder.')
    if not isinstance(horizon, int) or horizon < 1:
        raise ValueError('Prognosehorisonten må være et positivt heltall.')
    average = sum(values[-WINDOW:]) / WINDOW
    level = values[0]
    for value in values[1:]:
        level = ALPHA * value + (1 - ALPHA) * level
    return {
        METHODS[0]: [average] * horizon,
        METHODS[1]: [level] * horizon,
        METHODS[2]: [values[-52 + (step % 52)] for step in range(horizon)],
        ML_METHOD: list(_ridge_forecast(tuple(values), horizon)),
    }


def mae(actual, predicted):
    if len(actual) != len(predicted) or not len(actual):
        raise ValueError('MAE krever like lange, ikke-tomme serier.')
    if any(not math.isfinite(float(v)) for v in list(actual) + list(predicted)):
        raise ValueError('MAE krever endelige tall.')
    return sum(abs(a - p) for a, p in zip(actual, predicted)) / len(actual)


def evaluate(values):
    """Faste, felles 12-ukersvinduer. Holdout rapporteres separat."""
    if len(values) < 104:
        raise ValueError('Minst 104 uker kreves for testvinduene 69–80, 81–92 og 93–104.')
    scores, details = [], []
    for origin in ORIGINS:
        predictions = forecast(values[:origin])
        actual = list(values[origin:origin + HORIZON])
        for method, predicted in predictions.items():
            scores.append({'Metode': method, 'Trening til uke': origin,
                           'Testperiode': f'{origin + 1}–{origin + HORIZON}',
                           'Holdout': origin == 92, 'MAE (stykk)': mae(actual, predicted)})
            for step, (observed, estimate) in enumerate(zip(actual, predicted), 1):
                details.append({'Metode': method, 'Trening til uke': origin,
                                'Uke i historikken': origin + step,
                                'Faktisk': observed, 'Prognose': estimate,
                                'Absolutt feil': abs(observed - estimate)})
    return scores, details
