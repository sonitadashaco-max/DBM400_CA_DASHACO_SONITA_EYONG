import sqlite3
from pathlib import Path
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.database import engine
from app.models import BackupRun, CheckResult

def collect_backups(db: Session, db_engine=None):
    db_engine = db_engine or engine

    started = datetime.now(timezone.utc)

    try:
        if db_engine.dialect.name != "sqlite":
           raise NotImplementedError(
            "This backup implementation supports SQLite only."
           )

        source_path = db_engine.url.database

        if not source_path or source_path == ":memory:":
            raise ValueError("A file-based SQLite database is required.")

        source = Path(source_path)

        if not source.is_absolute():
            source = Path.cwd() / source

        if not source.exists():
            raise FileNotFoundError(str(source))

        backup_dir = Path("backups")
        backup_dir.mkdir(exist_ok=True)

        filename = (
            "backup_"
            + started.strftime("%Y%m%d_%H%M%S")
            + ".db"
        )

        destination = backup_dir / filename

        with sqlite3.connect(str(source)) as source_db:
            with sqlite3.connect(str(destination)) as backup_db:
                source_db.backup(backup_db)

        size_bytes = destination.stat().st_size
        completed = datetime.now(timezone.utc)

        backup = BackupRun(
            target=str(source),
            status="completed",
            size_bytes=size_bytes,
            started_at=started,
            completed_at=completed,
            message=f"Backup created: {destination}"
        )

        db.add(backup)

        check = CheckResult(
            name="backup",
            target=str(destination),
            status="healthy",
            severity="info",
            value=float(size_bytes),
            message="Database backup completed successfully.",
            taken_at=completed
        )

    except Exception as error:
        completed = datetime.now(timezone.utc)

        backup = BackupRun(
            target="database",
            status="failed",
            size_bytes=None,
            started_at=started,
            completed_at=completed,
            message=str(error)
        )

        db.add(backup)

        check = CheckResult(
            name="backup",
            target="database",
            status="failed",
            severity="critical",
            value=None,
            message=str(error),
            taken_at=completed
        )

        db.add(check)
        db.commit()
        db.refresh(backup)
        db.refresh(check)

        return backup