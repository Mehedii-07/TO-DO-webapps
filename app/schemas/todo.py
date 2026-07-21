from datetime import datetime
from typing import Optional
from pydantic import BaseModel


# Base schema with common fields
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: Optional[bool] = False


# Schema used for creating a todo (POST)
class TodoCreate(TodoBase):
    pass


# Schema used for updating a todo (PUT)
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


# Schema used for returning a todo (GET / POST response)
class TodoResponse(TodoBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True  # Required for SQLAlchemy ORM compatibility in Pydantic v2