# core/services/standardize_collections/metadata/constants.py
# ==================================================
# Constantes compartidas para colección metadata
# ==================================================


# ==================================================
# ESTRUCTURA REQUERIDA
# ==================================================
METADATA_REQUIRED_FIELDS = {
    "_id",
    "variable",
    "valor",
    "tipo",
    "configuracion_ui",
}

CONFIG_UI_REQUIRED_FIELDS = {
    "tipo_html",
    "label",
    "help_text",
    "validaciones",
    "directorio",
}

# ==================================================
# DEFAULTS
# ==================================================
METADATA_DEFAULTS = {
    "valor": None,
}

CONFIG_UI_DEFAULTS = {
    "label": "",
    "help_text": "",
    "validaciones": {},
    "directorio": None,
}

# ==================================================
# RELACIÓN TIPO LÓGICO → TIPOS HTML VÁLIDOS
# ==================================================
TIPO_METADATA_UI_RELATION = {

    # =========================
    # Valores normales
    # =========================
    "valor": {
        "texto",
        "textarea",
        "email",
        "numero",
        "decimal",
        "fecha",
        "select",
    },

    # =========================
    # Imágenes
    # =========================
    "imagen": {
        "imagen",
    },

    # =========================
    # Firmas
    # =========================
    "p12": {
        "p12",
    },
}

# ==================================================
# TIPOS VÁLIDOS DE METADATA
# ==================================================
METADATA_TYPES = set(TIPO_METADATA_UI_RELATION.keys())


# ==================================================
# VALIDACIONES REQUERIDAS POR TIPO HTML
# ==================================================

HTML_TYPE_VALIDATION_STRUCTURE = {

    # =========================
    # Texto simple
    # =========================
    "texto": {
        "min_length",
        "max_length",
        "regex",
    },

    # =========================
    # Textarea
    # =========================
    "textarea": {
        "min_length",
        "max_length",
        "regex",
    },

    # =========================
    # Email
    # =========================
    "email": {
        "min_length",
        "max_length",
        "regex",
    },

    # =========================
    # Número entero
    # =========================
    "numero": {
        "min",
        "max",
    },

    # =========================
    # Decimal
    # =========================
    "decimal": {
        "min",
        "max",
    },

    # =========================
    # Fecha
    # =========================
    "fecha": {
        "min",
        "max",
    },

    # =========================
    # Imagen
    # =========================
    "imagen": {
        "extensiones",
        "max_size_mb",
    },

    # =========================
    # Firmas p12
    # =========================
    "p12": {
        "extensiones",
        "max_size_mb",
    },

    # =========================
    # Select
    # =========================
    "select": {
        "options",
    },
}

# ==================================================
# TIPOS VÁLIDOS DE HTML PARA CONFIGURACIÓN DE UI
# ==================================================
VALID_HTML_TYPES = set(HTML_TYPE_VALIDATION_STRUCTURE.keys())   


# ==================================================
# DEFAULTS DE VALIDACIÓN POR TIPO HTML
# ==================================================
HTML_TYPE_VALIDATION_DEFAULTS = {

    "texto": {
        "min_length": 3,
        "max_length": 150,
        "regex": r"^[a-zA-Z0-9]+$",
    },

    "textarea": {
        "min_length": 3,
        "max_length": 500,
        "regex": r"^[a-zA-Z0-9\s]+$",
    },

    "email": {
        "min_length": 3,
        "max_length": 150,
        "regex": r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
    },

    "numero": {
        "min": 0,
        "max": 1000,
    },

    "decimal": {
        "min": 0,
        "max": 1000,
    },

    "fecha": {
        "min": "2020-01-01",
        "max": "2030-12-31",
    },

    "imagen": {
        "extensiones": [
            ".png",
            ".jpg",
            ".jpeg",
        ],
        "max_size_mb": 2,
    },

    "p12": {
        "extensiones": [
            ".p12",
        ],
        "max_size_mb": 5,
    },

    "select": {
        "options": [],
    },
}


# ==================================================
# TIPOS HTML QUE REPRESENTAN ARCHIVOS
# ==================================================
FILE_HTML_TYPES = {
    "imagen",
    "p12",
}

# ==================================================
# DIRECTORIOS REQUERIDOS PARA ARCHIVOS
# ==================================================
FILE_HTML_DIRECTORIES = {
    "imagen": "imagenes",
    "p12": "firmas",
}

# ==================================================
# TIPOS HTML NUMÉRICOS
# ==================================================
NUMERIC_HTML_TYPES = {
    "numero",
    "decimal",
}

# ==================================================
# TIPOS HTML TEXTUALES
# ==================================================
TEXT_HTML_TYPES = {
    "texto",
    "textarea",
    "email",
}

# ==================================================
# TIPOS HTML CON OPCIONES
# ==================================================
OPTION_HTML_TYPES = {
    "select",
}

