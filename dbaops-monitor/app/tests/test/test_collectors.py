from app.collectors.health import collect_health
from app.collectors.connections import collect_connections
from app.collectors.table_sizes import collect_table_sizes

from app.models import CheckResult

def test_health_collector(db_session, db_engine):

    result = collect_health(
        db_session,
        db_engine
    )

    assert result.status == "healthy"
    assert result.name == "database_health"

def test_connections_collector(db_session, db_engine):

    result = collect_connections(
        db_session,
        db_engine
    )

    assert result.name == "connections"
    assert result.status == "healthy"

def test_table_sizes_collector(db_session, db_engine):

    results = collect_table_sizes(
        db_session,
        db_engine
    )

    assert len(results) > 0

    assert all(
        result.name == "table_size"
        for result in results
    )
def test_results_are_saved(db_session, db_engine):

    collect_health(
        db_session,
        db_engine
    )

    result = (
        db_session.query(CheckResult)
        .filter_by(name="database_health")
        .first()
    )

    assert result is not None