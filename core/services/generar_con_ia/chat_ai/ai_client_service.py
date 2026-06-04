# core/services/generar_con_ia/chat_ai/ai_client_service.py

from core.services.ai.openai_client import (
    OpenAIClient,
)

from core.services.generar_con_ia.chat_ai.ai_response_parser import (
    AIResponseParser,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class AIClientService:
    """
    Cliente oficial utilizado por los flows.

    Responsabilidades:

    - Ejecutar consultas IA
    - Gestionar OpenAI
    - Obtener respuesta textual
    - Parsear contrato JSON
    - Retornar respuesta consistente

    Los flows nunca deben hablar
    directamente con OpenAI.
    """

    DEFAULT_MODEL = "gpt-4o-mini"

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def ask(
        cls,
        prompt,
        model=None,
    ):
        """
        Ejecuta una consulta IA.

        Retorna siempre:

        {
            success,
            action,
            message,
            data,
            transition,
        }
        """

        try:

            raw_response = cls._generate(
                prompt=prompt,
                model=model,
            )

            return AIResponseParser.parse(
                raw_response
            )

        except Exception:

            return (
                DEFAULT_ERROR_RESPONSE
                .copy()
            )

    # ==================================================
    # GENERATE
    # ==================================================
    @classmethod
    def _generate(
        cls,
        prompt,
        model=None,
    ):
        """
        Ejecuta la llamada OpenAI.
        """

        client = (
            OpenAIClient.get_client()
        )

        response = (
            client.chat.completions.create(
                model=(
                    model
                    or cls.DEFAULT_MODEL
                ),
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
            )
        )

        return (
            response
            .choices[0]
            .message
            .content
        )