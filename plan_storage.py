"""Additiv, append-only lagring av godkjente planer i datasettets database."""
from contextlib import closing
import json

from plans import require_identity


class PlanStore:
    def __init__(self, datasets):
        self.datasets = datasets
        with closing(datasets.connect()) as db, db:
            db.execute('''CREATE TABLE IF NOT EXISTS approved_plans (
                id TEXT PRIMARY KEY,
                dataset_id TEXT NOT NULL REFERENCES datasets(id),
                approved_at TEXT NOT NULL, snapshot TEXT NOT NULL
            )''')

    def _insert(self, snapshot):
        content = json.dumps(snapshot, ensure_ascii=False, allow_nan=False)
        with closing(self.datasets.connect()) as db, db:
            db.execute('INSERT INTO approved_plans VALUES (?,?,?,?)',
                       (snapshot['id'], snapshot['dataset_id'], snapshot['approved_at'], content))

    def list_plans(self, token):
        require_identity(token)
        with closing(self.datasets.connect()) as db:
            return [json.loads(row['snapshot']) for row in db.execute(
                'SELECT snapshot FROM approved_plans ORDER BY approved_at DESC,id')]

    def get(self, plan_id, token):
        require_identity(token)
        with closing(self.datasets.connect()) as db:
            row = db.execute('SELECT snapshot FROM approved_plans WHERE id=?', (plan_id,)).fetchone()
        if row is None:
            raise ValueError('Den godkjente planen finnes ikke.')
        return json.loads(row['snapshot'])
