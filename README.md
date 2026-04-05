# Social Media API

A FastAPI-based social media platform with user authentication, posts, comments, and likes functionality.

## Features

- 👤 User Registration & Authentication (JWT tokens)
- 📝 Create and view posts
- 💬 Comment on posts
- 👍 Like/Unlike posts
- 🔐 Password hashing with bcrypt
- 🗄️ PostgreSQL database
- 🐳 Docker & Docker Compose support

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (python-jose)
- **Password Hashing**: Bcrypt (passlib)
- **API Server**: Uvicorn
- **Containerization**: Docker

## Project Structure

```
social-media-python/
├── app/
│   ├── config.py           # Configuration settings
│   ├── database.py         # Database connection
│   ├── dependencies.py     # Dependency injection
│   └── main.py            # FastAPI app initialization
├── models/
│   ├── user.py            # User model
│   ├── post.py            # Post model
│   ├── comment.py         # Comment model
│   └── like.py            # Like model
├── schemas/
│   ├── user.py            # User request/response schemas
│   ├── post.py            # Post request/response schemas
│   └── comment.py         # Comment request/response schemas
├── services/
│   ├── auth_service.py    # Authentication logic
│   ├── post_service.py    # Post operations
│   ├── comment_service.py # Comment operations
│   └── like_service.py    # Like operations
├── routes/
│   ├── auth.py            # Auth endpoints
│   └── posts.py           # Post endpoints
├── utils/
│   └── security.py        # Security utilities
├── docker-compose.yml     # Docker Compose configuration
├── Dockerfile             # Docker image definition
├── requirements.txt       # Python dependencies
└── .gitignore            # Git ignore rules
```

## Installation

### Local Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd social-media-python
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Update `.env` with your database credentials:
   ```
   DATABASE_URL=postgresql://postgres:password@localhost:5432/social_db
   SECRET_KEY=your-secret-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`

### Docker Setup

1. **Ensure Docker and Docker Compose are installed**

2. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

   This will:
   - Start a PostgreSQL database
   - Build and run the FastAPI application
   - Create all necessary tables

3. **Access the application**
   - API: `http://localhost:8000`
   - API Documentation: `http://localhost:8000/docs` (Swagger UI)
   - Alternative docs: `http://localhost:8000/redoc` (ReDoc)

4. **Stop the services**
   ```bash
   docker-compose down
   ```

## API Endpoints

### Authentication

- **Register**: `POST /auth/register`
  ```json
  {
    "email": "user@example.com",
    "username": "username",
    "password": "Pass123"
  }
  ```

- **Login**: `POST /auth/login`
  ```json
  {
    "email": "user@example.com",
    "password": "Pass123"
  }
  ```
  Returns: `{"access_token": "token"}`

### Posts

- **Create Post**: `POST /posts/`
  - Query params: `content` (string), requires authentication
  
- **Get All Posts**: `GET /posts/`
  - Returns list of all posts

### Comments

- **Create Comment**: `POST /comments/`
  - Body: `{"content": "comment", "post_id": 1}`
  - Requires authentication

### Likes

- **Toggle Like**: `POST /likes/toggle`
  - Query params: `post_id` (int)
  - Requires authentication

## Environment Variables

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/social_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Running Tests

```bash
pytest
```

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check `DATABASE_URL` in your `.env` file
- Verify credentials are correct

### Docker Issues
```bash
# View logs
docker-compose logs -f

# Restart services
docker-compose restart

# Clean up
docker-compose down -v
```

### Authentication Issues
- Include the token in the Authorization header: `Bearer <token>`
- Ensure token hasn't expired
- Check that SECRET_KEY matches between token creation and verification

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues or questions, please open an issue on GitHub.

