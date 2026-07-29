from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection
from core.settings import settings

mongo_client = AsyncIOMotorClient(settings.MONGO_URI)
mongo_db = mongo_client[settings.MONGO_DB_NAME]


def get_collection(name: str) -> AsyncIOMotorCollection:
    return mongo_db[name]


def get_qdrant_client():
    return settings.QDRANT_CLIENT

def get_Openai_client():
    return OpenAI(api_key=settings.OPENAI_API_KEY)