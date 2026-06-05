# core/services/generar_con_ia/chat_ai/ai_retry_service.py


class AIRetryService:
    """
    Servicio genérico de reintentos.

    Responsabilidades:

    - Ejecutar una operación IA
    - Reintentar ante excepciones
    - Nunca lanzar excepciones al flow

    No conoce:

    - OpenAI
    - Ollama
    - Anthropic
    - módulos
    - modelos
    - metadata

    Sólo ejecuta reintentos.
    """

    DEFAULT_RETRIES = 3

    # ==================================================
    # EXECUTE
    # ==================================================
    @classmethod
    def execute(
        cls,
        callback,
        retries=None,
    ):
        """
        Ejecuta una función con reintentos.

        callback:
            función a ejecutar

        retries:
            cantidad máxima de intentos

        Retorna:

            callback()

        o

            None
        """

        max_retries = (
            retries
            if retries is not None
            else cls.DEFAULT_RETRIES
        )

        last_exception = None

        for _ in range(
            max_retries
        ):

            try:

                return callback()

            except Exception as exc:

                last_exception = exc

        return None

    # ==================================================
    # EXECUTE OR DEFAULT
    # ==================================================
    @classmethod
    def execute_or_default(
        cls,
        callback,
        default=None,
        retries=None,
    ):
        """
        Igual que execute()
        pero devuelve un valor
        por defecto si falla.
        """

        result = cls.execute(
            callback=callback,
            retries=retries,
        )

        if result is None:
            return default

        return result