# core/services/generar_con_ia/session/session_serializer.py

from dataclasses import asdict

from core.services.generar_con_ia.session.session_model import (
    AISession,
)


class AISessionSerializer:
    """
    Serializador oficial del flujo IA.
    """

    # ==================================================
    # SESSION -> DICT
    # ==================================================
    @staticmethod
    def to_dict(
        session: AISession,
    ):
        return asdict(session)

    # ==================================================
    # DICT -> SESSION
    # ==================================================
    @staticmethod
    def from_dict(
        data,
    ):
        if not isinstance(data, dict):
            return AISession()

        return AISession(

            # ==========================================
            # CONTROL FLUJO
            # ==========================================
            current_flow=data.get(
                "current_flow",
                "modulos_modelos",
            ),

            current_state=data.get(
                "current_state",
                "",
            ),

            # ==========================================
            # NEGOCIO
            # ==========================================
            business_description=data.get(
                "business_description",
                "",
            ),

            # ==========================================
            # CHAT
            # ==========================================
            conversation=data.get(
                "conversation",
                [],
            ),

            # ==========================================
            # CONTROL MODELOS POR MÓDULO
            # ==========================================
            model_module_index=data.get(
                "model_module_index",
                0,
            ),

            current_model_module=data.get(
                "current_model_module",
                {},
            ),

            # ==========================================
            # APROBADOS
            # ==========================================
            approved_modules=data.get(
                "approved_modules",
                [],
            ),

            approved_models=data.get(
                "approved_models",
                [],
            ),

            approved_pdf_templates=data.get(
                "approved_pdf_templates",
                [],
            ),

            approved_reports=data.get(
                "approved_reports",
                [],
            ),

            approved_dashboards=data.get(
                "approved_dashboards",
                [],
            ),

            approved_metadata=data.get(
                "approved_metadata",
                [],
            ),

            # ==========================================
            # PROPUESTAS
            # ==========================================
            proposed_modules=data.get(
                "proposed_modules",
                [],
            ),

            proposed_models=data.get(
                "proposed_models",
                [],
            ),

            proposed_pdf_templates=data.get(
                "proposed_pdf_templates",
                [],
            ),

            proposed_reports=data.get(
                "proposed_reports",
                [],
            ),

            proposed_dashboards=data.get(
                "proposed_dashboards",
                [],
            ),

            proposed_metadata=data.get(
                "proposed_metadata",
                [],
            ),

            # ==========================================
            # CAMBIOS
            # ==========================================
            changes_requested=data.get(
                "changes_requested",
                [],
            ),
        )