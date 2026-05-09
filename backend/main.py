from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal, engine
from typing import List

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Voice Agent Interface API")

# Setup CORS for the Next.js Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, change to the frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get db session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Voice Agent Backend is running."}

@app.post("/webhook/vapi")
async def vapi_webhook(request: Request, db: Session = Depends(get_db)):
    """
    Webhook endpoint to receive End-of-Call reports from VAPI.
    VAPI sends a JSON payload with call details when a call finishes.
    """
    data = await request.json()
    
    # Simple check if this is an end of call report
    if data.get("message", {}).get("type") == "end-of-call-report":
        call_data = data["message"]["call"]
        
        # Extract features
        call_id = call_data.get("id")
        status = call_data.get("status")
        transcript = data["message"].get("transcript", "")
        summary = data["message"].get("summary", "")
        recordingUrl = data["message"].get("recordingUrl", "")
        duration = data["message"].get("duration", 0) # usually in ms or minutes, we can just save it

        # Save to DB
        existing_log = db.query(models.CallLog).filter(models.CallLog.vapi_call_id == call_id).first()
        if not existing_log:
            new_log = models.CallLog(
                vapi_call_id=call_id,
                status=status,
                transcript=transcript,
                summary=summary,
                recording_url=recordingUrl,
                duration_seconds=int(duration)
            )
            db.add(new_log)
            db.commit()
            db.refresh(new_log)
    
    return {"status": "success"}

@app.get("/api/logs", response_model=List[schemas.CallLogResponse])
def get_call_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logs = db.query(models.CallLog).order_by(models.CallLog.created_at.desc()).offset(skip).limit(limit).all()
    return logs
