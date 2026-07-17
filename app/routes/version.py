from fastapi import APIRouter
from app.database.connection import get_connection
from app.services.version import get_database_version


router = APIRouter(prefix="/version")

@router.get("/")
def version() -> dict:

    version = get_database_version()

    return {"message": version}
