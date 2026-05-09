from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Check if we already have data
existing = db.query(models.CallLog).first()
if not existing:
    mock_log = models.CallLog(
        vapi_call_id="call_mock_12345",
        status="completed",
        transcript="AI: Hello, how can I help you today?\nUser: I need help with my resume.\nAI: I can certainly help with that. What kind of job are you looking for?",
        summary="User called looking for assistance with building their resume. AI offered help and asked for the target job role.",
        duration_seconds=45
    )
    db.add(mock_log)
    db.commit()
    print("Mock data injected successfully!")
else:
    print("Data already exists.")

db.close()
