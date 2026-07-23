# Camagru

Backend implementation of Camagru, a photo sharing web application developed as part of the 42 curriculum.

## Current status

Implemented:

- User registration
- JWT authentication
- Email verification
- User profile access

In progress:

- Photo upload
- Comments
- Likes

## Architecture

The backend follows a layered architecture:

```
Route → Service → Repository
```

- **Routes**: HTTP layer (FastAPI endpoints).
- **Services**: business logic.
- **Repositories**: PostgreSQL access.

## Authentication

JWT authentication.

### Registration flow

```
POST /users
    ↓
Create user (is_verified = false)
    ↓
Generate verification token
    ↓
Store verification token
```

### Account verification

```
GET /auth/verify?token=<token>
    ↓
Validate token
    ↓
Check expiration
    ↓
Activate account
    ↓
Delete verification token
```

### Login flow

```
POST /auth/login
    ↓
Verify credentials
    ↓
Generate JWT
    ↓
Return authenticated user + JWT
```

### Authenticated endpoints

```
GET /users/me
```

Requires:

```
Authorization: Bearer <JWT>
```

## User validation

User creation validates:

- username
  - 2–50 characters
  - letters, digits, `-` and `_`
  - cannot start or end with `-` or `_`
  - case-insensitive uniqueness

- email
  - validated with `email-validator`
  - stored in lowercase

- password
  - 8–255 printable characters
  - at least one lowercase letter
  - at least one uppercase letter
  - at least one digit
  - at least one special character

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

Current test coverage includes:

- user creation
- input validation
- login
- JWT validation
- account verification


## Stack

- Python 3.14
- FastAPI
- PostgreSQL 17
- Psycopg 3
- Passlib
- PyJWT
- Docker Compose
- Pytest
