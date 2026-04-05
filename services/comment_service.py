from sqlalchemy.orm import Session
from models.comment import Comment

class CommentService:

    @staticmethod
    def create(db: Session, content: str, user_id: int, post_id: int):
        comment = Comment(content=content, user_id=user_id, post_id=post_id)
        db.add(comment)
        db.commit()
        return comment