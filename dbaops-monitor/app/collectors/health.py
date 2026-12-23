from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import engine
from app.models import CheckResult

def collect_health(db: Session, db_engine=None):
    db_engine = db_engine or engine

    try:
        with db_engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        result = CheckResult (
            name="database_health",
            target=str(db_engine.url.database or "database"),
            status="healthy",
            severity="info",
            value=1.0,
            message="Database connection successful.",
            taken_at=datetime.now(timezone.utc)
    )

    except Exception as error:
        result = CheckResult(
            name="database_health",
            target=str(db_engine.url.database or "database"),
            status ="failed",
            severity="critical",
            value=0.0,
            message=str(error),
            taken_at=datetime.now(timezone.utc)
)

    db.add(result)
    db.commit()
    db.refresh(result)

    return result

