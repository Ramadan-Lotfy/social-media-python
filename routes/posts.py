from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db, get_current_user
from services.post_service import PostService

router = APIRouter(prefix="/posts")

@router.post("/")
def create(content: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return PostService.create(db, content, user.id)

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return PostService.get_all(db)