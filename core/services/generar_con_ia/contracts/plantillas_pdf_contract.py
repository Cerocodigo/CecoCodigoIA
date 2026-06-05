# core/services/generar_con_ia/contracts/plantillas_pdf_contract.py

# ==================================================
# SUBESTADOS DEL FLUJO DE PLANTILLAS PDF
# ==================================================
PLANTILLAS_PDF_FLOW_STATES = {
    "pdf_proposal",
    "pdf_revision",
    "pdf_approved",
}

# ==================================================
# ACCIONES ESPECÍFICAS
# ==================================================
PLANTILLAS_PDF_ACTIONS = {
    "propose_pdf_templates",
    "revise_pdf_templates",
    "approve_pdf_templates",
}

# ==================================================
# DATA KEYS ESPERADAS
# ==================================================
PLANTILLAS_PDF_DATA_KEYS = {
    "approved_modules",
    "approved_models",
    "proposed_pdf_templates",
    "approved_pdf_templates",
    "changes_requested",
}

# ==================================================
# TRANSICIONES VÁLIDAS
# ==================================================
PLANTILLAS_PDF_STATE_TRANSITIONS = {
    "pdf_proposal": {
        "pdf_revision",
        "pdf_approved",
    },

    "pdf_revision": {
        "pdf_proposal",
        "pdf_approved",
    },

    "pdf_approved": set(),
}