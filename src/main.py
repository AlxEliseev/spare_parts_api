from fastapi import FastAPI
from src.routers import items

def create_app():
    _app = FastAPI()

    _app.include_router(items.router)
    return _app

app = create_app()