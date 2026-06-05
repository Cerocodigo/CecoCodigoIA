# core/services/generar_con_ia/structure_meta/metadata_meta.py

from core.services.standardize_collections.metadata.constants import (
    METADATA_REQUIRED_FIELDS,
    CONFIG_UI_REQUIRED_FIELDS,
    METADATA_DEFAULTS,
    CONFIG_UI_DEFAULTS,
    TIPO_METADATA_UI_RELATION,
    METADATA_TYPES,
    HTML_TYPE_VALIDATION_STRUCTURE,
    VALID_HTML_TYPES,
    HTML_TYPE_VALIDATION_DEFAULTS,
    FILE_HTML_TYPES,
    FILE_HTML_DIRECTORIES,
    NUMERIC_HTML_TYPES,
    TEXT_HTML_TYPES,
    OPTION_HTML_TYPES,
)

METADATA_META = {
    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================
    "collection": "metadata",
    "description": (
        "Define valores transversales del negocio que no pertenecen a un registro "
        "específico, sino al contexto general de la empresa y que serán usados por "
        "plantillas_pdf, reportes y otros usos futuros."
    ),

    # ==================================================
    # ESTRUCTURA BASE
    # ==================================================
    "required_fields": METADATA_REQUIRED_FIELDS,
    "defaults": METADATA_DEFAULTS,

    # ==================================================
    # REGLAS SEMÁNTICAS
    # ==================================================
    "rules": [
        "La metadata representa información transversal del negocio, no datos por registro.",
        "El valor lo completa el usuario en el frontend mediante un formulario dinámico.",
        "La IA define la estructura, pero no inventa los valores finales de metadata.",
        "configuracion_ui define cómo se renderiza el campo en la interfaz.",
        "tipo determina la relación válida entre el tipo lógico y el tipo_html.",
        "tipo_html debe pertenecer a VALID_HTML_TYPES.",
        "Las validaciones dependen del tipo_html seleccionado.",
        "Si el tipo_html representa un archivo, debe usar un directorio válido según FILE_HTML_DIRECTORIES.",
        "La metadata se utiliza principalmente como fuente transversal para plantillas_pdf.",
    ],

    # ==================================================
    # TIPOS DE METADATA
    # ==================================================
    "types": METADATA_TYPES,

    # ==================================================
    # RELACIÓN TIPO LÓGICO → TIPO HTML
    # ==================================================
    "type_ui_relation": TIPO_METADATA_UI_RELATION,

    # ==================================================
    # ESTRUCTURA DE CONFIGURACIÓN UI
    # ==================================================
    "config_ui_required_fields": CONFIG_UI_REQUIRED_FIELDS,
    "config_ui_defaults": CONFIG_UI_DEFAULTS,

    # ==================================================
    # ESTRUCTURA DE VALIDACIONES UI
    # ==================================================
    "html_validation_structure": HTML_TYPE_VALIDATION_STRUCTURE,
    "html_validation_defaults": HTML_TYPE_VALIDATION_DEFAULTS,

    # ==================================================
    # CLASIFICACIÓN DE TIPOS HTML
    # ==================================================
    "valid_html_types": VALID_HTML_TYPES,
    "file_html_types": FILE_HTML_TYPES,
    "file_html_directories": FILE_HTML_DIRECTORIES,
    "numeric_html_types": NUMERIC_HTML_TYPES,
    "text_html_types": TEXT_HTML_TYPES,
    "option_html_types": OPTION_HTML_TYPES,

    # ==================================================
    # GUIA DE CAMPOS
    # ==================================================
    "fields": {
        "_id": {
            "type": "slug",
            "required": True,
            "description": (
                "Identificador técnico único de la metadata."
            ),
        },

        "variable": {
            "type": "string",
            "required": True,
            "description": (
                "Nombre lógico de la variable transversal. "
                "Debe coincidir con la clave que usará el frontend y las plantillas."
            ),
        },

        "valor": {
            "type": "any",
            "required": True,
            "default": METADATA_DEFAULTS["valor"],
            "description": (
                "Valor transversal completado por el usuario en el frontend. "
                "La IA no lo inventa. En la UI se mostrará vacío inicialmente hasta que el usuario lo complete."
            ),
        },

        "tipo": {
            "type": "enum",
            "required": True,
            "allowed_values": sorted(METADATA_TYPES),
            "description": (
                "Tipo lógico de la metadata. Determina qué tipo_html y validaciones son válidas."
            ),
        },

        "configuracion_ui": {
            "type": "object",
            "required": True,
            "required_fields": sorted(CONFIG_UI_REQUIRED_FIELDS),
            "defaults": CONFIG_UI_DEFAULTS,
            "description": (
                "Configuración que usa el frontend para construir el formulario dinámico."
            ),
        },
    },

    # ==================================================
    # GUIA DE CONFIGURACION_UI
    # ==================================================
    "configuracion_ui_fields": {
        "tipo_html": {
            "type": "enum",
            "required": True,
            "allowed_values": sorted(VALID_HTML_TYPES),
            "description": (
                "Tipo de control HTML que renderizará el frontend."
            ),
        },

        "label": {
            "type": "string",
            "required": True,
            "default": CONFIG_UI_DEFAULTS["label"],
            "description": (
                "Texto visible del campo en el formulario."
            ),
        },

        "help_text": {
            "type": "string",
            "required": True,
            "default": CONFIG_UI_DEFAULTS["help_text"],
            "description": (
                "Texto de ayuda mostrado al usuario."
            ),
        },

        "validaciones": {
            "type": "object",
            "required": True,
            "default": CONFIG_UI_DEFAULTS["validaciones"],
            "description": (
                "Conjunto de validaciones asociadas al tipo_html seleccionado."
            ),
        },

        "directorio": {
            "type": "string",
            "required": False,
            "default": CONFIG_UI_DEFAULTS["directorio"],
            "description": (
                "Directorio destino para tipos de archivo como imagen o p12."
            ),
        },
    },
}