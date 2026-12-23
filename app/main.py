from fastapi import FastAPI
from app.core.database import Base, engine
from app.registration import models
from app.registration.router import router as registration_router

# Base.metadata.create_all(bind=engine)
app = FastAPI(title="CRM API")

app.include_router(registration_router, prefix="/api/v1")


@app.get("/")
def health():
    return {"status": "ok"}
