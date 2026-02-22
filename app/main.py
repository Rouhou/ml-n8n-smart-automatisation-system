from fastapi import FastAPI
from app.api.predict import router
from app.database.db import engine
from app.database.models import Base

app = FastAPI()

# Créer tables
Base.metadata.create_all(bind=engine)

app.include_router(router)