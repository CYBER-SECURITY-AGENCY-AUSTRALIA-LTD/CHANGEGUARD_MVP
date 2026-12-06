from fastapi import FastAPI

from config.settings import get_app_name
from src.routes import router

app = FastAPI(title=get_app_name())
app.include_router(router)
