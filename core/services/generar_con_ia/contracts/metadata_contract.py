# core/services/generar_con_ia/contracts/metadata_contract.py

# ==================================================
# SUBESTADOS DEL FLUJO DE METADATA
# ==================================================
METADATA_FLOW_STATES = {
    "metadata_proposal",
    "metadata_revision",
    "metadata_approved",
}

# ==================================================
# ACCIONES ESPECÍFICAS
# ==================================================
METADATA_ACTIONS = {
    "propose_metadata",
    "revise_metadata",
    "approve_metadata",
}

# ==================================================
# DATA KEYS ESPERADAS
# ==================================================
METADATA_DATA_KEYS = {
    "approved_modules",
    "approved_models",
    "approved_pdf_templates",
    "approved_reports",
    "approved_dashboards",

    "proposed_metadata",
    "approved_metadata",

    "changes_requested",
}

# ==================================================
# TRANSICIONES VÁLIDAS
# ==================================================
METADATA_STATE_TRANSITIONS = {

    "metadata_proposal": {
        "metadata_revision",
        "metadata_approved",
    },

    "metadata_revision": {
        "metadata_proposal",
        "metadata_approved",
    },

    "metadata_approved": set(),
}