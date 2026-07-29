from fastapi import APIRouter, Depends, Form
from core.dependencies import (
    get_retriever_service,
    get_augmented_prompt_service,
    get_generate_answer_service,
    get_embedding_service,
    get_conversation_service,
)

router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"],
)


@router.post("/")
async def chat(
    question: str = Form(...),
    project_id: str = Form(...),
    conversation_id: str = Form(...),

):
    documents = await retrieve_service.retrieve_context(question, project_id)

    prompt = prompt_service.augmented_prompt(question, documents)

    answer = answer_service.generate_answer(prompt)

    question_vector = get_embedding_service().create_embeddings(question)
    message= Message(
        question=question,
        answer=answer
    )
    # update history 
    result =  get_conversation_service().append_message(conversation_id,message,question_vector)


    return {"answer": answer}

