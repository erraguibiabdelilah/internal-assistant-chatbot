from qdrant_client.models import (
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue,
)

from models.conversation_history import (
    ConversationHistory,
    Message,
    PointModel,
    Status,
)

from client.db_client import get_collection
from core.settings import settings


class ConversationMemoryRepository:
    """
    Repository responsable de la persistance de l'historique des conversations.
    Les conversations sont stockées dans MongoDB et les messages sont indexés
    dans Qdrant afin de permettre la recherche sémantique.
    """

    def __init__(self):
        self.qdrant_client = settings.QDRANT_CLIENT
        self.collection = get_collection("conversation_history")

    async def create_conversation(self, conversation: ConversationHistory):
        """
        Enregistre une nouvelle conversation dans MongoDB.

        Args:
            conversation: Conversation à enregistrer.

        Returns:
            Résultat de l'insertion MongoDB.
        """
        return await self.collection.insert_one(
            conversation.model_dump(by_alias=True)
        )

    async def get_conversation_by_id(
        self,
        conversation_id: str,
    ) -> ConversationHistory | None:
        """
        Récupère une conversation à partir de son identifiant.

        Args:
            conversation_id: Identifiant de la conversation.

        Returns:
            La conversation si elle existe, sinon None.
        """
        doc = await self.collection.find_one({"_id": conversation_id})
        return ConversationHistory(**doc) if doc else None

    async def persist_message(
        self,
        conversation_id: str,
        message: Message,
    ):
        """
        Ajoute un message à une conversation existante.

        Args:
            conversation_id: Identifiant de la conversation.
            message: Message à enregistrer.

        Returns:
            Résultat de la mise à jour MongoDB.
        """
        return await self.collection.update_one(
            {"_id": conversation_id},
            {"$push": {"messages": message.model_dump()},
            "$inc": {"turn_count": 1}}
        )

    async def index_message(
        self,
        collection_name: str,
        point: PointModel,
    ):
        """
        Indexe un message dans une collection Qdrant.

        Args:
            collection_name: Nom de la collection Qdrant.
            point: Point à indexer.

        Returns:
            Résultat de l'opération d'indexation.
        """
        return await self.qdrant_client.upsert(
            collection_name=collection_name,
            points=[
                PointStruct(
                    id=point.id,
                    vector=point.vector,
                    payload=point.payload.model_dump(),
                )
            ],
        )

    async def delete_conversation_points(
        self,
        collection_name: str,
        conversation_id: str,
    ) -> bool:
        """
        Supprime tous les points associés à une conversation dans Qdrant.

        Args:
            collection_name: Nom de la collection Qdrant.
            conversation_id: Identifiant de la conversation.

        Returns:
            True si la demande de suppression est exécutée avec succès.
        """
        await self.qdrant_client.delete(
            collection_name=collection_name,
            points_selector=Filter(
                must=[
                    FieldCondition(
                        key="conversation_id",
                        match=MatchValue(value=conversation_id),
                    )
                ]
            ),
        )

        return True

    async def update_conversation_status(
        self,
        conversation_id: str,
    ) -> bool:

        result = await self.collection.update_one(
            {"_id": conversation_id},
            {"$set": {"status": Status.CLOSED}}
        )
        if result.modified_count > 0:
            return True
        return False