# core/services/generar_con_ia/session/session_loader.py

from core.services.generar_con_ia.session.session_model import (
    AISession,
)


class AISessionLoader:
    """
    Construye el contexto consumible por los flows.

    Objetivo:

    Evitar que cada flow tenga que conocer
    la estructura interna de AISession.

    Todos los flows recibirán siempre un
    contexto homogéneo.
    """

    # ==================================================
    # LOAD FULL CONTEXT
    # ==================================================
    @classmethod
    def load_context(
        cls,
        session: AISession,
    ):
        """
        Retorna el contexto completo
        utilizado por los flows.
        """

        return {

            # ==========================================
            # CONTROL FLUJO
            # ==========================================
            "current_flow": session.current_flow,
            "current_state": session.current_state,

            # ==========================================
            # NEGOCIO
            # ==========================================
            "business_description": (
                session.business_description
            ),

            # ==========================================
            # CHAT
            # ==========================================
            "conversation": (
                session.conversation
            ),

            # ==========================================
            # APROBADOS
            # ==========================================
            "approved_modules": (
                session.approved_modules
            ),

            "approved_models": (
                session.approved_models
            ),

            "approved_pdf_templates": (
                session.approved_pdf_templates
            ),

            "approved_reports": (
                session.approved_reports
            ),

            "approved_dashboards": (
                session.approved_dashboards
            ),

            "approved_metadata": (
                session.approved_metadata
            ),

            # ==========================================
            # PROPUESTAS
            # ==========================================
            "proposed_modules": (
                session.proposed_modules
            ),

            "proposed_models": (
                session.proposed_models
            ),

            "proposed_pdf_templates": (
                session.proposed_pdf_templates
            ),

            "proposed_reports": (
                session.proposed_reports
            ),

            "proposed_dashboards": (
                session.proposed_dashboards
            ),

            "proposed_metadata": (
                session.proposed_metadata
            ),

            # ==========================================
            # CAMBIOS
            # ==========================================
            "changes_requested": (
                session.changes_requested
            ),
        }

    # ==================================================
    # LOAD CHAT CONTEXT
    # ==================================================
    @classmethod
    def load_chat_context(
        cls,
        session: AISession,
    ):
        """
        Contexto mínimo para IA.
        """

        return {
            "business_description": (
                session.business_description
            ),

            "conversation": (
                session.conversation
            ),
        }

    # ==================================================
    # LOAD APPROVED CONTEXT
    # ==================================================
    @classmethod
    def load_approved_context(
        cls,
        session: AISession,
    ):
        """
        Información aprobada
        hasta el momento.
        """

        return {

            "approved_modules": (
                session.approved_modules
            ),

            "approved_models": (
                session.approved_models
            ),

            "approved_pdf_templates": (
                session.approved_pdf_templates
            ),

            "approved_reports": (
                session.approved_reports
            ),

            "approved_dashboards": (
                session.approved_dashboards
            ),

            "approved_metadata": (
                session.approved_metadata
            ),
        }

    # ==================================================
    # LOAD PROPOSALS CONTEXT
    # ==================================================
    @classmethod
    def load_proposals_context(
        cls,
        session: AISession,
    ):
        """
        Últimas propuestas
        generadas por la IA.
        """

        return {

            "proposed_modules": (
                session.proposed_modules
            ),

            "proposed_models": (
                session.proposed_models
            ),

            "proposed_pdf_templates": (
                session.proposed_pdf_templates
            ),

            "proposed_reports": (
                session.proposed_reports
            ),

            "proposed_dashboards": (
                session.proposed_dashboards
            ),

            "proposed_metadata": (
                session.proposed_metadata
            ),
        }

    # ==================================================
    # LOAD FLOW CONTEXT
    # ==================================================
    @classmethod
    def load_flow_context(
        cls,
        session: AISession,
    ):
        """
        Estado actual del flujo.
        """

        return {
            "current_flow": (
                session.current_flow
            ),

            "current_state": (
                session.current_state
            ),
        }