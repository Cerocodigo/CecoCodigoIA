# core/services/generar_con_ia/flow/reportes_flow.py

import json
import re

from core.services.generar_con_ia.chat_ai.ai_client_service import (
    AIClientService,
)

from core.services.generar_con_ia.structure_prompt.reportes_prompt import (
    ReportesPromptBuilder,
)

from core.services.generar_con_ia.structure_meta.reportes_meta import (
    REPORTES_META,
)

from core.services.standardize_collections.reportes.reportes_sync_orchestrator_service import (
    ReportesSyncOrchestratorService,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class ReportesFlow:

    FLOW_NAME = "reportes"
    NEXT_FLOW = "dashboards"

    STATE_REPORTS_PROPOSAL = "reports_proposal"
    STATE_REPORTS_REVISION = "reports_revision"
    STATE_REPORTS_APPROVED = "reports_approved"

    NEXT_STATE = "dashboards_proposal"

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
            session.current_state = cls.STATE_REPORTS_PROPOSAL

        session.add_message(
            "user",
            cls._get_user_message_text(
                user_message
            ),
        )

        if session.current_state in {
            cls.STATE_REPORTS_PROPOSAL,
            cls.STATE_REPORTS_REVISION,
        }:
            if not session.proposed_reports:
                return cls._generate_reports_proposals(
                    session
                )

            return cls._handle_reports_feedback(
                session=session,
                user_message=user_message,
            )

        return cls._error_response(
            "Estado de flujo de reportes no reconocido."
        )

    # ==================================================
    # GENERAR PROPUESTAS
    # ==================================================
    @classmethod
    def _generate_reports_proposals(
        cls,
        session,
    ):
        prompt = (
            ReportesPromptBuilder
            .build(
                approved_modules=session.approved_modules,
                approved_models=session.approved_models,
            )
        )

        response = AIClientService.ask(
            prompt
        )

        session.proposed_reports = (
            response
            .get("data", {})
            .get("proposed_reports", [])
        )

        session.current_state = cls.STATE_REPORTS_PROPOSAL

        session.add_message(
            "assistant",
            response.get("message", ""),
        )

        return response

    # ==================================================
    # FEEDBACK USUARIO
    # ==================================================
    @classmethod
    def _handle_reports_feedback(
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
            return cls._skip_reports(
                session
            )

        if action == "approve_selection":
            selected_reports = cls._select_reports(
                proposed_items=session.proposed_reports,
                selected_indexes=selected_indexes,
            )

            if not selected_reports:
                return cls._info_response(
                    message="Selecciona al menos un reporte.",
                    data={
                        "proposed_reports": session.proposed_reports,
                    },
                )

            return cls._approve_reports(
                session=session,
                selected_reports=selected_reports,
            )

        return cls._info_response(
            message=(
                "Selecciona los reportes que deseas aprobar "
                "o continúa sin reportes."
            ),
            data={
                "proposed_reports": session.proposed_reports,
            },
        )

    # ==================================================
    # SELECCIONAR REPORTES
    # ==================================================
    @staticmethod
    def _select_reports(
        proposed_items,
        selected_indexes,
    ):
        selected = []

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
    # APROBAR REPORTES
    # ==================================================
    @classmethod
    def _approve_reports(
        cls,
        session,
        selected_reports,
    ):
        result = cls._process_reports_with_retry(
            selected_reports
        )

        if not result["success"]:
            return cls._manual_correction_response(
                errors=result.get("errors", []),
                final_data=result.get("final_data", []),
            )

        session.approved_reports = result[
            "final_data"
        ]

        session.proposed_reports = []
        session.current_state = cls.STATE_REPORTS_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Reportes aprobados correctamente.",
        )

    # ==================================================
    # SALTAR REPORTES
    # ==================================================
    @classmethod
    def _skip_reports(
        cls,
        session,
    ):
        session.approved_reports = []
        session.proposed_reports = []
        session.current_state = cls.STATE_REPORTS_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Continuaremos sin reportes aprobados.",
        )

    # ==================================================
    # PROCESAR REPORTES
    # ==================================================
    @classmethod
    def _process_reports_with_retry(
        cls,
        selected_reports,
    ):
        final_data = []
        all_errors = []
        all_changes = []

        for report in selected_reports:
            result = cls._process_single_report_with_retry(
                report
            )

            all_changes.extend(
                result.get("changes", [])
            )

            if not result["success"]:
                all_errors.extend(
                    result.get("errors", [])
                )

            final_data.append(
                result.get(
                    "final_report",
                    report,
                )
            )

        return {
            "success": len(all_errors) == 0,
            "errors": all_errors,
            "changes": all_changes,
            "final_data": final_data,
        }

    # ==================================================
    # PROCESAR UN REPORTE
    # ==================================================
    @classmethod
    def _process_single_report_with_retry(
        cls,
        report,
    ):
        result = (
            ReportesSyncOrchestratorService
            .process_report(
                report
            )
        )

        attempts = 0

        while (
            not result["success"]
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            prompt = cls._build_report_correction_prompt(
                orchestrator_result=result
            )

            raw_response = AIClientService._generate(
                prompt
            )

            corrected_report = cls._parse_json_payload(
                raw_response=raw_response,
                default=result.get("final_report", {}),
            )

            result = (
                ReportesSyncOrchestratorService
                .process_report(
                    corrected_report
                )
            )

            attempts += 1

        return result

    # ==================================================
    # PROMPT CORRECCIÓN REPORTE
    # ==================================================
    @staticmethod
    def _build_report_correction_prompt(
        orchestrator_result,
    ):
        return f"""
            Eres un especialista en corrección de JSON para reportes.

            META OFICIAL:

            {json.dumps(REPORTES_META, indent=2, ensure_ascii=False, default=str)}

            ERRORES DETECTADOS:

            {json.dumps(orchestrator_result.get("errors", []), indent=2, ensure_ascii=False)}

            JSON ACTUAL:

            {json.dumps(orchestrator_result.get("final_report", {}), indent=2, ensure_ascii=False)}

            Devuelve únicamente el objeto JSON corregido.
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
                f"{message} Continuaremos con la fase de dashboards."
            ),
            data={
                "approved_reports": session.approved_reports,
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
                "Algunos reportes no pudieron corregirse automáticamente."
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