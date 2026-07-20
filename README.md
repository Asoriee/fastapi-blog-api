# FastAPI Blog API

Modern RESTful API for blog management built with FastAPI, SQLAlchemy, and JWT authentication.

## Features

- JWT-based authentication with bcrypt password hashing
- Full CRUD operations for blog posts
- Paginated list endpoints with configurable page size
- Database migrations with Alembic
- Structured logging with rotation
- Comprehensive test suite with pytest
- Docker containerization
- CI/CD pipeline with GitHub Actions
- Auto-generated API documentation (Swagger UI and ReDoc)

## Tech Stack

- **Framework:** FastAPI 0.115.0
- **ORM:** SQLAlchemy 2.0+
- **Database:** SQLite (development) / PostgreSQL (production ready)
- **Authentication:** JWT via python-jose
- **Password Hashing:** bcrypt
- **Validation:** Pydantic v2
- **Migrations:** Alembic
- **Logging:** Loguru
- **Testing:** Pytest with coverage
- **Containerization:** Docker and Docker Compose

## Requirements

- Python 3.11 or higher
- pip or uv package manager
- Git
- Docker (optional, for containerized deployment)

## Quick Start

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/Asorie/fastapi-blog-api.git
cd fastapi-blog-api
```
2. Create and activate virtual environment:
```bash
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Linux/macOS
python -m venv .venv
source .venv/bin/activate
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your settings
```
5. Apply database migrations:
```bash
alembic upgrade head
```
6. Run the development server:
```bash
uvicorn app.main:app --reload
```
7. Access the API:
- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health Check: http://127.0.0.1:8000/api/v1/health

## Docker Deployment
```bash
# Build and start
docker-compose up --build -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```
## Project Structure
```text
fastapi-blog-api/
├── app/                        # Application package
│   ├── api/                    # API layer
│   │   └── v1/                 # API version 1
│   │       ├── endpoints/      # Request handlers
│   │       └── router.py       # Route aggregation
│   ├── core/                   # Core modules
│   │   ├── config.py           # Application settings
│   │   ├── security.py         # JWT and password utilities
│   │   └── logger.py           # Logging configuration
│   ├── db/                     # Database
│   │   └── session.py          # SQLAlchemy session management
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas
│   └── main.py                 # Application entry point
├── tests/                      # Test suite
│   ├── conftest.py             # Test fixtures and configuration
│   ├── test_auth.py            # Authentication tests
│   └── test_posts.py           # Post CRUD tests
├── alembic/                    # Database migrations
├── .github/workflows/          # CI/CD pipeline
│   └── ci.yml
├── Dockerfile                  # Docker image definition
├── docker-compose.yml          # Docker Compose configuration
├── requirements.txt            # Python dependencies
├── setup.cfg                   # Tool configuration (flake8, isort)
├── pyproject.toml              # Tool configuration (black)
├── pytest.ini                  # Test runner configuration
└── README.md
```
## API Endpoints

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | /api/v1/auth/signup | Register new user | No |
| POST | /api/v1/auth/login | Login and get JWT token | No |

### Posts

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | /api/v1/posts/ | List posts (paginated) | No |
| POST | /api/v1/posts/ | Create new post | Yes |
| GET | /api/v1/posts/{id} | Get post by ID | No |
| PUT | /api/v1/posts/{id} | Update post | Yes (owner) |
| DELETE | /api/v1/posts/{id} | Delete post | Yes (owner) |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API information |
| GET | /api/v1/health | Health check |

### Query Parameters for GET /api/v1/posts/

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| page | integer | 1 | Page number (min: 1) |
| size | integer | 10 | Items per page (min: 1, max: 100) |

## API Usage Examples

### Register a User
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "password": "SecurePass123!"
  }'
```
Response (201 Created):
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "id": 1
}
```
### Login
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=SecurePass123!"
```
Response (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```
### Create a Post
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/posts/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Post",
    "content": "This is the content of my first post."
  }'
```
Response (201 Created):
```json
{
  "id": 1,
  "title": "My First Post",
  "content": "This is the content of my first post.",
  "author_id": 1,
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:00:00Z"
}
```
### List Posts with Pagination
```bash
curl -X GET "http://127.0.0.1:8000/api/v1/posts/?page=1&size=10"
```
Response (200 OK):
```json
{
  "items": [
    {
      "id": 1,
      "title": "My First Post",
      "content": "This is the content of my first post.",
      "author_id": 1,
      "created_at": "2024-01-01T12:00:00Z",
      "updated_at": "2024-01-01T12:00:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "size": 10,
  "pages": 1
}
```
### Update a Post
```bash
curl -X PUT "http://127.0.0.1:8000/api/v1/posts/1" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Title",
    "content": "Updated content."
  }'
```
### Delete a Post
```bash
curl -X DELETE "http://127.0.0.1:8000/api/v1/posts/1" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```
## Development
### Code Quality Tools
```bash
# Format code
black app tests

# Sort imports
isort app tests

# Check code style
flake8 app tests

# Run all checks
black --check app tests && isort --check-only app tests && flake8 app tests
```
### Running Tests
```bash
c# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run specific test function
pytest tests/test_auth.py::test_signup_success
```
### Database Migrations
```bash
# Create a new migration
alembic revision --autogenerate -m "description of changes"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# View migration history
alembic history

# View current migration
alembic current
```
## Environment Variables
Create a .env file in the project root:
```env
# Secret key for JWT token generation
SECRET_KEY=your-secret-key-here-change-in-production

# Database URL
DATABASE_URL=sqlite:///./blog.db

# Debug mode (set to False in production)
DEBUG=True

# JWT token expiration in minutes
ACCESS_TOKEN_EXPIRE_MINUTES=30
```
## Authentication Flow
1. Client registers via POST /api/v1/auth/signup
2. Client logs in via POST /api/v1/auth/login to receive JWT token
3. Client includes token in subsequent requests: Authorization: Bearer <token>
4. Server validates token and identifies the user
5. Tokens expire after the configured time period (default: 30 minutes)
## Security Considerations
- Passwords are hashed with bcrypt before storage
- JWT tokens have configurable expiration
- All input is validated through Pydantic schemas
- SQL injection is prevented by SQLAlchemy ORM
- Password fields are excluded from API responses
## Production Deployment
For production environments, consider the following adjustments:
1. Use PostgreSQL instead of SQLite:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/blogdb
```
2. Set DEBUG to False
3. Generate a strong SECRET_KEY
4. Use Gunicorn with Uvicorn workers:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```
5. Configure HTTPS with Nginx reverse proxy
6. Set up monitoring with Prometheus and Grafana
7. Use Redis for caching and rate limiting
## License
MIT License

Copyright (c) 2026 Asorie

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
