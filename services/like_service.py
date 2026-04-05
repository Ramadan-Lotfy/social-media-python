from sqlalchemy.orm import Session
from models.like import Like

class LikeService:

    @staticmethod
    def toggle(db: Session, user_id: int, post_id: int):
        like = db.query(Like).filter_by(user_id=user_id, post_id=post_id).first()

        if like:
            db.delete(like)
            db.commit()
            return {"message": "Unliked"}

        new_like = Like(user_id=user_id, post_id=post_id)
        db.add(new_like)
        db.commit()
        return {"message": "Liked"}