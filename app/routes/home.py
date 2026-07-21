from fastapi import APIRouter


router = APIRouter()

@router.get("/")
def home(
    ) -> dict:

    return {
        "message": "Hello, Camagru!"
    }
