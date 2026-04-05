from fastapi import FastAPI
from app.database import Base, engine
from routes import auth, posts

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(posts.router)