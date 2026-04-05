from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    content = Column(String)
    owner_id = Column(Integer, foreignKey("users.id"))
