from fastapi import FastAPI

from config.settings import get_app_name
from src.routes import router

app = FastAPI(title=get_app_name())
app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
