# core/services/standardize_collections/modulos/constants.py
# ==========================================================
# Constantes compartidas para colección modulos
# ==========================================================

# ==========================================================
# ESTRUCTURA BASE
# ==========================================================
MODULOS_REQUIRED_FIELDS = {
    "_id",
    "nombre",
    "uso",
    "activo",
    "descripcion",
    "entidades",
    "creado_en",
    "prompt_config",
}

# ==========================================================
# ESTRUCTURA prompt_config
# ==========================================================
PROMPT_CONFIG_REQUIRED_FIELDS = {
    "enabled",
    "label",
    "descripcion",
}

PROMPT_CONFIG_OPTIONAL_FIELDS = {
    "prompt",
}

# ==========================================================
# USOS VÁLIDOS
# ==========================================================
VALID_USOS = {
    "alto",
    "medio",
    "bajo",
}

# ==========================================================
# DEFAULTS
# ==========================================================
MODULOS_DEFAULTS = {
    "uso": "medio",
    "activo": True,
    "descripcion": "",
    "entidades": [],
    "prompt_config": {},
}

PROMPT_CONFIG_DEFAULTS = {
    "enabled": True,
    "label": "Instrucciones de configuración",
    "descripcion": "",
}

# ==========================================================
# LONGITUDES
# ==========================================================
MIN_ENTITY_LENGTH = 1

# ==========================================================
# VALIDACIÓN SLUG
# ==========================================================
SLUG_REGEX = r"^[a-z0-9_]+$"