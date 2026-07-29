from client.db_client import get_collection


class ProjectRepository:
    """
    Repository responsable de l'accès aux données des projets.
    """

    def __init__(self):
        self.collection = get_collection("projects")

    async def get_project_by_id(self, id: str) -> dict | None:
 
        return await self.collection.find_one({"_id": id})