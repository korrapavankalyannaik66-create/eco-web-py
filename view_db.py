from app import app, db
from sqlalchemy import inspect, text

HIDE_COLS = {"password"}

with app.app_context():
    inspector = inspect(db.engine)
    for table in inspector.get_table_names():
        result = db.session.execute(text(f'SELECT * FROM "{table}"'))
        all_keys = list(result.keys())
        keep_idx = [i for i, k in enumerate(all_keys) if k not in HIDE_COLS]
        headers = [all_keys[i] for i in keep_idx]
        rows = [[str(row[i]) if row[i] is not None else "-" for i in keep_idx] for row in result.fetchall()]

        widths = [max(len(h), *(len(r[c]) for r in rows)) if rows else len(h) for c, h in enumerate(headers)]
        sep = "-+-".join("-" * w for w in widths)

        print(f"\n{'=' * len(sep)}\nTABLE: {table.upper()} ({len(rows)} rows)\n{'=' * len(sep)}")
        print(" | ".join(h.ljust(widths[c]) for c, h in enumerate(headers)))
        print(sep)
        if not rows:
            print("(no rows)")
        for r in rows:
            print(" | ".join(r[c].ljust(widths[c]) for c in range(len(headers))))
