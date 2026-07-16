from fastapi import APIRouter
from app.database.connection import get_connection
from app.repositories.version import get_version


router = APIRouter(prefix="/version")

@router.get("/")
def version() -> dict:

    with get_connection() as connection:
        version = get_version(connection)

    return {"message": version}
