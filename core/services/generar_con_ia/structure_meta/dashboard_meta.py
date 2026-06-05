# core/services/generar_con_ia/structure_meta/dashboard_meta.py

from core.services.standardize_collections.dashboard.constants import (
    DASHBOARD_REQUIRED_FIELDS,
    DASHBOARD_MODELS,
    DASHBOARD_CONFIG_REQUIRED_FIELDS,
    DASHBOARD_DEFAULTS,
    DASHBOARD_CONFIG_DEFAULTS,
    FORBIDDEN_SQL_WORDS,
    VALID_HTML_CLASSES,
)

DASHBOARD_META = {
    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================
    "collection": "dashboard",
    "description": (
        "Define widgets y paneles de dashboard basados en consultas SQL y "
        "modelos visuales predefinidos."
    ),

    # ==================================================
    # ESTRUCTURA BASE
    # ==================================================
    "required_fields": DASHBOARD_REQUIRED_FIELDS,
    "defaults": DASHBOARD_DEFAULTS,

    # ==================================================
    # REGLAS SEMÁNTICAS
    # ==================================================
    "rules": [
        "Cada dashboard representa un bloque visual independiente dentro del tablero.",
        "El campo modeloChart determina el tipo visual del dashboard.",
        "La configuración depende del modelo visual seleccionado.",
        "La query debe ser una consulta segura y no puede contener palabras prohibidas.",
        "El campo htmlClass controla el ancho visual del bloque dentro del grid.",
        "El orden define la posición visual del dashboard en pantalla.",
        "La configuración SQL debe devolver los datos necesarios para el modelo visual.",
        "El sistema debe permitir múltiples dashboards por tablero.",
        "El campo activo controla si el dashboard se renderiza o no.",
    ],

    # ==================================================
    # MODELOS VISUALES
    # ==================================================
    "models": DASHBOARD_MODELS,

    # ==================================================
    # ESTRUCTURA DE CONFIGURACIÓN POR MODELO
    # ==================================================
    "config_required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS,
    "config_defaults": DASHBOARD_CONFIG_DEFAULTS,

    # ==================================================
    # VALIDADORES
    # ==================================================
    "validators": {
        "forbidden_sql_words": FORBIDDEN_SQL_WORDS,
        "html_classes": VALID_HTML_CLASSES,
    },

    # ==================================================
    # GUIA DE CAMPOS
    # ==================================================
    "fields": {
        "_id": {
            "type": "slug",
            "required": True,
            "description": "Identificador técnico único del dashboard.",
        },

        "titulo": {
            "type": "string",
            "required": True,
            "description": "Título visible del widget.",
        },

        "descripcion": {
            "type": "string",
            "required": True,
            "description": "Descripción funcional del dashboard.",
        },

        "modeloChart": {
            "type": "enum",
            "required": True,
            "allowed_values": sorted(DASHBOARD_MODELS),
            "description": "Modelo visual del dashboard.",
        },

        "label": {
            "type": "string",
            "required": True,
            "description": "Etiqueta corta del widget.",
        },

        "htmlClass": {
            "type": "enum",
            "required": True,
            "allowed_values": sorted(VALID_HTML_CLASSES),
            "description": "Clase HTML del grid Bootstrap usada para el ancho visual.",
        },

        "orden": {
            "type": "integer",
            "required": True,
            "description": "Orden visual dentro del tablero.",
        },

        "activo": {
            "type": "boolean",
            "required": True,
            "description": "Indica si el dashboard está activo.",
        },

        "configuracion": {
            "type": "object",
            "required": True,
            "description": (
                "Configuración específica según el modelo visual seleccionado."
            ),
        },
    },

    # ==================================================
    # GUIA DE CONFIGURACIÓN POR MODELO
    # ==================================================
    "configuracion_por_modelo": {
        "Torres": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Torres"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Torres"],
        },
        "Barras": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Barras"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Barras"],
        },
        "Pastel": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Pastel"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Pastel"],
        },
        "Gauge": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Gauge"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Gauge"],
        },
        "Gauge2": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Gauge2"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Gauge2"],
        },
        "Tabla": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Tabla"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Tabla"],
        },
        "Calendario": {
            "required_fields": DASHBOARD_CONFIG_REQUIRED_FIELDS["Calendario"],
            "defaults": DASHBOARD_CONFIG_DEFAULTS["Calendario"],
        },
    },
}