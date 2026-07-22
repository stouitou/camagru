from fastapi import APIRouter


router = APIRouter()

@router.get("/")
def home(
    ) -> dict[str, str]:

    return {
        "message": "Hello, Camagru!"
    }
