# blog_FastAPI Learning Project

This project demonstrates end-to-end FastAPI concepts using a blog-style API.

## 1) Path Operations

- Route decorators: `@app.get()`, `@app.post()`, etc.
- Path parameters: `/posts/{post_id}`, `/users/{user_id}`
- Query parameters: `skip`, `limit`, `q`

Examples:
- `GET /posts/1`
- `GET /posts?skip=0&limit=5`

## 2) Request and Response Handling

### Request Body (Pydantic validation)

- Body schemas are in `schemas.py`
- Main request models:
  - `UserCreate`
  - `PostCreate`
  - `PostUpdate`
  - `CommentCreate`

### Response Models

- Response models are defined with `response_model=...`
- Different response statuses:
  - `201 Created` for creation endpoints
  - `204 No Content` for delete

### Validation and Error Handling

- Automatic validation from FastAPI + Pydantic
- `HTTPException` is used in routers

## 3) Dependencies and Security

### Dependency Injection

- Reusable dependencies in `dependencies.py`
- `Depends(get_db)` for database session
- `Depends(get_current_user)` for auth-protected routes

### Security (OAuth2 + JWT)

- OAuth2 password flow login endpoint: `POST /auth/login`
- JWT creation and verification in `auth.py`
- Bearer token protected endpoints:
  - `/posts/*` create/update/delete

## 4) Database Integration

### SQL vs NoSQL (quick guidance)

- SQL (SQLite/PostgreSQL/MySQL): relational data, joins, strong consistency.
- NoSQL (MongoDB/Redis/etc.): flexible schema, horizontal scaling patterns.

For this project:
- Current config uses MySQL (`aiomysql`) in `database.py`
- For local quick setup, you can switch to SQLite async URL:
  - `sqlite+aiosqlite:///./blog.db`
- For production, prefer PostgreSQL with async driver.

### SQLAlchemy ORM

- SQLAlchemy async setup in `database.py`
- ORM models in `models.py` (`User`, `Post`, `Comment`)
- CRUD operations in routers:
  - `users.py`, `posts.py`, `auth_router.py`

### Async DB Operations

- Uses `async/await` with SQLAlchemy `AsyncSession`
- Pattern: `await db.execute(...)`, `await db.commit()`, `await db.refresh(...)`

## 5) Advanced FastAPI Topics

### Routers and APIRouter

- Routes are modularized in `routers/`
- Included in app from `main.py`

### Background Tasks

- You can add `BackgroundTasks` in future endpoints when async side work is needed
- Current codebase focuses on core blog CRUD + auth flow

### Middleware

- Custom middleware in `middleware.py`
- Adds:
  - `X-Process-Time`
  - `X-Request-ID`

### Testing

- Add tests with FastAPI `TestClient` under a `tests/` directory

Run tests:

```bash
python -m pytest -q
```

## 6) Deployment

### Docker

- See `Dockerfile` for containerization.
- `database.py` reads `DATABASE_URL` from environment variables.

Build and run:

```bash
docker build -t blog-fastapi .
docker run --rm -p 8000:8000 -e DATABASE_URL=mysql+aiomysql://root:root@host.docker.internal/blog_db blog-fastapi
```

If MySQL is running on your Windows host, use `host.docker.internal`, not `localhost`.

### Docker Compose (recommended)

Start app + MySQL together:

```bash
docker compose up --build
```

Then open:

- `http://127.0.0.1:8000/docs`

Compose uses:

- app container name: `blog-fastapi-app`
- db service hostname: `db`
- database URL: `mysql+aiomysql://root:root@db/blog_db`

### Deployment options (brief)

- VM deployment (systemd + reverse proxy)
- Container platforms (Render, Railway, Fly.io)
- Kubernetes for larger scale
- Cloud services (AWS ECS/Fargate, GCP Cloud Run, Azure Container Apps)

## 7) Run Locally

```bash
uvicorn main:app --reload
```

Docs:

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
