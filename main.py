from fastapi import FastAPI
from routers.task import router as task_router

app = FastAPI(
  title="Task Management API",
  description="Task management using FastAPI and MYSQL",
  version="1.0.0"
)

app.include_router(task_router)

@app.get("/")
def home():
    return {
      "message": "Task management API is running"
    }