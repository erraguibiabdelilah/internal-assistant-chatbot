from fastapi import HTTPException
from fastembed import SparseTextEmbedding
from qdrant_client import models

from client.db_client import get_qdrant_client
from core.dependencies import get_embedding_service
from core.settings import settings
from repositories.parent_repository import ParentRepository
from repositories.project_repository import ProjectRepository


class RetrieveService:
    """
    Service responsable de la recherche des passages les plus pertinents.

    Ce service réalise une recherche hybride (Dense + BM25) dans Qdrant,
    puis récupère les chunks parents correspondants depuis MongoDB.
    """

    def __init__(self):
        self.embedding_service = get_embedding_service()
        self.qdrant_client = get_qdrant_client()
        self.bm25_model = SparseTextEmbedding(
            model_name=settings.BM25_MODEL
        )

        self.parent_repository = ParentRepository()
        self.project_repository = ProjectRepository()

    async def retrieve_context(
        self,
        user_query: str,
        project_id: str,
    ) -> list[dict]:
        """
        Recherche les passages les plus pertinents pour une question.

        Args:
            user_query: Question de l'utilisateur.
            project_id: Identifiant du projet.

        Returns:
            La liste des chunks parents correspondant aux meilleurs résultats.

        """

        project = await self.project_repository.get_project_by_id(
            project_id
        )
        collection_name = project["name"]

        if not collection_name:
            raise HTTPException(
                status_code=404,
                detail="Project not found",
            )

        # Vecteur dense (recherche sémantique)
        query_vector = self.embedding_service.create_embeddings(user_query)

        # Vecteur sparse (BM25)
        sparse_query = list(
            self.bm25_model.query_embed(user_query)
        )[0]

        hybrid_results = self.qdrant_client.query_points(
            collection_name=collection_name,
            prefetch=[
                models.Prefetch(
                    query=query_vector,
                    using="dense",
                    limit=20,
                ),
                models.Prefetch(
                    query=models.SparseVector(
                        indices=sparse_query.indices.tolist(),
                        values=sparse_query.values.tolist(),
                    ),
                    using="bm25",
                    limit=20,
                ),
            ],
            query=models.FusionQuery(
                fusion=models.Fusion.RRF,
            ),
            limit=3,
            with_payload=True,
        )

        parents = []

        for point in hybrid_results.points:
            parent = await self.parent_repository.get_parent_by_id(
                point.payload["parent_id"]
            )
            parents.append(parent)

        return parents