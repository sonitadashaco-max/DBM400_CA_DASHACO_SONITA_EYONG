from datetime import datetime, timezone

from app.models import CheckResult, BackupRun

def test_health_endpoint(client):

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"

def test_connections_endpoint(client, db_session):

    db_session.add(
        CheckResult(
            name="connections",
            target="SQLAlchemy connection pool",
            status="healthy",
            severity="info",
            value=1.0,
            message="Test connection",
            taken_at=datetime.now(timezone.utc)
        )
    )

    db_session.commit()

    response = client.get("/metrics/connections")

    assert response.status_code == 200
    assert response.json()["name"] == "connections"

def test_table_sizes_endpoint(client, db_session):

    db_session.add(
        CheckResult(
            name="table_size",
            target="check_results",
            status="healthy",
            severity="info",
            value=100.0,
            message="Test table",
            taken_at=datetime.now(timezone.utc)
        )
    )

    db_session.commit()

    response = client.get("/metrics/table-sizes")

    assert response.status_code == 200
    assert len(response.json()) > 0

def test_latest_backup_endpoint(client, db_session):

    db_session.add(
        BackupRun(
            target="test_database",
            status="completed",
            size_bytes=1024,
            started_at=datetime.now(timezone.utc),
            completed_at=datetime.now(timezone.utc),
            message="Test backup"
        )
    )

    db_session.commit()

    response = client.get("/backups/latest")

    assert response.status_code == 200
    assert response.json()["status"] == "completed"

def test_missing_backup_returns_404(client):

    response = client.get("/backups/latest")

    assert response.status_code == 404