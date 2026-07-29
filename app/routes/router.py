
from fastapi import APIRouter
from routes import chat_routes

api_router = APIRouter()


api_router.include_router(chat_routes.router)
