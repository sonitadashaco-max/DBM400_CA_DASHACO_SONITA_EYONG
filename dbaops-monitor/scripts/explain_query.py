from sqlalchemy import text

from app.database import engine

query = text("""
    EXPLAIN QUERY PLAN
    SELECT
        id,
        name,
        target,
        status,
        severity,
        value,
        message,
        taken_at
    FROM check_results
    WHERE name = :name
    ORDER BY taken_at DESC
""")

with engine.connect() as connection:
    results = connection.execute(
        query,
        {"name": "table_size"}
    ).all()

    print("QUERY EXECUTION PLAN")
    print("--------------------")

    for result in results:
        print(result)

        