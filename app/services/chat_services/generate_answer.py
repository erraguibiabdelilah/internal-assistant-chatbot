from client.model_client import get_Openai_client
from core.settings import settings





class GenerateAnswerService:
    def __init__(self):
        self.client = get_Openai_client()
        self.model = settings.LLM_MODEL




def generate_answer(self,prompt: str) -> str:
    """
    Génère une réponse à partir d'un prompt en utilisant le modèle de langage configuré.

    Args:
        prompt: Prompt envoyé au modèle.

    Returns:
        La réponse générée par le modèle.
    """
    response = self.client.responses.create(
        model=model,
        input=prompt,
    )

    return response.output_text