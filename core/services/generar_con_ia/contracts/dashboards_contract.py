# core/services/generar_con_ia/contracts/dashboards_contract.py

# ==================================================
# SUBESTADOS DEL FLUJO DE DASHBOARDS
# ==================================================
DASHBOARDS_FLOW_STATES = {
    "dashboards_proposal",
    "dashboards_revision",
    "dashboards_approved",
}

# ==================================================
# ACCIONES ESPECÍFICAS
# ==================================================
DASHBOARDS_ACTIONS = {
    "propose_dashboards",
    "revise_dashboards",
    "approve_dashboards",
}

# ==================================================
# DATA KEYS ESPERADAS
# ==================================================
DASHBOARDS_DATA_KEYS = {
    "approved_modules",
    "approved_models",
    "approved_reports",

    "proposed_dashboards",
    "approved_dashboards",

    "changes_requested",
}

# ==================================================
# TRANSICIONES VÁLIDAS
# ==================================================
DASHBOARDS_STATE_TRANSITIONS = {

    "dashboards_proposal": {
        "dashboards_revision",
        "dashboards_approved",
    },

    "dashboards_revision": {
        "dashboards_proposal",
        "dashboards_approved",
    },

    "dashboards_approved": set(),
}