
from core.settings import settings
from openai import AsyncOpenAI
from fastembed import SparseTextEmbedding
from client.model_client import get_async_openai_client




class EmbeddingService: 
    def __init__(self):
        self.client = get_async_openai_client()
        self.model = settings.EMBEDDING_MODEL
        self.bm25_model = SparseTextEmbedding(model_name=settings.SPARSE_MODEL)


    async def create_embeddings(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []

        response = await self.client.embeddings.create(
            model=self.model,
            input=texts,
        )
    
        return [item.embedding for item in response.data]
        

    def create_sparse_embeddings(self, texts: list[str]) -> list[dict]:
        """
        Génère les sparse vectors BM25 pour une liste de textes.
        """
        sparse_results = list(self.bm25_model.embed(texts))
        return [
            {
                "indices": r.indices.tolist(),
                "values": r.values.tolist(),
            }
            for r in sparse_results
        ]
   