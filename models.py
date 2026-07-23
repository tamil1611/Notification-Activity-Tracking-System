from sqlalchemy import Column, DateTime, Table,Integer, String,Date, ForeignKey,DATETIME
from sqlalchemy.orm import relationship,Mapped,mapped_column
from datetime import date, datetime

from database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String, default="Member")
    
class Project(Base):
    __tablename__ = "projects"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(String, nullable=True)
    created_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    created_at:Mapped[DateTime]=mapped_column(DateTime,default=datetime.utcnow)

class Role(Base):
    __tablename__= "roles" # <-- plural with s

    id: Mapped[int] = mapped_column(Integer, primary_key=True,index=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    
class Permission(Base):
    __tablename__ = "permission" # <-- plural with s

    id: Mapped[int] = mapped_column(Integer, primary_key=True,index=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)




class ProjectMember(Base):
    __tablename__ = "project_members"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    project_id = Column(
        Integer,
        ForeignKey("projects.id")
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )
    
    role_id=Column(Integer,ForeignKey("roles.id"))

class RolePermission(Base):
    __tablename__ = "role_permission"

    id: Mapped[int] = mapped_column(Integer, primary_key=True,index=True)
    role_id: Mapped[int] = mapped_column(Integer, ForeignKey("roles.id")) # <-- roles with s
    permission_id: Mapped[int] = mapped_column(Integer, ForeignKey("permission.id"))
    


class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(String, nullable=True)
    status: Mapped[str] = mapped_column(String, default="ToDo")
    priority: Mapped[str | None] = mapped_column(String, default="Medium", nullable=True)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("projects.id"))
    assigned_to: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)