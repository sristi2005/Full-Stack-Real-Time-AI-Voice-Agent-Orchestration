from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CallLogBase(BaseModel):
    vapi_call_id: str
    status: Optional[str] = "completed"
    transcript: Optional[str] = None
    summary: Optional[str] = None
    recording_url: Optional[str] = None
    duration_seconds: Optional[int] = 0

class CallLogCreate(CallLogBase):
    pass

class CallLogResponse(CallLogBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
