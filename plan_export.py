"""CSV fra lagret godkjenning, uten å beregne planen på nytt."""
import csv
from io import StringIO

FIELDS = ('plan_id', 'dataset_id', 'product_id', 'week_start', 'unit',
          'scenario', 'approved_quantity')


def export_plan(store, plan_id, token):
    snapshot = store.get(plan_id, token)
    output = StringIO(newline='')
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator='\r\n')
    writer.writeheader()
    for week in snapshot['weeks']:
        writer.writerow(dict(plan_id=snapshot['id'], dataset_id=snapshot['dataset_id'],
                             product_id=snapshot['product_id'], week_start=week['week_start'],
                             unit=snapshot['unit'], scenario=snapshot['scenario'],
                             approved_quantity=week['quantity']))
    return output.getvalue().encode('utf-8')
