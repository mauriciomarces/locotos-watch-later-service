from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Locotos Watch Later Service")

app.include_router(router)
