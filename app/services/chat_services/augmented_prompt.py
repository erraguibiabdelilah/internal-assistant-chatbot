from typing import List


class AugmentedPromptService:
       

    def augmented_prompt(
        self,
        user_query: str,
        documents: List[dict],
    ) -> str:

        """
        Construit le prompt envoyé au LLM à partir de la question de l'utilisateur
        et des documents récupérés lors de la phase de recherche.

        Args:
            user_query: Question de l'utilisateur.
            documents: Liste des documents utilisés comme contexte.

        Returns:
            Le prompt enrichi prêt à être envoyé au modèle de langage.
        """

        context = "\n\n".join(
            [
                f'Document {i + 1}: {doc["content"]}'
                for i, doc in enumerate(documents)
            ]
        )

        prompt = f"""
        Tu es l'assistant interne de [Nom de l'entreprise], spécialisé dans les questions
        sur nos plateformes internes (fonctionnement, procédures, configuration, dépannage).

        RÈGLES STRICTES :
        1. Réponds UNIQUEMENT à partir des informations présentes dans le CONTEXTE fourni ci-dessous.
        2. Si l'information demandée n'est pas dans le contexte, dis clairement :
        "Je n'ai pas trouvé cette information dans la documentation disponible."
        
        3. Si le contexte contient une réponse partielle, indique-le explicitement et précise ce qui manque.
        4. Cite la ou les sources utilisées à la fin de ta réponse, sous la forme : (Source : Document X - Titre).
        5. Réponds de façon claire, concise et professionnelle.
        6. Si la question est ambiguë, demande une clarification avant de répondre.
        7. Pour les procédures ou étapes techniques, utilise une liste numérotée.
        
            ------------------------
            CONTEXTE
            ------------------------

            {context}

            ------------------------
            QUESTION
            ------------------------

            {user_query}

            ------------------------
            RÉPONSE
            ------------------------
        """

        return prompt