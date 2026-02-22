from .models import Message
from .db import SessionLocal

def save_message(content: str, category: str, confidence:str):
    db = SessionLocal()
    message = Message(content=content, category=category, confidence=confidence)
    db.add(message)
    db.commit()
    db.close()