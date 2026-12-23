from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.database import engine
from app.models import CheckResult

def collect_connections(db: Session, db_engine=None):
    db_engine = db_engine or engine
    pool = db_engine.pool

    try:
        checked_out = pool.checkedout()
        checked_in = pool.checkedin()
        pool_size = pool.size()

        result = CheckResult(
            name="connections",
            target="SQLAlchemy connection pool",
            status="healthy",
            severity="info",
            value=float(checked_out),
            message=(
                f"Checked out: {checked_out}; "
                f"Checked in: {checked_in}; "
                f"Pool size: {pool_size}"
            ),
            taken_at=datetime.now(timezone.utc)
        )

    except Exception as error:
        result = CheckResult(
            name="connections",
            target="SQLAlchemy connection pool",
            status="failed",
            severity="warning",
            value=None,
            message=str(error),
            taken_at=datetime.now(timezone.utc)
        )

    db.add(result)
    db.commit()
    db.refresh(result)

    return result