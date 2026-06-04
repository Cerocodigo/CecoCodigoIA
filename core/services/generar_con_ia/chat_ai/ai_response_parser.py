# core/services/generar_con_ia/chat_ai/ai_response_parser.py

import json

from core.services.generar_con_ia.contracts.response_contracts import (
    REQUIRED_RESPONSE_KEYS,
    VALID_RESPONSE_CONTRACT,
    DEFAULT_ERROR_RESPONSE,
)


class AIResponseParser:
    """
    Parser oficial de respuestas IA.

    Responsabilidades:

    - Convertir texto JSON -> dict
    - Validar contrato base
    - Garantizar respuesta consistente
    - Nunca lanzar excepciones

    NO valida:
    - módulos
    - modelos
    - metadata
    - dashboards
    - reportes

    Eso corresponde a cada flow.
    """

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def parse(
        cls,
        raw_response,
    ):
        """
        Recibe respuesta cruda de IA.

        Retorna siempre:

        {
            success,
            action,
            message,
            data,
            transition
        }
        """

        try:

            data = cls._load_json(
                raw_response
            )

            cls._validate_contract(
                data
            )

            return data

        except Exception:

            return (
                DEFAULT_ERROR_RESPONSE
                .copy()
            )

    # ==================================================
    # JSON
    # ==================================================
    @classmethod
    def _load_json(
        cls,
        raw_response,
    ):

        # ==============================================
        # Ya es dict
        # ==============================================
        if isinstance(
            raw_response,
            dict,
        ):
            return raw_response

        # ==============================================
        # Texto vacío
        # ==============================================
        if not raw_response:

            raise ValueError(
                "Empty response"
            )

        # ==============================================
        # JSON string
        # ==============================================
        if isinstance(
            raw_response,
            str,
        ):

            return json.loads(
                raw_response
            )

        raise ValueError(
            "Unsupported response type"
        )

    # ==================================================
    # VALIDACIÓN CONTRATO
    # ==================================================
    @classmethod
    def _validate_contract(
        cls,
        data,
    ):

        if not isinstance(
            data,
            dict,
        ):
            raise ValueError(
                "Response must be dict"
            )

        cls._validate_required_keys(
            data
        )

        cls._validate_types(
            data
        )

        cls._validate_enums(
            data
        )

    # ==================================================
    # REQUIRED KEYS
    # ==================================================
    @classmethod
    def _validate_required_keys(
        cls,
        data,
    ):

        keys = set(
            data.keys()
        )

        missing = (
            REQUIRED_RESPONSE_KEYS
            - keys
        )

        if missing:

            raise ValueError(
                f"Missing keys: {missing}"
            )

    # ==================================================
    # TYPE VALIDATION
    # ==================================================
    @classmethod
    def _validate_types(
        cls,
        data,
    ):

        if not isinstance(
            data["success"],
            VALID_RESPONSE_CONTRACT[
                "success"
            ],
        ):
            raise ValueError(
                "Invalid success"
            )

        if not isinstance(
            data["message"],
            VALID_RESPONSE_CONTRACT[
                "message"
            ],
        ):
            raise ValueError(
                "Invalid message"
            )

        if not isinstance(
            data["data"],
            VALID_RESPONSE_CONTRACT[
                "data"
            ],
        ):
            raise ValueError(
                "Invalid data"
            )

    # ==================================================
    # ENUM VALIDATION
    # ==================================================
    @classmethod
    def _validate_enums(
        cls,
        data,
    ):

        if (
            data["action"]
            not in VALID_RESPONSE_CONTRACT[
                "action"
            ]
        ):
            raise ValueError(
                "Invalid action"
            )

        if (
            data["transition"]
            not in VALID_RESPONSE_CONTRACT[
                "transition"
            ]
        ):
            raise ValueError(
                "Invalid transition"
            )