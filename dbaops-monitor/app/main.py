from fastapi import FastAPI
from app.database import SessionLocal, engine
from app.collectors.runner import run_all_checks

app = FastAPI(
    title="DBA Monitoring Dashboard",
    description="Automated database monitoring API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "DBA Monitoring API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/metrics/connections")
def connections():
    db = SessionLocal()
    try:
        results = run_all_checks(db, engine)
        return results.get("connections", {})
    finally
        db.close()
        

