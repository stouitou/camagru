## Decisions

## Architecture

Route → Service → Repository

- Routes: gestion HTTP
- Services: logique métier
- Repositories: accès PostgreSQL

## Authentication

JWT authentication.

Flow:

POST /users/
    creates account

POST /auth/login
    returns JWT token

GET /users/me
    requires Bearer token

### Authentication decisions

- Users are created with is_verified = false.
- Email verification flow will be implemented later.
- Access restrictions for unverified users will be decided when implementing verification.

## Database

PostgreSQL schema initialized from sql/schema.sql.

Main entities:

- users
- photos
- comments
- likes
- verification_tokens
- password_reset_tokens

## Tests

```bash
podman compose build
podman compose up -d db
podman compose run --rm app pytest -s
podman compose down -v
```

## Stack

- Python 3.14
- FastAPI
- PostgreSQL 17
- Psycopg 3
- Docker Compose
- JWT
- Passlib
