from datetime import date

from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    username: str
    full_name:str
    email: EmailStr
    password: str
    role: Optional[str]="Member"
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    full_name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True # lets FastAPI return SQLAlchemy objects

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    owner_id: int

    class Config:
        from_attributes = True
        
class MemberAdd(BaseModel):
    user_id: int
    role_id: int

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    project_id: int
    assigned_to: Optional[int] = None
    priority:Optional[str]="Medium"
    due_date:Optional[date]=None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority:Optional[str]=None
    due_date:Optional[date]=None

class TaskStatusUpdate(BaseModel):
    status: str