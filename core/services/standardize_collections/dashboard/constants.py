# core/services/standardize_collections/dashboard/constants.py
# ==========================================================
# Constantes compartidas para colección dashboard
# ==========================================================

# ==========================================================
# ESTRUCTURA BASE
# ==========================================================
DASHBOARD_REQUIRED_FIELDS = {
    "_id",
    "titulo",
    "descripcion",
    "modeloChart",
    "label",
    "htmlClass",
    "orden",
    "activo",
    "configuracion",
}

# ==========================================================
# MODELOS DISPONIBLES
# ==========================================================
DASHBOARD_MODELS = {
    "Torres",
    "Barras",
    "Pastel",
    "Gauge",
    "Gauge2",
    "Tabla",
    "Calendario",
}

# ==========================================================
# CONFIGURACIÓN REQUERIDA POR MODELO
# ==========================================================
DASHBOARD_CONFIG_REQUIRED_FIELDS = {

    "Torres": {
        "sql",
        "datoX",
        "campoValor",
    },

    "Barras": {
        "sql",
        "datoX",
        "campoValor",
    },

    "Pastel": {
        "sql",
        "datoX",
        "campoValor",
    },

    "Gauge": {
        "sql",
        "datoX",
        "nombreDatoX",
        "nombreDatoY",
    },

    "Gauge2": {
        "sql",
        "datoX",
        "nombreDatoX",
    },

    "Tabla": {
        "sql",
        "datoX",
    },

    "Calendario": {
        "sql",
        "campoTitulo",
        "campoFecha",
        "campoId",
        "campoModulo",
    },
}

# ==========================================================
# DEFAULTS BASE
# ==========================================================
DASHBOARD_DEFAULTS = {
    "descripcion": "",
    "label": "",
    "htmlClass": "col-md-12",
    "orden": 1,
    "activo": True,
    "configuracion": {},
}

# ==========================================================
# SQL PROHIBIDO
# ==========================================================
FORBIDDEN_SQL_WORDS = {
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "REPLACE",
    "RENAME",
    "GRANT",
    "REVOKE",
    "CALL",
    "EXEC",
    "EXECUTE",
}

# ==========================================================
# HTML CLASSES VÁLIDAS
# ==========================================================
VALID_HTML_CLASSES = {
    "col-md-1",
    "col-md-2",
    "col-md-3",
    "col-md-4",
    "col-md-5",
    "col-md-6",
    "col-md-7",
    "col-md-8",
    "col-md-9",
    "col-md-10",
    "col-md-11",
    "col-md-12",
}

# ==========================================================
# DEFAULT CONFIG POR MODELO
# ==========================================================
DASHBOARD_CONFIG_DEFAULTS = {

    "Torres": {
        "sql": "",
        "datoX": "",
        "campoValor": "",
    },

    "Barras": {
        "sql": "",
        "datoX": "",
        "campoValor": "",
    },

    "Pastel": {
        "sql": "",
        "datoX": "",
        "campoValor": "",
    },

    "Gauge": {
        "sql": "",
        "datoX": "",
        "nombreDatoX": "",
        "nombreDatoY": "",
    },

    "Gauge2": {
        "sql": "",
        "datoX": "",
        "nombreDatoX": "",
    },

    "Tabla": {
        "sql": "",
        "datoX": "",
    },

    "Calendario": {
        "sql": "",
        "campoTitulo": "",
        "campoFecha": "",
        "campoId": "",
        "campoModulo": "",
    },
}