from client.db_client import get_collection, get_qdrant_client


class ParentRepository:
    """
    Repository responsable de l'accès aux données des chunks.

    Ce repository permet de récupérer les informations des chunks
    stockées dans MongoDB .
    """

    def __init__(self):
        # MongoDB
        self.collection = get_collection("parents")

        # Qdrant
        self.client = get_qdrant_client()

    async def get_parent_by_id(self, parent_id: str) -> dict | None:
        """
        Récupère un chunk parent à partir de son identifiant.

        Args:
            parent_id: Identifiant du chunk parent.

        Returns:
            Le document correspondant s'il existe, sinon None.
        """
        return await self.collection.find_one({"_id": parent_id})