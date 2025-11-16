from typing import Optional, Literal
from pydantic import BaseModel
from datetime import datetime



class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: Literal['pending', 'in_progress', 'done']
    created_at: datetime


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: Literal['pending', 'in_progress', 'done'] = 'pending'


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[Literal['pending', 'in_progress', 'done']] = None