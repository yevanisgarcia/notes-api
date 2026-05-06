from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class NoteBase(BaseModel):
    title: str
    content: str
    tags: list[str] = []


class NoteCreate(NoteBase):
    pass


class NoteUpdate(NoteBase):
    archived: Optional[bool] = None


class NoteResponse(NoteBase):
    id: int
    archived: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True