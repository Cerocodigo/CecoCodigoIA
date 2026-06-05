# core/services/generar_con_ia/session/session_model.py

from dataclasses import dataclass, field


@dataclass
class AISession:
    """
    Representa el estado completo del asistente
    de generación guiada por IA.
    """

    # ==================================================
    # CONTROL DE FLUJO
    # ==================================================
    current_flow: str = "modulos_modelos"
    current_state: str = ""

    # ==================================================
    # CONTEXTO DEL NEGOCIO
    # ==================================================
    business_description: str = ""

    # ==================================================
    # HISTORIAL CHAT
    # ==================================================
    conversation: list = field(
        default_factory=list
    )

    # ==================================================
    # CONTROL ITERATIVO DE MODELOS POR MÓDULO
    # ==================================================
    model_module_index: int = 0

    current_model_module: dict = field(
        default_factory=dict
    )

    # ==================================================
    # APROBADOS
    # ==================================================
    approved_modules: list = field(
        default_factory=list
    )

    approved_models: list = field(
        default_factory=list
    )

    approved_pdf_templates: list = field(
        default_factory=list
    )

    approved_reports: list = field(
        default_factory=list
    )

    approved_dashboards: list = field(
        default_factory=list
    )

    approved_metadata: list = field(
        default_factory=list
    )

    # ==================================================
    # PROPUESTAS ACTUALES
    # ==================================================
    proposed_modules: list = field(
        default_factory=list
    )

    proposed_models: list = field(
        default_factory=list
    )

    proposed_pdf_templates: list = field(
        default_factory=list
    )

    proposed_reports: list = field(
        default_factory=list
    )

    proposed_dashboards: list = field(
        default_factory=list
    )

    proposed_metadata: list = field(
        default_factory=list
    )

    # ==================================================
    # CAMBIOS SOLICITADOS
    # ==================================================
    changes_requested: list = field(
        default_factory=list
    )

    # ==================================================
    # UTILIDADES
    # ==================================================
    def add_message(
        self,
        role,
        content,
    ):
        self.conversation.append({
            "role": role,
            "content": content,
        })

    def clear_changes_requested(self):
        self.changes_requested = []

    def reset_proposals(self):
        self.proposed_modules = []
        self.proposed_models = []
        self.proposed_pdf_templates = []
        self.proposed_reports = []
        self.proposed_dashboards = []
        self.proposed_metadata = []