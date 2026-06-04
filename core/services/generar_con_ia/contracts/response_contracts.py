# core/services/generar_con_ia/contracts/response_contracts.py

from core.services.generar_con_ia.contracts.common_contract import (
    AI_ACTIONS,
    FLOW_TRANSITIONS,
)

# ==================================================
# CLAVES OBLIGATORIAS
# ==================================================
REQUIRED_RESPONSE_KEYS = {
    "success",
    "action",
    "message",
    "data",
    "transition",
}

# ==================================================
# RESPUESTAS VÁLIDAS DE IA
# ==================================================
VALID_RESPONSE_CONTRACT = {
    "success": bool,
    "action": AI_ACTIONS,
    "message": str,
    "data": dict,
    "transition": FLOW_TRANSITIONS,
}

# ==================================================
# RESPUESTA ERROR ESTÁNDAR
# ==================================================
DEFAULT_ERROR_RESPONSE = {
    "success": False,
    "action": "error",
    "message": "Ha ocurrido un error.",
    "data": {},
    "transition": "stay",
}

# ==================================================
# RESPUESTA INFORMACIÓN ESTÁNDAR
# ==================================================
DEFAULT_INFO_RESPONSE = {
    "success": True,
    "action": "informacion",
    "message": "",
    "data": {},
    "transition": "stay",
}

# ==================================================
# RESPUESTA PREGUNTA ESTÁNDAR
# ==================================================
DEFAULT_QUESTION_RESPONSE = {
    "success": True,
    "action": "pregunta",
    "message": "",
    "data": {},
    "transition": "stay",
}

# ==================================================
# RESPUESTA PROPUESTA ESTÁNDAR
# ==================================================
DEFAULT_PROPOSAL_RESPONSE = {
    "success": True,
    "action": "propuesta",
    "message": "",
    "data": {},
    "transition": "stay",
}

# ==================================================
# RESPUESTA CORRECCIÓN ESTÁNDAR
# ==================================================
DEFAULT_CORRECTION_RESPONSE = {
    "success": True,
    "action": "correccion_requerida",
    "message": "",
    "data": {},
    "transition": "stay",
}