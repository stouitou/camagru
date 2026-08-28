from fastapi import FastAPI
from app.routes.authentication import router as authentication_router
from app.routes.comments import router as comments_router
from app.routes.home import router as home_router
from app.routes.photos import router as photos_router
from app.routes.stickers import router as stickers_router
from app.routes.users import router as users_router
from app.routes.version import router as version_router


app = FastAPI(title="Camagru")

app.include_router(home_router)
app.include_router(version_router)
app.include_router(users_router)
app.include_router(authentication_router)
app.include_router(photos_router)
app.include_router(comments_router)
app.include_router(stickers_router)
