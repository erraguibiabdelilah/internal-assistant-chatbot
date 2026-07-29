from openai import OpenAI, AsyncOpenAI

from core.settings import settings



def get_openai_client() -> OpenAI:
    return OpenAI(
    api_key=settings.OPENAI_API_KEY
    )


def get_async_openai_client() -> AsyncOpenAI:
    return AsyncOpenAI(
    api_key=settings.OPENAI_API_KEY
    )