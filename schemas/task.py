from pydantic import BaseModel, Field
from typing import Literal

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str | None = None
    priority: Literal["low", "medium", "high"] = "medium"
    created_by: str
class TaskStatusUpdate(BaseModel):
    status: Literal["pending", "in_progress", "completed"]
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    priority: str
    status: str
    created_by: str
    class Config:
        from_attributes = True
