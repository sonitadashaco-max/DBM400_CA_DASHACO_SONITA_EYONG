from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

class CheckResultResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    target: str
    status: str
    severity: str
    value: Optional[float] = None
    message: Optional[str] = None
    taken_at: datetime

class BackupRunResponse(BaseModel):
   model_config = ConfigDict(from_attributes=True)

   id: int
   target: str
   status: str
   size_bytes: Optional[int] = None
   started_at: Optional[datetime] = None
   completed_at: Optional[datetime] = None
   message: Optional[str] = None