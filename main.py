from fastapi import FastAPI
from database import engine, Base

from models.task import Task

Base.metadata.create_all(bind=engine)

app = FastAPI(
  title = "Task Management API"
)

@app.get("/")
def home():
    return{
      "message": "Task Management API is running"
    }