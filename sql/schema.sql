CREATE TABLE users(
    id                      BIGSERIAL PRIMARY KEY,
    username                VARCHAR(50) NOT NULL UNIQUE,
    email                   VARCHAR(255) NOT NULL UNIQUE,
    password_hash           VARCHAR(255) NOT NULL,
    is_verified             BOOLEAN NOT NULL DEFAULT FALSE,
    notifications_enabled   BOOLEAN NOT NULL DEFAULT TRUE,
    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE photos(
    id              BIGSERIAL PRIMARY KEY,
    user_id         BIGINT NOT NULL,
    filename        VARCHAR(255) NOT NULL UNIQUE,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT  fk_photos_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE
);

CREATE TABLE comments(
    id              BIGSERIAL PRIMARY KEY,
    user_id         BIGINT,
    photo_id        BIGINT NOT NULL,
    content         TEXT NOT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT  fk_comments_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   SET NULL,

    CONSTRAINT  fk_comments_photo
        FOREIGN KEY (photo_id)
        REFERENCES  photos(id)
        ON DELETE   CASCADE
);

CREATE TABLE likes(
    id              BIGSERIAL PRIMARY KEY,
    user_id         BIGINT NOT NULL,
    photo_id        BIGINT NOT NULL,

    CONSTRAINT  fk_likes_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE,

    CONSTRAINT  fk_likes_photo
        FOREIGN KEY (photo_id)
        REFERENCES  photos(id)
        ON DELETE   CASCADE,

    CONSTRAINT  unique_user_photo_like
        UNIQUE  (user_id, photo_id)
);

CREATE TABLE password_reset_tokens(
    id          BIGSERIAL PRIMARY KEY,
    user_id     BIGINT NOT NULL,
    token       VARCHAR(255) NOT NULL UNIQUE,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at  TIMESTAMP NOT NULL,

    CONSTRAINT  fk_password_reset_tokens_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE
);

CREATE TABLE verification_tokens(
    id          BIGSERIAL PRIMARY KEY,
    user_id     BIGINT NOT NULL,
    token       VARCHAR(255) NOT NULL UNIQUE,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at  TIMESTAMP NOT NULL,

    CONSTRAINT  fk_verification_tokens_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE
);
CREATE TABLE users(
    id                      BIGSERIAL PRIMARY KEY,
    username                VARCHAR(50) NOT NULL UNIQUE,
    email                   VARCHAR(255) NOT NULL UNIQUE,
    password_hash           VARCHAR(255) NOT NULL,
    is_verified             BOOLEAN NOT NULL DEFAULT FALSE,
    notifications_enabled   BOOLEAN NOT NULL DEFAULT TRUE,
    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE photos(
    id              BIGSERIAL PRIMARY KEY,
    user_id         BIGINT NOT NULL,
    filename        VARCHAR(255) NOT NULL UNIQUE,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT  fk_photos_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE
);

CREATE TABLE comments(
    id              BIGSERIAL PRIMARY KEY,
    user_id         BIGINT,
    photo_id        BIGINT NOT NULL,
    content         TEXT NOT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT  fk_comments_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   SET NULL,

    CONSTRAINT  fk_comments_photo
        FOREIGN KEY (photo_id)
        REFERENCES  photos(id)
        ON DELETE   CASCADE
);

CREATE TABLE likes(
    id              BIGSERIAL PRIMARY KEY,
    user_id         BIGINT NOT NULL,
    photo_id        BIGINT NOT NULL,

    CONSTRAINT  fk_likes_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE,

    CONSTRAINT  fk_likes_photo
        FOREIGN KEY (photo_id)
        REFERENCES  photos(id)
        ON DELETE   CASCADE,

    CONSTRAINT  unique_user_photo_like
        UNIQUE  (user_id, photo_id)
);

CREATE TABLE password_reset_tokens(
    id          BIGSERIAL PRIMARY KEY,
    user_id     BIGINT NOT NULL,
    token       VARCHAR(255) NOT NULL UNIQUE,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at  TIMESTAMP NOT NULL,

    CONSTRAINT  fk_password_reset_tokens_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE
);

CREATE TABLE verification_tokens(
    id          BIGSERIAL PRIMARY KEY,
    user_id     BIGINT NOT NULL,
    token       VARCHAR(255) NOT NULL UNIQUE,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at  TIMESTAMP NOT NULL,

    CONSTRAINT  fk_verification_tokens_user
        FOREIGN KEY (user_id)
        REFERENCES  users(id)
        ON DELETE   CASCADE
);
