from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.user import User
from utils.security import hash_password, verify_password, create_access_token

class AuthService:

    @staticmethod
    def register(db: Session, data):
        user = User(
            email=data.email,
            username=data.username,
            password=hash_password(data.password)
        )
        db.add(user)
        db.commit()
        return user

    @staticmethod
    def login(db: Session, email: str, password: str):
        user = db.query(User).filter(User.email == email).first()

        if not user or not verify_password(password, user.password):
            raise HTTPException(401, "Invalid credentials")

        token = create_access_token({"user_id": user.id})
        return {"access_token": token}