from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="Backend")

app.include_router(health.router)
