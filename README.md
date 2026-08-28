# Camagru

Photo-sharing web application developed as part of the 42 curriculum.

## Status

### Implemented

* User registration and authentication
* Email account verification
* Password reset
* User profile management
* Photo upload and deletion
* Public photo gallery with pagination
* Likes
* Comments and comment deletion
* Email notifications
* User notification preferences
* Sticker listing
* Server-side photo editing with stickers
* PNG/JPEG validation and upload security
* Automated tests with Pytest

### Remaining — Backend

* [ ] Verify that all server-side functions/libraries have an equivalent in the PHP standard library, as required by the subject
* [ ] Verify login with username + password
* [ ] Prevent unverified users from logging in
* [ ] Finalize production email sending
* [ ] Add previous pictures endpoint for the editing page
* [ ] Reject photo creation when no sticker is selected
* [ ] Final security and error/log review

### Remaining — Frontend

* [ ] HTML/CSS/JavaScript interface
* [ ] Authentication and account management
* [ ] Public gallery
* [ ] Photo editing interface

  * Webcam capture
  * Image upload
  * Sticker selection and positioning
  * Previous pictures
  * Photo deletion
* [ ] Likes, comments and notification preferences

## Architecture

```text
Route → Service → Repository
```

* **Routes**: FastAPI endpoints
* **Services**: Business logic
* **Repositories**: PostgreSQL access
* **Schemas**: Pydantic models
* **Utils**: Reusable helpers

## Stack

* Python 3.14
* FastAPI
* PostgreSQL 17
* Psycopg 3
* Pydantic
* PyJWT
* Passlib
* Pillow
* Pytest
* Podman Compose

## Tests

```bash
podman compose build
podman compose up -d db
podman compose run --rm app pytest
podman compose down -v
```
