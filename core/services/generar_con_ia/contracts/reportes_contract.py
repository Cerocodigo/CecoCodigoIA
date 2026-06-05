# core/services/generar_con_ia/contracts/reportes_contract.py

# ==================================================
# SUBESTADOS DEL FLUJO DE REPORTES
# ==================================================
REPORTES_FLOW_STATES = {
    "reports_proposal",
    "reports_revision",
    "reports_approved",
}

# ==================================================
# ACCIONES ESPECÍFICAS
# ==================================================
REPORTES_ACTIONS = {
    "propose_reports",
    "revise_reports",
    "approve_reports",
}

# ==================================================
# DATA KEYS ESPERADAS
# ==================================================
REPORTES_DATA_KEYS = {
    "approved_modules",
    "approved_models",
    "approved_pdf_templates",

    "proposed_reports",
    "approved_reports",

    "changes_requested",
}

# ==================================================
# TRANSICIONES VÁLIDAS
# ==================================================
REPORTES_STATE_TRANSITIONS = {

    "reports_proposal": {
        "reports_revision",
        "reports_approved",
    },

    "reports_revision": {
        "reports_proposal",
        "reports_approved",
    },

    "reports_approved": set(),
}