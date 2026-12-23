from app.database import SessionLocal, engine

from app.collectors.health import collect_health
from app.collectors.connections import collect_connections
from app.collectors.table_sizes import collect_table_sizes
from app.collectors.backups import collect_backups

def run_all_checks(db=None, db_engine=None):
    db_engine = db_engine or engine
    own_session = db is None

    if own_session:
       db = SessionLocal()

    results = {}

    try:
        checks = [
            ("health", lambda: collect_health(db, db_engine)),
            ("connections", lambda: collect_connections(db, db_engine)),
            ("table_sizes", lambda: collect_table_sizes(db, db_engine)),
            ("backups", lambda: collect_backups(db, db_engine))
        ]

        for name, check in checks:
            try:
                results[name] = check()
            except Exception as error:
                results[name] = {
                    "error": str(error)
                }

        return results

    finally:
        if own_session:
           db.close()
if __name__ == "__main__":
    run_all_checks()
    print("Monitoring checks completed.")