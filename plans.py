"""Serverbygde, sporbare tolvukersplaner fra lagrede dataversjoner."""
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
import math
from uuid import uuid4

from auth import load_account, service
from forecasting import ALPHA, HORIZON, METHODS, WINDOW, ML_METHOD, ML_ALPHA, ML_LAGS, SEASON_LENGTH, forecast
from importlib.metadata import version
from sales_data import validate_csv
from scenarios import calculate_scenarios

ROUNDING_RULE = 'nearest_integer_half_up'
CALCULATION_VERSION = 'forecasting-scenarios-v1'


def require_identity(token):
    identity = service.validate(token, load_account())
    if identity is None:
        raise ValueError('Gyldig planleggersesjon kreves. Logg inn på nytt.')
    return identity


def build_draft(store, dataset_id, product_id, product_name, method,
                scenario='Normal', high_pct=10.0, low_pct=10.0, margin_pct=0.0,
                adjustments=None):
    """Les kilden på serveren; klienten kan bare velge og begrunne mengder."""
    if not dataset_id:
        raise ValueError('Lagre datasettet eksplisitt før godkjenning.')
    source = store.get(dataset_id)
    data, errors, _ = validate_csv(source['csv'])
    if errors:
        raise ValueError('Lagret datagrunnlag er ugyldig.')
    history = data.loc[data.product_id == product_id].sort_values('week_start')
    if history.empty or method not in METHODS:
        raise ValueError('Velg et gyldig produkt og en prognosemetode.')
    predictions = forecast(history.quantity_sold.tolist())[method]
    scenarios = calculate_scenarios(predictions, high_pct, low_pct, margin_pct)
    if scenario not in scenarios:
        raise ValueError('Ugyldig scenario.')
    selected = scenarios[scenario]
    weeks = [(history.week_start.iloc[-1] + timedelta(weeks=i + 1)).strftime('%Y-%m-%d')
             for i in range(HORIZON)]
    adjustments = {} if adjustments is None else adjustments
    if not isinstance(adjustments, dict) or set(adjustments) - set(weeks):
        raise ValueError('Ukejusteringene må gjelde planens tolv uker.')
    rows, failures = [], []
    for i, week in enumerate(weeks):
        planned = selected['planned'][i]
        if not math.isfinite(planned) or planned < 0:
            raise ValueError('Planmengden må være endelig og ikke-negativ.')
        rounded = int(Decimal(str(planned)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
        change = adjustments.get(week, {})
        if not isinstance(change, dict):
            failures.append(f'{week}: ugyldig ukejustering.')
            continue
        quantity, reason = change.get('quantity', rounded), change.get('reason', '')
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
            failures.append(f'{week}: mengden må være et endelig, ikke-negativt heltall.')
            continue
        if not isinstance(reason, str) or (quantity != rounded and not reason.strip()):
            failures.append(f'{week}: endret mengde krever en begrunnelse.')
            continue
        rows.append(dict(week_start=week, forecast=predictions[i],
                         scenario=selected['scenario'][i], margin=selected['margin'][i],
                         planned=planned, rounded=rounded, adjustment=quantity - rounded,
                         reason=reason.strip(), quantity=quantity))
    if failures:
        raise ValueError('\n'.join(failures))
    if method == ML_METHOD:
        parameters = dict(alpha=ML_ALPHA, lags=ML_LAGS, season_length=SEASON_LENGTH,
                          seasonal_features='sin_cos_relative_week', scaling='StandardScaler',
                          solver='svd', recursive=True, negative_predictions='clip_to_zero',
                          fit_intercept=True,
                          training_samples=len(history) - ML_LAGS,
                          scikit_learn_version=version('scikit-learn'))
    else:
        parameters = ({'window': WINDOW} if method == METHODS[0] else
                      {'alpha': ALPHA, 'initial_level': 'first_observation'} if method == METHODS[1] else
                      {'season_length': 52})
    return dict(dataset_id=dataset_id, product_id=product_id, product_name=product_name,
                unit='units', method=method, parameters=parameters,
                calculation_version='forecasting-ridge-v1' if method == ML_METHOD else CALCULATION_VERSION,
                forecast_origin=history.week_start.iloc[-1].strftime('%Y-%m-%d'),
                forecast_at=datetime.now(timezone.utc).isoformat(),
                scenario=scenario, high_pct=high_pct, low_pct=low_pct, margin_pct=margin_pct,
                rounding_rule=ROUNDING_RULE, weeks=rows)


def approve_plan(plan_store, token, **choices):
    identity = require_identity(token)
    snapshot = build_draft(plan_store.datasets, **choices)
    # En ny kontroll rett før skriving oppdager utløp/revokering under beregningen.
    identity = require_identity(token)
    snapshot.update(id=str(uuid4()), approver=identity.username,
                    approved_at=datetime.now(timezone.utc).isoformat())
    plan_store._insert(snapshot)
    return snapshot
