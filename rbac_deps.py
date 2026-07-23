from fastapi import Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from database import get_db
from models import User, Role, Permission, ProjectMember,RolePermission
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY = "change_this_secret"
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401,detail="invalid token")
        user_id=int(user_id)
    except JWTError: 
        raise HTTPException(status_code=401, detail="Invalid token")
    user = db.query(User).filter(User.id == user_id).first()
    if not user: raise HTTPException(status_code=401)
    return user

def role_required(permission_name: str):
    def _checker(
        project_id: int,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ):
        member = db.query(ProjectMember).filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == current_user.id
        ).first()
        
        if not member:
            raise HTTPException(status_code=403, detail="Not a project member")
        
        role = db.query(Role).filter(Role.id == member.role_id).first()
        has_permission = db.query(RolePermission).join(Permission).filter(
            RolePermission.role_id == role.id, # type: ignore
            Permission.name == permission_name
        ).first()
        
        if not has_permission:
            raise HTTPException(status_code=403, detail="Permission Denied")
            
        return current_user
    return _checker