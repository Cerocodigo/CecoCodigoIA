# ==================================================
# INTENCIONES INTERPRETADAS DEL USUARIO
# ==================================================
USER_INTENTS = {
    "informacion",
    "aprobar",
    "rechazar",
    "modificar",
    "pregunta",
    "aclaracion",
}

# ==================================================
# ACCIONES DISPONIBLES PARA LA IA
# ==================================================
AI_ACTIONS = {
    "pregunta",
    "propuesta",
    "informacion",
    "correccion_requerida",
    "error",
}

# ==================================================
# CLAVES COMUNES DE RESPUESTA
# ==================================================
COMMON_RESPONSE_KEYS = {
    "success",
    "action",
    "message",
    "data",
}

# ==================================================
# RESULTADOS DE TRANSICIÓN DE FLUJO
# ==================================================
FLOW_TRANSITIONS = {
    "stay",
    "next_step",
    "previous_step",
}