from sqlalchemy import Column, Integer, String, Float, Text, DateTime, BigInteger
from datetime import datetime, timezone
from app.database import Base

class CheckResult(Base):
    __tablename__= "check_results"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    target = Column(String(255), nullable=False)
    status = Column(String(30), nullable=False)
    severity = Column(String(30), nullable=False)
    value = Column(Float, nullable=True)
    message = Column(Text, nullable=True)
    taken_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
)

class BackupRun(Base):
    __tablename__ = "backup_runs"

    id = Column(Integer, primary_key=True, index=True)
    target = Column(String(255), nullable=False)
    status = Column(String(30), nullable=False)
    size_bytes = Column(BigInteger, nullable=True)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    message = Column(Text, nullable=True)