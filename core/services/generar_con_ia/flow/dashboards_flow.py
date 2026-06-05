# core/services/generar_con_ia/flow/dashboards_flow.py

import json
import re

from core.services.generar_con_ia.chat_ai.ai_client_service import (
    AIClientService,
)

from core.services.generar_con_ia.structure_prompt.dashboards_prompt import (
    DashboardsPromptBuilder,
)

from core.services.generar_con_ia.structure_meta.dashboard_meta import (
    DASHBOARD_META,
)

from core.services.standardize_collections.dashboard.dashboard_sync_orchestrator_service import (
    DashboardSyncOrchestratorService,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class DashboardsFlow:

    FLOW_NAME = "dashboards"
    NEXT_FLOW = "metadata"

    STATE_DASHBOARDS_PROPOSAL = "dashboards_proposal"
    STATE_DASHBOARDS_REVISION = "dashboards_revision"
    STATE_DASHBOARDS_APPROVED = "dashboards_approved"

    NEXT_STATE = "metadata_proposal"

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
            session.current_state = cls.STATE_DASHBOARDS_PROPOSAL

        session.add_message(
            "user",
            cls._get_user_message_text(
                user_message
            ),
        )

        if session.current_state in {
            cls.STATE_DASHBOARDS_PROPOSAL,
            cls.STATE_DASHBOARDS_REVISION,
        }:
            if not session.proposed_dashboards:
                return cls._generate_dashboards_proposals(
                    session
                )

            return cls._handle_dashboards_feedback(
                session=session,
                user_message=user_message,
            )

        return cls._error_response(
            "Estado de flujo de dashboards no reconocido."
        )

    # ==================================================
    # GENERAR PROPUESTAS
    # ==================================================
    @classmethod
    def _generate_dashboards_proposals(
        cls,
        session,
    ):
        prompt = (
            DashboardsPromptBuilder
            .build(
                approved_modules=session.approved_modules,
                approved_models=session.approved_models,
                approved_reports=session.approved_reports,
            )
        )

        response = AIClientService.ask(
            prompt
        )

        proposed_dashboards = (
            response
            .get("data", {})
            .get("proposed_dashboards", [])
        )

        if not isinstance(proposed_dashboards, list):
            proposed_dashboards = []

        if not proposed_dashboards:
            return cls._error_response(
                message="No se pudieron generar dashboards.",
                data={
                    "proposed_dashboards": [],
                },
            )

        session.proposed_dashboards = proposed_dashboards
        session.current_state = cls.STATE_DASHBOARDS_PROPOSAL

        session.add_message(
            "assistant",
            response.get("message", ""),
        )

        return {
            "success": True,
            "action": "propuesta",
            "message": response.get(
                "message",
                "Propuesta de dashboards generada.",
            ),
            "data": {
                "proposed_dashboards": proposed_dashboards,
            },
            "transition": "stay",
        }

    # ==================================================
    # FEEDBACK USUARIO
    # ==================================================
    @classmethod
    def _handle_dashboards_feedback(
        cls,
        session,
        user_message,
    ):
        selection = cls._get_selection_payload(
            user_message
        )

        action = selection.get("action")

        selected_indexes = selection.get(
            "selected_indexes",
            [],
        )

        if action == "skip_selection":
            return cls._skip_dashboards(
                session
            )

        if action == "approve_selection":
            selected_dashboards = cls._select_dashboards(
                proposed_items=session.proposed_dashboards,
                selected_indexes=selected_indexes,
            )

            if not selected_dashboards:
                return cls._info_response(
                    message="Selecciona al menos un dashboard.",
                    data={
                        "proposed_dashboards": session.proposed_dashboards,
                    },
                )

            return cls._approve_dashboards(
                session=session,
                selected_dashboards=selected_dashboards,
            )

        return cls._info_response(
            message=(
                "Selecciona los dashboards que deseas aprobar "
                "o continúa sin dashboards."
            ),
            data={
                "proposed_dashboards": session.proposed_dashboards,
            },
        )

    # ==================================================
    # SELECCIONAR DASHBOARDS
    # ==================================================
    @staticmethod
    def _select_dashboards(
        proposed_items,
        selected_indexes,
    ):
        selected = []

        if not isinstance(proposed_items, list):
            return selected

        for index in selected_indexes:
            if not isinstance(index, int):
                continue

            if index < 0:
                continue

            if index >= len(proposed_items):
                continue

            selected.append(
                proposed_items[index]
            )

        return selected

    # ==================================================
    # APROBAR DASHBOARDS
    # ==================================================
    @classmethod
    def _approve_dashboards(
        cls,
        session,
        selected_dashboards,
    ):
        result = cls._process_dashboards_with_retry(
            selected_dashboards
        )

        if not result["success"]:
            return cls._manual_correction_response(
                errors=result.get("errors", []),
                final_data=result.get("final_data", []),
            )

        session.approved_dashboards = result[
            "final_data"
        ]

        session.proposed_dashboards = []
        session.current_state = cls.STATE_DASHBOARDS_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Dashboards aprobados correctamente.",
        )

    # ==================================================
    # SALTAR DASHBOARDS
    # ==================================================
    @classmethod
    def _skip_dashboards(
        cls,
        session,
    ):
        session.approved_dashboards = []
        session.proposed_dashboards = []
        session.current_state = cls.STATE_DASHBOARDS_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Continuaremos sin dashboards aprobados.",
        )

    # ==================================================
    # PROCESAR DASHBOARDS
    # IMPORTANTE:
    # DashboardValidatorService espera una LISTA.
    # No procesar dashboard por dashboard.
    # ==================================================
    @classmethod
    def _process_dashboards_with_retry(
        cls,
        selected_dashboards,
    ):
        if not isinstance(selected_dashboards, list):
            selected_dashboards = []

        result = (
            DashboardSyncOrchestratorService
            .process_dashboard(
                selected_dashboards
            )
        )

        attempts = 0

        while (
            not result["success"]
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            prompt = cls._build_dashboard_correction_prompt(
                orchestrator_result=result
            )

            raw_response = AIClientService._generate(
                prompt
            )

            corrected_dashboards = cls._parse_json_payload(
                raw_response=raw_response,
                default=result.get("final_data", selected_dashboards),
            )

            if not isinstance(corrected_dashboards, list):
                corrected_dashboards = result.get(
                    "final_data",
                    selected_dashboards,
                )

            result = (
                DashboardSyncOrchestratorService
                .process_dashboard(
                    corrected_dashboards
                )
            )

            attempts += 1

        return result

    # ==================================================
    # PROMPT CORRECCIÓN DASHBOARD
    # ==================================================
    @staticmethod
    def _build_dashboard_correction_prompt(
        orchestrator_result,
    ):
        return f"""
            Eres un especialista en corrección de JSON para dashboard.

            META OFICIAL:

            {json.dumps(DASHBOARD_META, indent=2, ensure_ascii=False, default=str)}

            ERRORES DETECTADOS:

            {json.dumps(orchestrator_result.get("errors", []), indent=2, ensure_ascii=False)}

            JSON ACTUAL:

            {json.dumps(orchestrator_result.get("final_data", []), indent=2, ensure_ascii=False)}

            REGLAS:

            - Devuelve exclusivamente un ARRAY JSON.
            - No devuelvas un objeto suelto.
            - No uses markdown.
            - No expliques.
            - Mantén únicamente dashboards válidos.
            - Corrige solo los errores reportados.

            La respuesta debe comenzar con [ y terminar con ].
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
                f"{message} Continuaremos con la fase de metadata."
            ),
            data={
                "approved_dashboards": session.approved_dashboards,
                "current_flow": session.current_flow,
                "current_state": session.current_state,
            },
            transition="next_step",
        )

        session.add_message(
            "assistant",
            response["message"],
        )

        return response

    # ==================================================
    # PAYLOAD SELECCIÓN
    # ==================================================
    @staticmethod
    def _get_user_message_text(
        user_message,
    ):
        if isinstance(user_message, dict):
            return user_message.get(
                "message",
                "",
            )

        return str(
            user_message
            or ""
        )

    @staticmethod
    def _get_selection_payload(
        user_message,
    ):
        if not isinstance(user_message, dict):
            return {
                "action": "",
                "selected_indexes": [],
            }

        selected_indexes = user_message.get(
            "selected_indexes",
            [],
        )

        if not isinstance(selected_indexes, list):
            selected_indexes = []

        return {
            "action": user_message.get("action", ""),
            "selected_indexes": [
                index
                for index in selected_indexes
                if isinstance(index, int)
            ],
        }

    # ==================================================
    # JSON PARSER
    # ==================================================
    @staticmethod
    def _parse_json_payload(
        raw_response,
        default,
    ):
        if isinstance(raw_response, (dict, list)):
            return raw_response

        if not isinstance(raw_response, str):
            return default

        text = raw_response.strip()
        text = re.sub(r"^```json\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"^```\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

        try:
            return json.loads(text)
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
    def _info_response(
        message,
        data=None,
        transition="stay",
    ):
        return {
            "success": True,
            "action": "informacion",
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
                "Algunos dashboards no pudieron corregirse automáticamente."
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