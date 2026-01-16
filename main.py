from fastapi import FastAPI
from core.database import engine
from models.base import Base
import models  # REQUIRED
from models.user import User

app = FastAPI()

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "FastAPI + PostgreSQL connected"}
