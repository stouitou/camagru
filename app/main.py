from fastapi import FastAPI
from app.routes.home import router

app = FastAPI(title="Camagru")

app.include_router(router)
