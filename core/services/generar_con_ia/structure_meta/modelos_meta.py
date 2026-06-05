# core/services/generar_con_ia/structure_meta/modelos_meta.py

from core.services.modules.constants import (
    MODEL_REQUIRED_FIELDS,
    FIELD_REQUIRED_FIELDS,
    MODEL_DEFAULTS,
    FIELD_DEFAULTS,
    AREAS_ROL,
    ROLES_VALIDOS,
    TIPO_FUNCIONAL_META,
    SQL_TYPE_META,
    CECOD_CONFIG_META,
)

MODELOS_META = {

    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================
    "collection": "modelos",

    "description": (
        "Define los modelos de datos del sistema. "
        "Cada modelo pertenece a un módulo y define la estructura física de almacenamiento."
    ),

    # ==================================================
    # ESTRUCTURA BASE (FUENTE: MODEL_REQUIRED_FIELDS)
    # ==================================================
    "required_fields": MODEL_REQUIRED_FIELDS,

    # ==================================================
    # DEFAULTS (FUENTE: MODEL_DEFAULTS)
    # ==================================================
    "defaults": MODEL_DEFAULTS,

    # ==================================================
    # REGLAS PARA IA (NO ESTRUCTURA, SOLO INTERPRETACIÓN)
    # ==================================================
        "rules": [
        "Todo modelo pertenece a un módulo.",

        "Todo módulo debe tener exactamente un modelo cabecera.",

        "Un módulo nunca puede tener más de un modelo cabecera.",

        "Los modelos detalle son opcionales.",

        "Si existen modelos detalle deben depender funcionalmente del modelo cabecera del módulo.",

        "Los campos definen la estructura física de almacenamiento.",

        "Los nombres técnicos deben usar formato slug.",

        "Los nombres visibles pueden contener espacios.",

        "No generar modelos redundantes.",

        "No generar modelos duplicados dentro del mismo módulo.",

        "Los modelos deben representar entidades reales del negocio.",

        "Los modelos cabecera representan documentos o entidades principales.",

        "Los modelos detalle representan información subordinada a una cabecera.",

        "No crear modelos cabecera que representen la misma entidad con distinto nombre.",
    ],

    # ==================================================
    # VALIDACIÓN DE CAMPOS (DERIVADO DE FIELD_REQUIRED_FIELDS)
    # ==================================================
    "field_required_fields": FIELD_REQUIRED_FIELDS,

    # ==================================================
    # AREAS Y ROLES (DERIVADO DEL SISTEMA CENTRAL)
    # ==================================================
    "roles_validos": ROLES_VALIDOS,
    "areas_por_rol": AREAS_ROL,

    # ==================================================
    # TIPOS FUNCIONALES (FUENTE ÚNICA DE VERDAD)
    # ==================================================
    "tipos_funcionales": TIPO_FUNCIONAL_META,

    # ==================================================
    # TIPOS BASE SQL (VALIDACIÓN + GENERACIÓN)
    # ==================================================
    "sql_types": SQL_TYPE_META,

    # ==================================================
    # CONFIGURACIÓN DE CAMPOS SEGÚN TIPO FUNCIONAL
    # ==================================================
    "tipo_funcional_config": CECOD_CONFIG_META,

    # ==================================================
    # DEFAULTS DE CAMPOS (APLICACIÓN EN NORMALIZACIÓN)
    # ==================================================
    "field_defaults": FIELD_DEFAULTS,
}