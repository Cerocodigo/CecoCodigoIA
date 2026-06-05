# core/services/generar_con_ia/flow/plantillas_pdf_flow.py

import json
import re

from core.services.generar_con_ia.chat_ai.ai_client_service import (
    AIClientService,
)

from core.services.generar_con_ia.structure_prompt.plantillas_pdf_prompt import (
    PlantillasPDFPromptBuilder,
)

from core.services.standardize_collections.plantillas_pdf.plantillas_pdf_sync_orchestrator_service import (
    PlantillasPDFSyncOrchestratorService,
)

from core.services.generar_con_ia.structure_meta.plantillas_pdf_meta import (
    PLANTILLAS_PDF_META,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class PlantillasPDFFlow:

    FLOW_NAME = "plantillas_pdf"
    NEXT_FLOW = "reportes"

    STATE_PDF_PROPOSAL = "pdf_proposal"
    STATE_PDF_REVISION = "pdf_revision"
    STATE_PDF_APPROVED = "pdf_approved"

    NEXT_STATE = "reports_proposal"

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
            session.current_state = cls.STATE_PDF_PROPOSAL

        session.add_message(
            "user",
            cls._get_user_message_text(
                user_message
            ),
        )

        if session.current_state in {
            cls.STATE_PDF_PROPOSAL,
            cls.STATE_PDF_REVISION,
        }:
            if not session.proposed_pdf_templates:
                return cls._generate_pdf_proposals(
                    session
                )

            return cls._handle_pdf_feedback(
                session=session,
                user_message=user_message,
            )

        return cls._error_response(
            "Estado de flujo de plantillas PDF no reconocido."
        )

    # ==================================================
    # GENERAR PROPUESTAS
    # ==================================================
    @classmethod
    def _generate_pdf_proposals(
        cls,
        session,
    ):
        prompt = (
            PlantillasPDFPromptBuilder
            .build(
                approved_modules=session.approved_modules,
                approved_models=session.approved_models,
            )
        )

        response = AIClientService.ask(
            prompt
        )

        proposed_pdf_templates = cls._extract_proposed_templates(
            response
        )

        expected_count = cls._expected_pdf_templates_count(
            session=session,
        )

        attempts = 0

        while (
            len(proposed_pdf_templates) != expected_count
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            correction_prompt = (
                PlantillasPDFPromptBuilder
                .build_count_correction_prompt(
                    approved_modules=session.approved_modules,
                    approved_models=session.approved_models,
                    current_response=response,
                    current_count=len(proposed_pdf_templates),
                )
            )

            response = AIClientService.ask(
                correction_prompt
            )

            proposed_pdf_templates = cls._extract_proposed_templates(
                response
            )

            attempts += 1

        if len(proposed_pdf_templates) != expected_count:
            return cls._error_response(
                message=(
                    "No se pudo generar la cantidad correcta de plantillas PDF. "
                    f"Se esperaban {expected_count}, pero se generaron "
                    f"{len(proposed_pdf_templates)}."
                ),
                data={
                    "expected_count": expected_count,
                    "actual_count": len(proposed_pdf_templates),
                },
            )

        processed = cls._process_pdf_templates_with_retry(
            proposed_pdf_templates
        )

        if not processed["success"]:
            return cls._error_response(
                message=(
                    "No se pudieron validar o corregir automáticamente "
                    "las plantillas PDF generadas."
                ),
                data={
                    "errors": processed.get("errors", []),
                    "final_data": processed.get("final_data", []),
                },
            )

        proposed_pdf_templates = cls._rebuild_proposal_items(
            original_items=proposed_pdf_templates,
            final_templates=processed["final_data"],
        )

        session.proposed_pdf_templates = proposed_pdf_templates
        session.current_state = cls.STATE_PDF_PROPOSAL

        message = response.get(
            "message",
            "Propuesta de plantillas PDF generada.",
        )

        session.add_message(
            "assistant",
            message,
        )

        return cls._proposal_response(
            message=message,
            data={
                "proposed_pdf_templates": proposed_pdf_templates,
            },
            transition="stay",
        )

    # ==================================================
    # EXTRAER PROPUESTAS
    # ==================================================
    @staticmethod
    def _extract_proposed_templates(
        response,
    ):
        if not isinstance(response, dict):
            return []

        proposed = (
            response
            .get("data", {})
            .get("proposed_pdf_templates", [])
        )

        if not isinstance(proposed, list):
            return []

        return proposed

    # ==================================================
    # CANTIDAD ESPERADA DE PLANTILLAS PDF
    # ==================================================
    @staticmethod
    def _expected_pdf_templates_count(
        session,
    ):
        approved_modules = getattr(
            session,
            "approved_modules",
            [],
        )

        if not isinstance(approved_modules, list):
            return 0

        return len(approved_modules) * 2

    # ==================================================
    # FEEDBACK USUARIO
    # ==================================================
    @classmethod
    def _handle_pdf_feedback(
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
            return cls._skip_pdf_templates(
                session
            )

        if action == "approve_selection":
            selected_templates = cls._select_templates(
                proposed_items=session.proposed_pdf_templates,
                selected_indexes=selected_indexes,
            )

            if not selected_templates:
                return cls._info_response(
                    message="Selecciona al menos una plantilla PDF.",
                    data={
                        "proposed_pdf_templates": session.proposed_pdf_templates,
                    },
                )

            return cls._approve_pdf_templates(
                session=session,
                selected_templates=selected_templates,
            )

        return cls._info_response(
            message=(
                "Selecciona las plantillas PDF que deseas aprobar "
                "o continúa sin plantillas PDF."
            ),
            data={
                "proposed_pdf_templates": session.proposed_pdf_templates,
            },
        )

    # ==================================================
    # SELECCIONAR PLANTILLAS
    # ==================================================
    @staticmethod
    def _select_templates(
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
    # APROBAR PLANTILLAS
    # ==================================================
    @classmethod
    def _approve_pdf_templates(
        cls,
        session,
        selected_templates,
    ):
        processed = cls._process_pdf_templates_with_retry(
            selected_templates
        )

        if not processed["success"]:
            return cls._manual_correction_response(
                errors=processed.get("errors", []),
                final_data=processed.get("final_data", []),
            )

        session.approved_pdf_templates = processed[
            "final_data"
        ]

        session.proposed_pdf_templates = []
        session.current_state = cls.STATE_PDF_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Plantillas PDF aprobadas correctamente.",
        )

    # ==================================================
    # SALTAR PLANTILLAS
    # ==================================================
    @classmethod
    def _skip_pdf_templates(
        cls,
        session,
    ):
        session.approved_pdf_templates = []
        session.proposed_pdf_templates = []
        session.current_state = cls.STATE_PDF_APPROVED

        return cls._move_to_next_flow(
            session=session,
            message="Continuaremos sin plantillas PDF aprobadas.",
        )

    # ==================================================
    # PROCESAR PLANTILLAS
    # ==================================================
    @classmethod
    def _process_pdf_templates_with_retry(
        cls,
        selected_templates,
    ):
        final_data = []
        all_errors = []
        all_changes = []

        if not isinstance(selected_templates, list):
            selected_templates = []

        for item in selected_templates:
            pdf_template = cls._extract_pdf_template(
                item
            )

            result = cls._process_single_pdf_template_with_retry(
                pdf_template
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
                    "final_data",
                    pdf_template,
                )
            )

        return {
            "success": len(all_errors) == 0,
            "errors": all_errors,
            "changes": all_changes,
            "final_data": final_data,
        }

    # ==================================================
    # RECONSTRUIR ITEMS VISUALES
    # ==================================================
    @classmethod
    def _rebuild_proposal_items(
        cls,
        original_items,
        final_templates,
    ):
        rebuilt = []

        for index, pdf_template in enumerate(final_templates):
            original = {}

            if (
                isinstance(original_items, list)
                and index < len(original_items)
                and isinstance(original_items[index], dict)
            ):
                original = original_items[index]

            rebuilt.append({
                "nombre": (
                    original.get("nombre")
                    or pdf_template.get("nombre")
                    or "Plantilla PDF"
                ),
                "descripcion": (
                    original.get("descripcion")
                    or pdf_template.get("descripcion")
                    or ""
                ),
                "pdf_template": pdf_template,
            })

        return rebuilt

    # ==================================================
    # EXTRAER PDF_TEMPLATE
    # ==================================================
    @staticmethod
    def _extract_pdf_template(
        item,
    ):
        if not isinstance(item, dict):
            return {}

        if isinstance(
            item.get("pdf_template"),
            dict,
        ):
            return item["pdf_template"]

        return item

    # ==================================================
    # PROCESAR UNA PLANTILLA
    # ==================================================
    @classmethod
    def _process_single_pdf_template_with_retry(
        cls,
        pdf_template,
    ):
        result = (
            PlantillasPDFSyncOrchestratorService
            .process_pdf_template(
                pdf_template
            )
        )

        attempts = 0

        while (
            not result["success"]
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            prompt = cls._build_pdf_correction_prompt(
                orchestrator_result=result
            )

            raw_response = AIClientService._generate(
                prompt
            )

            corrected_template = cls._parse_json_payload(
                raw_response=raw_response,
                default=result.get("final_data", {}),
            )

            result = (
                PlantillasPDFSyncOrchestratorService
                .process_pdf_template(
                    corrected_template
                )
            )

            attempts += 1

        return result

    # ==================================================
    # PROMPT CORRECCIÓN PDF
    # ==================================================
    @staticmethod
    def _build_pdf_correction_prompt(
        orchestrator_result,
    ):
        return f"""
            Eres un especialista en corrección de JSON para plantillas PDF.

            METADATA OFICIAL:

            {json.dumps(PLANTILLAS_PDF_META, indent=2, ensure_ascii=False, default=str)}

            ERRORES DETECTADOS:

            {json.dumps(orchestrator_result.get("errors", []), indent=2, ensure_ascii=False)}

            JSON ACTUAL:

            {json.dumps(orchestrator_result.get("final_data", {}), indent=2, ensure_ascii=False)}

            REGLAS:

            - Corrige exclusivamente los errores detectados.
            - Devuelve únicamente el objeto JSON corregido.
            - No uses markdown.
            - No expliques.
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
                f"{message} Continuaremos con la fase de reportes."
            ),
            data={
                "approved_pdf_templates": session.approved_pdf_templates,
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
                "Algunas plantillas PDF no pudieron corregirse automáticamente."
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