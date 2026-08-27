from fastapi import APIRouter
from app.services.version import get_database_version


router = APIRouter(prefix="/version")

@router.get("/")
def version(
    ) -> dict[str, str]:

    version: str = get_database_version()

    return {
        "message": version
    }
