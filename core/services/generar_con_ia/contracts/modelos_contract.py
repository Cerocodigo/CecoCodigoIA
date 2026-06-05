# core/services/generar_con_ia/contracts/modelos_contract.py

# ==================================================
# SUBESTADOS DEL FLUJO DE MODELOS
# ==================================================
MODELOS_FLOW_STATES = {
    "models_proposal",
    "models_revision",
    "models_approved",
}

# ==================================================
# ACCIONES ESPECÍFICAS DE MODELOS
# ==================================================
MODELOS_ACTIONS = {
    "propose_models",
    "revise_models",
    "approve_models",
}

# ==================================================
# DATA KEYS ESPERADAS
# ==================================================
MODELOS_DATA_KEYS = {
    "approved_modules",
    "proposed_models",
    "approved_models",
    "changes_requested",
}

# ==================================================
# REGLAS FUNCIONALES DEL DOMINIO
# ==================================================
MODELOS_DOMAIN_RULES = {
    "required_header_per_module": True,
    "maximum_header_per_module": 1,
    "allow_detail_models": True,
    "minimum_detail_models": 0,
}

# ==================================================
# ROLES VÁLIDOS DE MODELO
# ==================================================
MODEL_ROLES = {
    "cabecera",
    "detalle",
}

# ==================================================
# TRANSICIONES VÁLIDAS
# ==================================================
MODELOS_STATE_TRANSITIONS = {
    "models_proposal": {
        "models_revision",
        "models_approved",
    },

    "models_revision": {
        "models_proposal",
        "models_approved",
    },

    "models_approved": set(),
}