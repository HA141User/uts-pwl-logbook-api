from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import user as user_model
from schemas import user as user_schema
from auth.security import get_password_hash

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=user_schema.UserResponse, status_code=201)
def create_user(user: user_schema.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(user_model.User).filter(user_model.User.nim == user.nim).first()
    if db_user:
        raise HTTPException(status_code=400, detail="NIM sudah terdaftar")
    
    hashed_pwd = get_password_hash(user.password)
    
    new_user = user_model.User(
        nim=user.nim,
        nama_lengkap=user.nama_lengkap,
        password_hash=hashed_pwd
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/", response_model=list[user_schema.UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(user_model.User).all()