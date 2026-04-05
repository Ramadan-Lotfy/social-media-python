from sqlalchemy.orm import Session
from models.post import Post

class PostService:

    @staticmethod
    def create(db: Session, content: str, user_id: int):
        post = Post(content=content, owner_id=user_id)
        db.add(post)
        db.commit()
        return post

    @staticmethod
    def get_all(db: Session):
        return db.query(Post).all()