from fastapi import FastAPI
from app.features.users import router as users_router

app = FastAPI(title="TI Stats API")

app.include_router(users_router, prefix="/users", tags=["users"])
