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

## Database

PostgreSQL schema initialized from sql/schema.sql.

Main entities:

- users
- photos
- comments
- likes
- verification_tokens
- password_reset_tokens

## Stack

- Python 3.14
- FastAPI
- PostgreSQL 17
- Psycopg 3
- Docker Compose
- JWT
- Passlib
