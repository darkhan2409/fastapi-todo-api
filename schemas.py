from typing import Optional
from pydantic import BaseModel
from datetime import datetime



class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    created_at: datetime


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = 'pending'


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
