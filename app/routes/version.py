from fastapi import APIRouter
from app.services.version import get_database_version


router = APIRouter(prefix="/version")

@router.get("")
def version(
    ) -> dict[str, str]:

    database_version: str = get_database_version()

    return {
        "message": database_version
    }
