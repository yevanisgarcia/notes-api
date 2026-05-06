from fastapi import FastAPI

from app.database import engine, Base
from app.routes import notes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Notes API"
)

app.include_router(notes.router)

@app.get("/")
def read_root():
    return {"message": "Notes API is running"}