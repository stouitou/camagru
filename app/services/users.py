from fastapi import HTTPException
import psycopg
from app.database.connection import get_connection
from app.errors import \
    EMAIL_UNCHANGED, \
    NOTHING_TO_UPDATE, \
    USER_ALREADY_EXISTS, \
    USER_NOT_FOUND, \
    USERNAME_ALREADY_EXISTS, \
    USERNAME_UNCHANGED
from app.repositories.users import \
    delete_user, \
    email_exists_for_other_users, \
    insert_user, \
    get_email_by_user_id, \
    get_user, \
    update_user_email, \
    update_user_password_hash, \
    update_user_username, \
    update_user_verification_status, \
    username_exists, \
    username_exists_for_other_users
from app.repositories.verification import \
    delete_verification_token_by_user_id, \
    insert_verification_token
from app.schemas.users import \
    UserCreate, \
    UserResponse, \
    UserUpdate
from app.utils.email import send_account_verification_notification
from app.utils.security import hash_password
from app.utils.token import generate_verification_token


def create_user(
        user: UserCreate
    ) -> UserResponse:

    try:
        with get_connection() as connection:
            if username_exists(
                connection,
                user.username
            ):
                raise HTTPException(
                    status_code=409,
                    detail=USERNAME_ALREADY_EXISTS
                )

        password_hash = hash_password(user.password)
        with get_connection() as connection:
            user_created = insert_user(
                connection,
                user.username,
                user.email,
                password_hash
            )

            token = generate_verification_token()
            insert_verification_token(
                connection,
                user_created["id"],
                token
            )

        send_account_verification_notification(
            user.email,
            token
        )

        return UserResponse(
            id=user_created["id"],
            username=user_created["username"],
            created_at=user_created["created_at"]
        )
    
    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail=USER_ALREADY_EXISTS
        )

def find_user(
        user_id: int
    ) -> UserResponse:

    with get_connection() as connection:
        user = get_user(
            connection,
            user_id
        )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail=USER_NOT_FOUND
        )

    return UserResponse(
        id=user["id"],
        username=user["username"],
        created_at=user["created_at"]
    )

def update_user(
        user_id: int,
        user_new_information: UserUpdate
    ) -> UserResponse:

    try:
        if user_new_information.username is None \
            and user_new_information.email is None \
            and user_new_information.password is None:
            raise HTTPException(
                status_code=409,
                detail=NOTHING_TO_UPDATE
            )

        with get_connection() as connection:
            user = get_user(
                connection,
                user_id
            )

        if user is None:
            raise HTTPException(
            status_code=404,
            detail=USER_NOT_FOUND
        )

        if user_new_information.username:
            if user_new_information.username == user["username"]:
                raise HTTPException(
                    status_code=409,
                    detail=USERNAME_UNCHANGED
                )

        if user_new_information.email:
            with get_connection() as connection:
                if user_new_information.email == get_email_by_user_id(connection, user["id"]):
                    raise HTTPException(
                        status_code=409,
                        detail=EMAIL_UNCHANGED
                    )

        with get_connection() as connection:
            if user_new_information.username is not None:
                if username_exists_for_other_users(
                    connection,
                    user["id"],
                    user_new_information.username
                ):
                    raise HTTPException(
                        status_code=409,
                        detail=USERNAME_ALREADY_EXISTS
                    )
                update_user_username(
                    connection,
                    user_id,
                    user_new_information.username
                )
            if user_new_information.email is not None:
                if email_exists_for_other_users(
                    connection,
                    user["id"],
                    user_new_information.email
                ):
                    raise HTTPException(
                        status_code=409,
                        detail=USER_ALREADY_EXISTS
                    )
                update_user_email(
                    connection,
                    user_id,
                    user_new_information.email
                )
                update_user_verification_status(
                    connection,
                    user_id,
                    False
                )
                token = generate_verification_token()
                delete_verification_token_by_user_id(
                    connection,
                    user_id
                )
                insert_verification_token(
                    connection,
                    user_id,
                    token
                )
            if user_new_information.password is not None:
                password_hash = hash_password(user_new_information.password)
                update_user_password_hash(
                    connection,
                    user_id,
                    password_hash
                )        

            user = get_user(
                connection,
                user_id
            )

        if user is None:
            raise HTTPException(
            status_code=404,
            detail=USER_NOT_FOUND
        )

        return UserResponse(
            id=user["id"],
            username=user["username"],
            created_at=user["created_at"]
        )
    
    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail=USER_ALREADY_EXISTS
        )

def remove_user(
        user_id: int
    ) -> None:

    with get_connection() as connection:
        user = get_user(
            connection,
            user_id
        )

        if user is None:
            raise HTTPException(
                status_code=404,
                detail=USER_NOT_FOUND
            )

        delete_user(
            connection,
            user_id
        )
