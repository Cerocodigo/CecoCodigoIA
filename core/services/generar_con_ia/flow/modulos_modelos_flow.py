# core/services/generar_con_ia/flow/modulos_modelos_flow.py

import json
import re

from core.services.generar_con_ia.chat_ai.ai_client_service import (
    AIClientService,
)

from core.services.generar_con_ia.structure_prompt.modulos_prompt import (
    ModulosPromptBuilder,
)

from core.services.generar_con_ia.structure_prompt.modelos_prompt import (
    ModelosPromptBuilder,
)

from core.services.standardize_collections.modulos.modulos_sync_orchestrator_service import (
    ModulosSyncOrchestratorService,
)

from core.services.modules.model_sync_orchestrator_service import (
    ModelSyncOrchestratorService,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class ModulosModelosFlow:
    """
    Orquestador de la fase obligatoria:

    1. Definición del negocio
    2. Propuesta de módulos
    3. Aprobación/revisión de módulos
    4. Generación JSON final de módulos
    5. Propuesta de modelos POR MÓDULO
    6. Aprobación/revisión de modelos POR MÓDULO
    7. Generación JSON final de modelos POR MÓDULO
    8. Acumulación en session.approved_models
    9. Paso a plantillas_pdf cuando todos los módulos tienen modelos aprobados
    """

    FLOW_NAME = "modulos_modelos"
    NEXT_FLOW = "plantillas_pdf"

    STATE_BUSINESS_DEFINITION = "business_definition"
    STATE_MODULES_PROPOSAL = "modules_proposal"
    STATE_MODULES_REVISION = "modules_revision"
    STATE_MODULES_APPROVED = "modules_approved"

    STATE_MODELS_PROPOSAL = "models_proposal"
    STATE_MODELS_REVISION = "models_revision"
    STATE_MODELS_APPROVED = "models_approved"

    MAX_CORRECTION_ATTEMPTS = 4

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
            session.current_state = cls.STATE_BUSINESS_DEFINITION

        session.add_message(
            "user",
            user_message,
        )

        if session.current_state == cls.STATE_BUSINESS_DEFINITION:
            return cls._handle_business_definition(
                session,
                user_message,
            )

        if session.current_state in {
            cls.STATE_MODULES_PROPOSAL,
            cls.STATE_MODULES_REVISION,
        }:
            return cls._handle_modules_feedback(
                session,
                user_message,
            )

        if session.current_state in {
            cls.STATE_MODELS_PROPOSAL,
            cls.STATE_MODELS_REVISION,
        }:
            return cls._handle_models_feedback(
                session,
                user_message,
            )

        return cls._error_response(
            "Estado de flujo no reconocido.",
        )

    # ==================================================
    # BUSINESS DEFINITION
    # ==================================================
    @classmethod
    def _handle_business_definition(
        cls,
        session,
        user_message,
    ):
        session.business_description = user_message

        prompt = (
            ModulosPromptBuilder
            .build_modules_proposal_prompt(
                business_description=session.business_description,
            )
        )

        response = AIClientService.ask(prompt)

        proposed_modules = (
            response
            .get("data", {})
            .get("proposed_modules", [])
        )

        session.proposed_modules = proposed_modules
        session.current_state = cls.STATE_MODULES_PROPOSAL

        session.add_message(
            "assistant",
            response.get("message", ""),
        )

        return response

    # ==================================================
    # MODULES FEEDBACK
    # ==================================================
    @classmethod
    def _handle_modules_feedback(
        cls,
        session,
        user_message,
    ):
        intent_prompt = (
            ModulosPromptBuilder
            .build_modules_user_intent_prompt(
                user_message=user_message,
                proposed_modules=session.proposed_modules,
            )
        )

        intent_response = AIClientService.ask(
            intent_prompt
        )

        intent_data = intent_response.get(
            "data",
            {},
        )

        intent = intent_data.get("intent")

        if not intent:
            intent_data = cls._infer_local_intent(
                user_message=user_message,
                proposed_items=session.proposed_modules,
                approved_key="approved_modules",
            )

            intent = intent_data.get("intent")

        fully_approved = intent_data.get(
            "fully_approved",
            False,
        )

        approved_modules = intent_data.get(
            "approved_modules",
            [],
        )

        changes_requested = intent_data.get(
            "changes_requested",
            [],
        )

        if intent == "aprobar":
            return cls._approve_modules(
                session=session,
                approved_modules=(
                    approved_modules
                    or session.proposed_modules
                    if fully_approved
                    else approved_modules
                    or session.proposed_modules
                ),
            )

        if intent in {"modificar", "rechazar"}:
            session.changes_requested = (
                changes_requested
                or [user_message]
            )

            session.current_state = cls.STATE_MODULES_REVISION

            return cls._revise_modules(
                session,
            )

        return cls._info_response(
            message=(
                "Indica si apruebas los módulos propuestos "
                "o qué cambios deseas realizar."
            ),
            data={
                "proposed_modules": session.proposed_modules,
            },
        )

    # ==================================================
    # REVISE MODULES
    # ==================================================
    @classmethod
    def _revise_modules(
        cls,
        session,
    ):
        prompt = (
            ModulosPromptBuilder
            .build_modules_revision_prompt(
                business_description=session.business_description,
                current_modules=session.proposed_modules,
                changes_requested=session.changes_requested,
            )
        )

        response = AIClientService.ask(prompt)

        proposed_modules = (
            response
            .get("data", {})
            .get("proposed_modules", [])
        )

        session.proposed_modules = proposed_modules
        session.clear_changes_requested()
        session.current_state = cls.STATE_MODULES_PROPOSAL

        session.add_message(
            "assistant",
            response.get("message", ""),
        )

        return response

    # ==================================================
    # APPROVE MODULES
    # ==================================================
    @classmethod
    def _approve_modules(
        cls,
        session,
        approved_modules,
    ):
        try:
            raw_modules = cls._generate_modules_json(
                session=session,
                approved_modules=approved_modules,
            )

            result = cls._process_modules_with_retry(
                raw_modules,
            )

            if not result["success"]:
                manual_prompt = (
                    ModulosPromptBuilder
                    .build_modules_manual_correction_prompt(
                        validation_errors=result.get("errors", []),
                    )
                )

                return AIClientService.ask(
                    manual_prompt
                )

            session.approved_modules = result["final_data"]
            session.proposed_modules = []
            session.approved_models = []
            session.proposed_models = []
            session.model_module_index = 0
            session.current_model_module = {}
            session.current_state = cls.STATE_MODULES_APPROVED

            return cls._start_current_module_models_proposal(
                session,
            )

        except Exception:
            return cls._error_response(
                "Ocurrió un error al aprobar los módulos. Intenta nuevamente.",
            )

    # ==================================================
    # GENERATE MODULES JSON
    # ==================================================
    @classmethod
    def _generate_modules_json(
        cls,
        session,
        approved_modules,
    ):
        prompt = (
            ModulosPromptBuilder
            .build_modules_json_generation_prompt(
                business_description=session.business_description,
                approved_modules=approved_modules,
            )
        )

        raw_response = AIClientService._generate(
            prompt
        )

        return cls._parse_json_payload(
            raw_response,
            default=[],
        )

    # ==================================================
    # PROCESS MODULES
    # ==================================================
    @classmethod
    def _process_modules_with_retry(
        cls,
        modules,
    ):
        result = (
            ModulosSyncOrchestratorService
            .process_modulos(
                modules
            )
        )

        attempts = 0

        while (
            not result["success"]
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            prompt = (
                ModulosPromptBuilder
                .build_modules_json_correction_prompt(
                    orchestrator_result=result,
                )
            )

            raw_response = AIClientService._generate(
                prompt
            )

            corrected_json = cls._parse_json_payload(
                raw_response,
                default=result.get("final_data", []),
            )

            result = (
                ModulosSyncOrchestratorService
                .process_modulos(
                    corrected_json
                )
            )

            attempts += 1

        return result

    # ==================================================
    # START CURRENT MODULE MODELS PROPOSAL
    # ==================================================
    @classmethod
    def _start_current_module_models_proposal(
        cls,
        session,
    ):
        current_module = cls._get_current_model_module(
            session
        )

        if not current_module:
            return cls._finish_models_phase(
                session
            )

        session.current_model_module = current_module

        prompt = (
            ModelosPromptBuilder
            .build_models_proposal_prompt(
                business_description=session.business_description,
                approved_modules=session.approved_modules,
                current_module=current_module,
            )
        )

        response = AIClientService.ask(prompt)

        proposed_models = (
            response
            .get("data", {})
            .get("proposed_models", [])
        )

        proposed_models = cls._filter_models_for_current_module(
            proposed_models=proposed_models,
            current_module=current_module,
        )

        session.proposed_models = proposed_models
        session.current_state = cls.STATE_MODELS_PROPOSAL

        session.add_message(
            "assistant",
            response.get("message", ""),
        )

        response["data"] = response.get("data", {})
        response["data"]["proposed_models"] = proposed_models
        response["data"]["current_model_module"] = current_module
        response["data"]["model_module_index"] = session.model_module_index
        response["data"]["total_model_modules"] = len(
            session.approved_modules
        )

        return response

    # ==================================================
    # MODELS FEEDBACK
    # ==================================================
    @classmethod
    def _handle_models_feedback(
        cls,
        session,
        user_message,
    ):
        current_module = cls._get_current_model_module(
            session
        )

        if not current_module:
            return cls._finish_models_phase(
                session
            )

        intent_prompt = (
            ModelosPromptBuilder
            .build_models_user_intent_prompt(
                user_message=user_message,
                proposed_models=session.proposed_models,
                current_module=current_module,
            )
        )

        intent_response = AIClientService.ask(
            intent_prompt
        )

        intent_data = intent_response.get(
            "data",
            {},
        )

        intent = intent_data.get("intent")

        if not intent:
            intent_data = cls._infer_local_intent(
                user_message=user_message,
                proposed_items=session.proposed_models,
                approved_key="approved_models",
            )

            intent = intent_data.get("intent")

        approved_models = intent_data.get(
            "approved_models",
            [],
        )

        rejected_models = intent_data.get(
            "rejected_models",
            [],
        )

        changes_requested = intent_data.get(
            "changes_requested",
            [],
        )

        if (
            intent == "aprobar"
            and not rejected_models
            and not changes_requested
        ):
            return cls._approve_current_module_models(
                session=session,
                approved_models=(
                    approved_models
                    or session.proposed_models
                ),
            )

        if intent in {"modificar", "rechazar"}:
            session.changes_requested = (
                changes_requested
                or [user_message]
            )

            session.current_state = cls.STATE_MODELS_REVISION

            return cls._revise_models(
                session,
            )

        return cls._info_response(
            message=(
                "Indica si apruebas los modelos y campos de este módulo "
                "o qué cambios deseas realizar."
            ),
            data={
                "proposed_models": session.proposed_models,
                "current_model_module": current_module,
                "model_module_index": session.model_module_index,
                "total_model_modules": len(session.approved_modules),
            },
        )

    # ==================================================
    # REVISE MODELS
    # ==================================================
    @classmethod
    def _revise_models(
        cls,
        session,
    ):
        current_module = cls._get_current_model_module(
            session
        )

        prompt = (
            ModelosPromptBuilder
            .build_models_revision_prompt(
                business_description=session.business_description,
                approved_modules=session.approved_modules,
                current_module=current_module,
                current_models=session.proposed_models,
                changes_requested=session.changes_requested,
            )
        )

        response = AIClientService.ask(prompt)

        proposed_models = (
            response
            .get("data", {})
            .get("proposed_models", [])
        )

        proposed_models = cls._filter_models_for_current_module(
            proposed_models=proposed_models,
            current_module=current_module,
        )

        session.proposed_models = proposed_models
        session.clear_changes_requested()
        session.current_state = cls.STATE_MODELS_PROPOSAL

        session.add_message(
            "assistant",
            response.get("message", ""),
        )

        response["data"] = response.get("data", {})
        response["data"]["proposed_models"] = proposed_models
        response["data"]["current_model_module"] = current_module
        response["data"]["model_module_index"] = session.model_module_index
        response["data"]["total_model_modules"] = len(
            session.approved_modules
        )

        return response

    # ==================================================
    # APPROVE CURRENT MODULE MODELS
    # ==================================================
    @classmethod
    def _approve_current_module_models(
        cls,
        session,
        approved_models,
    ):
        try:
            current_module = cls._get_current_model_module(
                session
            )

            raw_models = cls._generate_models_json(
                session=session,
                approved_models=approved_models,
                current_module=current_module,
            )

            result = cls._process_models_with_retry(
                raw_models,
            )

            if not result["success"]:
                manual_prompt = (
                    ModelosPromptBuilder
                    .build_models_manual_correction_prompt(
                        validation_errors=result.get("errors", []),
                    )
                )

                return AIClientService.ask(
                    manual_prompt
                )

            session.approved_models.extend(
                result["final_models"]
            )

            session.proposed_models = []
            session.current_state = cls.STATE_MODELS_APPROVED

            module_name = cls._get_module_display_name(
                current_module
            )

            session.model_module_index += 1
            session.current_model_module = {}

            if cls._get_current_model_module(session):
                next_response = cls._start_current_module_models_proposal(
                    session
                )

                next_response["message"] = (
                    f"Modelos del módulo {module_name} aprobados correctamente. "
                    f"{next_response.get('message', '')}"
                )

                return next_response

            return cls._finish_models_phase(
                session
            )

        except Exception:
            return cls._error_response(
                "Ocurrió un error al aprobar los modelos. Intenta nuevamente.",
            )

    # ==================================================
    # FINISH MODELS PHASE
    # ==================================================
    @classmethod
    def _finish_models_phase(
        cls,
        session,
    ):
        session.proposed_models = []
        session.current_model_module = {}
        session.current_state = cls.STATE_MODELS_APPROVED

        session.current_flow = cls.NEXT_FLOW
        session.current_state = "pdf_proposal"

        return cls._proposal_response(
            message=(
                "Módulos y modelos aprobados correctamente. "
                "Continuaremos con la fase de plantillas PDF."
            ),
            data={
                "approved_modules": session.approved_modules,
                "approved_models": session.approved_models,
            },
            transition="next_step",
        )

    # ==================================================
    # GENERATE MODELS JSON
    # ==================================================
    @classmethod
    def _generate_models_json(
        cls,
        session,
        approved_models,
        current_module,
    ):
        prompt = (
            ModelosPromptBuilder
            .build_models_json_generation_prompt(
                business_description=session.business_description,
                approved_modules=session.approved_modules,
                current_module=current_module,
                approved_models=approved_models,
            )
        )

        raw_response = AIClientService._generate(
            prompt
        )

        parsed = cls._parse_json_payload(
            raw_response,
            default=[],
        )

        return cls._filter_models_for_current_module(
            proposed_models=parsed,
            current_module=current_module,
        )

    # ==================================================
    # PROCESS MODELS
    # ==================================================
    @classmethod
    def _process_models_with_retry(
        cls,
        models,
    ):
        final_models = []
        all_errors = []
        all_changes = []

        if not isinstance(models, list):
            return {
                "success": False,
                "errors": [
                    {
                        "tipoError": "Tipo inválido",
                        "ubicacion": "root",
                        "elemento": type(models).__name__,
                        "sugerenciaCorreccion": "Debe ser lista",
                    }
                ],
                "changes": [],
                "final_models": [],
            }

        for model in models:
            result = cls._process_single_model_with_retry(
                model
            )

            all_changes.extend(
                result.get("changes", [])
            )

            if not result["success"]:
                all_errors.extend(
                    result.get("errors", [])
                )

            final_models.append(
                result.get(
                    "final_model",
                    model,
                )
            )

        return {
            "success": len(all_errors) == 0,
            "errors": all_errors,
            "changes": all_changes,
            "final_models": final_models,
        }

    # ==================================================
    # PROCESS SINGLE MODEL
    # ==================================================
    @classmethod
    def _process_single_model_with_retry(
        cls,
        model,
    ):
        model = cls._normalize_model_before_validation(
            model
        )

        result = (
            ModelSyncOrchestratorService
            .process_model(
                model
            )
        )

        attempts = 0

        while (
            not result["success"]
            and attempts < cls.MAX_CORRECTION_ATTEMPTS
        ):
            prompt = (
                ModelosPromptBuilder
                .build_models_validation_error_prompt(
                    corrected_model=result.get(
                        "final_model",
                        {},
                    ),
                    validation_errors=result.get(
                        "errors",
                        [],
                    ),
                )
            )

            raw_response = AIClientService._generate(
                prompt
            )

            corrected_model = cls._parse_json_payload(
                raw_response,
                default=result.get("final_model", {}),
            )

            corrected_model = cls._normalize_model_before_validation(
                corrected_model
            )

            result = (
                ModelSyncOrchestratorService
                .process_model(
                    corrected_model
                )
            )

            attempts += 1

        return result

    # ==================================================
    # CURRENT MODULE HELPERS
    # ==================================================
    @staticmethod
    def _get_current_model_module(
        session,
    ):
        modules = getattr(
            session,
            "approved_modules",
            [],
        )

        index = getattr(
            session,
            "model_module_index",
            0,
        )

        if not isinstance(modules, list):
            return None

        if index < 0:
            return None

        if index >= len(modules):
            return None

        module = modules[index]

        if not isinstance(module, dict):
            return None

        return module

    @staticmethod
    def _get_module_id(
        module,
    ):
        if not isinstance(module, dict):
            return ""

        return str(
            module.get("_id")
            or module.get("id")
            or module.get("modulo")
            or ""
        )

    @staticmethod
    def _get_module_display_name(
        module,
    ):
        if not isinstance(module, dict):
            return "actual"

        return (
            module.get("nombre")
            or module.get("display")
            or module.get("_id")
            or "actual"
        )

    @classmethod
    def _filter_models_for_current_module(
        cls,
        proposed_models,
        current_module,
    ):
        if not isinstance(proposed_models, list):
            return []

        module_id = cls._get_module_id(
            current_module
        )

        if not module_id:
            return proposed_models

        filtered = []

        for model in proposed_models:
            if not isinstance(model, dict):
                continue

            model_module = str(
                model.get("modulo", "")
            )

            if not model_module:
                model["modulo"] = module_id
                filtered.append(model)
                continue

            if model_module == module_id:
                filtered.append(model)

        return filtered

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
    def _error_response(
        message,
        data=None,
    ):
        response = DEFAULT_ERROR_RESPONSE.copy()
        response["message"] = message
        response["data"] = data or {}
        return response

    # ==================================================
    # INTENT FALLBACK LOCAL
    # ==================================================
    @staticmethod
    def _infer_local_intent(
        user_message,
        proposed_items,
        approved_key,
    ):
        text = (
            user_message
            or ""
        ).strip().lower()

        approval_words = {
            "apruebo",
            "aprobado",
            "aprobar",
            "acepto",
            "aceptado",
            "me gusta",
            "me gustan",
            "me parece bien",
            "me parecen bien",
            "está bien",
            "estan bien",
            "están bien",
            "correcto",
            "correctos",
            "sí",
            "si",
            "ok",
            "okay",
            "dale",
            "continua",
            "continúa",
            "perfecto",
            "bien",
        }

        change_words = {
            "cambia",
            "cambiar",
            "modifica",
            "modificar",
            "agrega",
            "agregar",
            "quita",
            "quitar",
            "elimina",
            "eliminar",
            "corrige",
            "corregir",
            "ajusta",
            "ajustar",
        }

        reject_words = {
            "rechazo",
            "rechazar",
            "no me gusta",
            "no me gustan",
            "no sirve",
            "mal",
            "ninguno",
            "ninguna",
        }

        if any(word in text for word in reject_words):
            return {
                "intent": "rechazar",
                approved_key: [],
                "rejected_modules": proposed_items,
                "rejected_models": proposed_items,
                "changes_requested": [user_message],
                "fully_approved": False,
            }

        if any(word in text for word in change_words):
            return {
                "intent": "modificar",
                approved_key: [],
                "rejected_modules": [],
                "rejected_models": [],
                "changes_requested": [user_message],
                "fully_approved": False,
            }

        if any(word in text for word in approval_words):
            return {
                "intent": "aprobar",
                approved_key: proposed_items,
                "rejected_modules": [],
                "rejected_models": [],
                "changes_requested": [],
                "fully_approved": True,
            }

        return {
            "intent": "aclaracion",
            approved_key: [],
            "rejected_modules": [],
            "rejected_models": [],
            "changes_requested": [],
            "fully_approved": False,
        }

    # ==================================================
    # NORMALIZAR MODELO ANTES DE VALIDAR
    # ==================================================
    @classmethod
    def _normalize_model_before_validation(
        cls,
        model,
    ):
        if not isinstance(model, dict):
            return model

        campos = model.get("campos", [])

        if not isinstance(campos, list):
            return model

        pk = model.get("pk")

        field_names = {
            campo.get("nombre")
            for campo in campos
            if isinstance(campo, dict)
        }

        if pk not in field_names:
            inferred_pk = cls._infer_pk_field_name(
                campos
            )

            if inferred_pk:
                model["pk"] = inferred_pk

        return model

    # ==================================================
    # INFERIR PK
    # ==================================================
    @staticmethod
    def _infer_pk_field_name(
        campos,
    ):
        for campo in campos:
            if not isinstance(campo, dict):
                continue

            if campo.get("tipo_base") == "pk":
                return campo.get("nombre")

        for campo in campos:
            if not isinstance(campo, dict):
                continue

            if campo.get("tipo_funcional") == "NumeroSecuencial":
                return campo.get("nombre")

        for campo in campos:
            if not isinstance(campo, dict):
                continue

            nombre = str(
                campo.get("nombre", "")
            ).lower()

            if nombre.startswith("id_"):
                return campo.get("nombre")

        return None