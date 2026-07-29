from fastapi import Depends

from services.shared.embedding_service import EmbeddingService
from services.chat_services.retrieve_documents import RetrieveService
from services.chat_services.augmented_prompt import AugmentedPromptService
from services.chat_services.generate_answer import GenerateAnswerService
from services.conversation_services.conversation_service import ConversationService

def get_conversation_service():
    return ConversationService()

def get_embedding_service():
    return EmbeddingService()

def get_retriever_service():
    return RetrieveService()

def get_augmented_prompt_service():
    return AugmentedPromptService

def get_generate_answer_service():
    return GenerateAnswerService


