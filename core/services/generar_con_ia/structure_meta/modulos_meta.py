# core/services/generar_con_ia/structure_meta/modulos_meta.py

from core.services.standardize_collections.modulos.constants import (
    MODULOS_REQUIRED_FIELDS,
    PROMPT_CONFIG_REQUIRED_FIELDS,
    PROMPT_CONFIG_OPTIONAL_FIELDS,
    VALID_USOS,
    MODULOS_DEFAULTS,
    PROMPT_CONFIG_DEFAULTS,
    MIN_ENTITY_LENGTH,
    SLUG_REGEX,
)

MODULOS_META = {
    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================
    "collection": "modulos",

    "description": (
        "Define los módulos funcionales del sistema."
    ),

    # ==================================================
    # REGLAS SEMÁNTICAS (IA GUIDANCE)
    # ==================================================
    "rules": [
        "Todo módulo representa un área funcional del negocio.",
        "Todo módulo debe tener al menos una entidad asociada.",
        "Los módulos no definen campos ni estructuras internas.",
        "Los modelos serán definidos posteriormente.",
        "El _id debe ser único y cumplir formato slug.",
    ],

    # ==================================================
    # ESTRUCTURA BASE (DERIVADA DEL CONSTANTS)
    # ==================================================
    "required_fields": sorted(MODULOS_REQUIRED_FIELDS),

    # ==================================================
    # DEFAULTS (DERIVADOS, NO REDEFINIDOS)
    # ==================================================
    "defaults": MODULOS_DEFAULTS,

    # ==================================================
    # VALIDACIÓN DE CAMPOS
    # ==================================================
    "fields": {
        "_id": {
            "type": "slug",
            "required": True,
            "regex": SLUG_REGEX,
        },

        "nombre": {
            "type": "string",
            "required": True,
        },

        "uso": {
            "type": "enum",
            "required": True,
            "allowed_values": sorted(VALID_USOS),
        },

        "activo": {
            "type": "boolean",
            "required": True,
        },

        "descripcion": {
            "type": "string",
            "required": True,
        },

        "entidades": {
            "type": "array[string]",
            "required": True,
            "min_items": MIN_ENTITY_LENGTH,
        },

        "prompt_config": {
            "type": "object",
            "required": True,
            "required_fields": sorted(PROMPT_CONFIG_REQUIRED_FIELDS),
            "optional_fields": sorted(PROMPT_CONFIG_OPTIONAL_FIELDS),
            "defaults": PROMPT_CONFIG_DEFAULTS,
        },
    },
}