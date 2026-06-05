# core/services/generar_con_ia/contracts/modulos_contract.py

# ==================================================
# SUBESTADOS DEL FLUJO DE MÓDULOS
# ==================================================
MODULOS_FLOW_STATES = {
    "business_definition",
    "modules_proposal",
    "modules_revision",
    "modules_approved",
}

# ==================================================
# ACCIONES ESPECÍFICAS DE MÓDULOS
# ==================================================
MODULOS_ACTIONS = {
    "request_business_information",
    "propose_modules",
    "revise_modules",
    "approve_modules",
}

# ==================================================
# DATA KEYS ESPERADAS
# ==================================================
MODULOS_DATA_KEYS = {
    "business_description",
    "proposed_modules",
    "approved_modules",
    "changes_requested",
}

# ==================================================
# TRANSICIONES VÁLIDAS
# ==================================================
MODULOS_STATE_TRANSITIONS = {
    "business_definition": {
        "modules_proposal",
    },

    "modules_proposal": {
        "modules_revision",
        "modules_approved",
    },

    "modules_revision": {
        "modules_proposal",
        "modules_approved",
    },

    "modules_approved": set(),
}