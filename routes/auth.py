from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from services.auth_service import AuthService

router = APIRouter(prefix="/auth")

@router.post("/register")
def register(data: dict, db: Session = Depends(get_db)):
    return AuthService.register(db, data)

@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    return AuthService.login(db, email, password)