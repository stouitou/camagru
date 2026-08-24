# Camagru

Backend implementation of Camagru, a photo sharing web application developed as part of the 42 curriculum.

## Current status

Implemented:

- User registration and authentication
- Email verification
- Password reset
- User profile management
- Photo upload and deletion
- Public photo gallery with pagination
- Likes
- Comments
- Comment deletion

In progress:

- Email notifications
- Photo editing and image overlays
- Frontend

## Architecture

The backend follows a layered architecture:

```
Route → Service → Repository
```

- **Routes**: FastAPI HTTP endpoints
- **Services**: Business logic
- **Repositories**: PostgreSQL access

## Authentication

JWT authentication.

Missing:
- validation email implemantation.
- must be validated before be able to log in

## Database

PostgreSQL schema initialized from:`sql/schema.sql`

Current tables:

- users
- photos
- comments
- likes
- verification_tokens
- password_reset_tokens

## Tests

Run all tests:

```bash
podman compose build
podman compose up -d db
podman compose run --rm app pytest
podman compose down -v
```

Tests cover users, authentication, photos, gallery, and likes.

## Stack

- Python 3.14
- FastAPI
- PostgreSQL 17
- Psycopg 3
- Pydantic
- PyJWT
- Passlib
- Pytest
- Podman Compose
