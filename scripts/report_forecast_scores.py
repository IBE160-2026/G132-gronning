"""Skriv sammenlignbar MAE-tabell: python -m scripts.report_forecast_scores."""
from pathlib import Path

from forecasting import METHODS, evaluate
from sales_data import validate_csv


def main():
    path = Path(__file__).resolve().parents[1] / 'data/synthetic/sales_history_clean.csv'
    sales, errors, _ = validate_csv(path.read_bytes())
    if errors:
        raise SystemExit('\n'.join(errors))
    headers = ['Produkt'] + [f'{phase} {method}' for phase in ('Utvikling', 'Holdout') for method in METHODS]
    print('| ' + ' | '.join(headers) + ' |')
    print('|---|' + '---:|' * (len(headers) - 1))
    for product, history in sales.groupby('product_id', sort=True):
        scores, _ = evaluate(history.sort_values('week_start').quantity_sold.tolist())
        values = []
        for holdout in (False, True):
            for method in METHODS:
                matches = [s['MAE (stykk)'] for s in scores if s['Metode'] == method and s['Holdout'] == holdout]
                values.append(f'{sum(matches) / len(matches):.2f}'.replace('.', ','))
        print('| ' + ' | '.join([product, *values]) + ' |')


if __name__ == '__main__':
    main()
