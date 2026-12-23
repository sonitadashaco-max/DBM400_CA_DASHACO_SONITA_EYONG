from datetime import datetime, timezone

from sqlalchemy import inspect, text
from sqlalchemy.orm import Session

from app.database import engine
from app.models import CheckResult

def collect_table_sizes(db: Session, db_engine=None):
    db_engine = db_engine or engine
    results = []

    inspector = inspect(db_engine)
    tables = inspector.get_table_names()

    if db_engine.dialect.name == "sqlite":
        try:
            with db_engine.connect() as connection:
                 sizes = connection.execute(
                     text(
                         "SELECT name, SUM(pgsize) "
                         "FROM dbstat GROUP BY name"
                     )
                 ).all()

            size_map = {
                name: size or 0
                for name, size in sizes
            }

            for table in tables:
                size_bytes = size_map.get(table, 0)

                result = CheckResult(
                    name="table_size",
                    target=table,
                    status="healthy",
                    severity="info",
                    value=float(size_bytes),
                    message=f"Approximate allocated size: {size_bytes} bytes",
                    taken_at=datetime.now(timezone.utc)
                )

                db.add(result)
                results.append(result)

        except Exception:
            # SQLite installations without dbstat:
            # record row counts as a clearly labelled fallback.
            for table in tables:
                with db_engine.connect() as connection:
                     count = connection.execute(
                         text(f'SELECT COUNT(*) FROM "{table}"')
                     ).scalar()

                result = CheckResult(
                    name="table_size",
                    target=table,
                    status="warning",
                    severity="warning",
                    value=float(count or 0),
                    message=(
                        "dbstat unavailable; value represents "
                        "row count, not bytes."
                    ),
                    taken_at=datetime.now(timezone.utc)
                )

                db.add(result)
                results.append(result)

        db.commit()

        for result in results:
            db.refresh(result)

        return results