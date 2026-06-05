# core/services/generar_con_ia/flow/metadata_flow.py

import json
import re

from core.services.generar_con_ia.chat_ai.ai_client_service import (
    AIClientService,
)

from core.services.generar_con_ia.structure_prompt.metadata_prompt import (
    MetadataPromptBuilder,
)

from core.services.generar_con_ia.structure_meta.metadata_meta import (
    METADATA_META,
)

from core.services.standardize_collections.metadata.metadata_sync_orchestrator_service import (
    MetadataSyncOrchestratorService,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class MetadataFlow:
    """
    Orquestador de la fase metadata.

    Esta fase NO funciona como selección opcional.

    Objetivo:

    - Analizar todas las colecciones aprobadas.
    - Detectar metadata realmente utilizada.
    - Generar únicamente esa metadata.
    - Validar/corregir estructura.
    - Guardar metadata aprobada en sesión.
    - Avanzar a aplicación.
    """

    FLOW_NAME = "metadata"
    NEXT_FLOW = "aplicacion"

    STATE_METADATA_PROPOSAL = "metadata_proposal"
    STATE_METADATA_REVISION = "metadata_revision"
    STATE_METADATA_APPROVED = "metadata_approved"

    NEXT_STATE = "application"

    MAX_CORRECTION_ATTEMPTS = 2

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def handle(
        cls,
        session,
        user_message,
    ):
        if not session.current_state:
            session.current_state = cls.STATE_METADATA_PROPOSAL

        session.add_message(
            "user",
            user_message,
        )

        if session.current_state in {
            cls.STATE_METADATA_PROPOSAL,
            cls.STATE_METADATA_REVISION,
        }:
            return cls._generate_and_approve_metadata(
                session
            )

        return cls._error_response(
            "Estado de flujo de metadata no reconocido."
        )

    # ==================================================
    # GENERAR Y APROBAR METADATA
    # ==================================================
    @classmethod
    def _generate_and_approve_metadata(
        cls,
        session,
    ):
        prompt = (
            MetadataPromptBuilder
            .build(
                approved_modules=session.approved_modules,
                approved_models=session.approved_models,
                approved_pdf_templates=session.approved_pdf_templates,
                approved_reports=session.approved_reports,
                approved_dashboards=session.approved_dashboards,
            )
        )

        response = AIClientService.ask(
            prompt
        )

        proposed_metadata = (
            response
            .get("data", {})
            .get("proposed_metadata", [])
        )

        session.proposed_metadata = proposed_metadata

        result = cls._process_metadata_with_retry(
            proposed_metadata
        )

        if not result["success"]:
            return cls._manual_correction_response(
                errors=result.get("errors", []),
                final_data=result.get("final_data", []),
            )

        session.approved_metadata = result[
            "final_data"
        ]

        session.proposed_metadata = []
        session.current_state = cls.STATE_METADATA_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Metadata generada y aprobada correctamente.",
        )

    # ==================================================
    # PROCESAR METADATA
    # ==================================================
    @classmethod
    def _process_metadata_with_retry(
        cls,
        metadata,
    ):
        result = (
            MetadataSyncOrchestratorService
            .process_metadata(
                metadata
            )
        )

        attempts = 0

        while (
            not result["success"]
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            prompt = cls._build_metadata_correction_prompt(
                orchestrator_result=result
            )

            raw_response = AIClientService._generate(
                prompt
            )

            corrected_metadata = cls._parse_json_payload(
                raw_response=raw_response,
                default=result.get("final_data", []),
            )

            result = (
                MetadataSyncOrchestratorService
                .process_metadata(
                    corrected_metadata
                )
            )

            attempts += 1

        return result

    # ==================================================
    # PROMPT CORRECCIÓN METADATA
    # ==================================================
    @staticmethod
    def _build_metadata_correction_prompt(
        orchestrator_result,
    ):
        final_data = orchestrator_result.get(
            "final_data",
            [],
        )

        errors = orchestrator_result.get(
            "errors",
            [],
        )

        return f"""
            Eres un especialista en corrección de JSON para metadata.

            OBJETIVO:

            Corregir exclusivamente los errores detectados
            por el validador de metadata.

            META OFICIAL:

            {json.dumps(
                METADATA_META,
                indent=2,
                ensure_ascii=False,
                default=str,
            )}

            ERRORES DETECTADOS:

            {json.dumps(
                errors,
                indent=2,
                ensure_ascii=False,
            )}

            JSON ACTUAL:

            {json.dumps(
                final_data,
                indent=2,
                ensure_ascii=False,
            )}

            REGLAS:

            - Mantén toda la metadata válida.
            - Corrige únicamente los errores reportados.
            - No agregues metadata nueva.
            - No inventes valores.
            - El campo valor debe quedar como "".
            - No agregues propiedades no permitidas.
            - No agregues explicaciones.
            - No agregues markdown.

            RESPUESTA:

            Devuelve únicamente el array JSON corregido.

            Debe comenzar con:

            [

            y terminar con:

            ]
        """.strip()

    # ==================================================
    # AVANZAR FLUJO
    # ==================================================
    @classmethod
    def _move_to_next_flow(
        cls,
        session,
        message,
    ):
        session.current_flow = cls.NEXT_FLOW
        session.current_state = cls.NEXT_STATE

        response = cls._proposal_response(
            message=(
                f"{message} Continuaremos con la fase de aplicación."
            ),
            data={
                "approved_metadata": (
                    session.approved_metadata
                )
            },
            transition="next_step",
        )

        session.add_message(
            "assistant",
            response["message"],
        )

        return response

    # ==================================================
    # JSON PARSER
    # ==================================================
    @staticmethod
    def _parse_json_payload(
        raw_response,
        default,
    ):
        if isinstance(
            raw_response,
            (dict, list),
        ):
            return raw_response

        if not isinstance(
            raw_response,
            str,
        ):
            return default

        text = raw_response.strip()

        text = re.sub(
            r"^```json\s*",
            "",
            text,
            flags=re.IGNORECASE,
        )

        text = re.sub(
            r"^```\s*",
            "",
            text,
        )

        text = re.sub(
            r"\s*```$",
            "",
            text,
        )

        try:
            return json.loads(
                text
            )

        except Exception:
            return default

    # ==================================================
    # RESPONSES
    # ==================================================
    @staticmethod
    def _proposal_response(
        message,
        data=None,
        transition="stay",
    ):
        return {
            "success": True,
            "action": "propuesta",
            "message": message,
            "data": data or {},
            "transition": transition,
        }

    @staticmethod
    def _manual_correction_response(
        errors,
        final_data,
    ):
        return {
            "success": True,
            "action": "correccion_requerida",
            "message": (
                "La metadata no pudo corregirse automáticamente. "
                "Revisa los errores antes de continuar."
            ),
            "data": {
                "errors": errors,
                "final_data": final_data,
            },
            "transition": "stay",
        }

    @staticmethod
    def _error_response(
        message,
        data=None,
    ):
        response = DEFAULT_ERROR_RESPONSE.copy()
        response["message"] = message
        response["data"] = data or {}

        return response