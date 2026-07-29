from uuid import uuid4
from qdrant_client.models import UpdateStatus
from fastapi import HTTPException
from repositories.conversation_repository import ConversationMemoryRepository
from repositories.project_repository import ProjectRepository
from models.conversation_history import (
    ConversationHistory,
    ConversationCreate,
    Message,
    PointModel,
    PointPyload, 
)


class ConversationService:
    """Service responsable de la gestion des conversations et de leur mémoire."""

    def __init__(self):
        self.memory_repository = ConversationMemoryRepository()
        self.project_repository = ProjectRepository()

    def create_conversation(
        self,
        conversation_create: ConversationCreate,
    ) -> ConversationHistory:
        """
        Crée une nouvelle conversation.

       
        Args:
            conversation_create: Données nécessaires à la création de la
                conversation.

        """
        conversation = ConversationHistory(
            id=str(uuid4()),
            project_id=conversation_create.project_id,
            user_id=conversation_create.user_id,
        )

        return await self.memory_repository.create_conversation(conversation)

    async def append_message(
        self,
        conversation_id: str,
        message: Message,
        question_vector: list[float],
    ):
        """
        Ajoute un message à une conversation et l'indexe dans Qdrant.

        Le message est d'abord enregistré dans MongoDB. Si la mise à jour
        réussit, il est ensuite indexé dans la collection Qdrant du projet.

        Args:
            conversation_id: Identifiant de la conversation.
            message: Message à ajouter.
            question_vector: Vecteur d'embedding du message.

        Returns:
            Le résultat de l'opération d'indexation dans Qdrant.

        """

        # Récupérer la conversation
        conversation = await self.memory_repository.get_conversation_by_id(
            conversation_id
        )

        if conversation is None:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found",
            )

        # Récupérer le projet associé
        project = await self.project_repository.get_project_by_id(
            conversation.project_id
        )

        if project is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found",
            )

        collection_name = project["name"]

        # Mettre à jour le turn_index
        message.turn_index = conversation.turn_count + 1


        # Construire le point à indexer dans Qdrant
        point = PointModel(
            id=str(uuid4()),
            vector=question_vector,
            payload=PointPyload(
                project_id=conversation.project_id,
                conversation_id=conversation_id,
                message=message,
            ),
        )
        
        # Enregistrer le message dans MongoDB
        result_mongo = await self.memory_repository.persist_message(
            conversation_id,
            message,
        )

        if result_mongo.modified_count == 0:
            raise HTTPException(
                status_code=500,
                detail="Conversation not updated",
            )

        # Indexer le message dans Qdrant
        result_qdrant = await self.memory_repository.index_message(
            collection_name,
            point,
        )
        if result_qdrant.status != UpdateStatus.COMPLETED:
            raise HTTPException(
                status_code=500,
                detail="Failed to index message in Qdrant",
            )

        # la logique pour supprimer tous les vecteurs associé à une conversation apres que count > 30
        # conversation.turn_count contient l'ancienne valeur,
        # car la conversation a été récupérée avant le $inc effectué dans MongoDB.
        # On ajoute donc +1 pour obtenir le nouveau nombre de tours.
        if conversation.turn_count +1 > 30:
            await self.memory_repository.delete_conversation_points(collection_name, conversation_id)
            await self.memory_repository.update_conversation_status(conversation_id)

        return {
            "conversation_id": conversation_id,
            "message": message,
        }

  