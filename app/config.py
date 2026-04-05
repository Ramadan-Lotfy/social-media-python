import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost/social_db")
SECRET_KEY = "supersecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30