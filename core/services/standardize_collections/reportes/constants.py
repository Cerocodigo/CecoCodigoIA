# core/services/standardize_collections/reportes/constants.py
# ==================================================
# Constantes compartidas para colección reportes
# ==================================================

# ==================================================
# CAMPOS REQUERIDOS ROOT
# ==================================================
REPORT_REQUIRED_FIELDS = {
    "_id",
    "nombre",
    "descripcion",
    "modulos",
    "exportable",
    "parametros",
    "niveles",
    "activo",
    "version",
    "creado_en",
    "actualizado_en",
    "creado_por",
}

# ==================================================
# CAMPOS EXPORTABLE
# ==================================================
EXPORTABLE_REQUIRED_FIELDS = {
    "pdf",
    "excel",
}

# ==================================================
# CAMPOS PARAMETROS
# ==================================================
PARAMETROS_REQUIRED_FIELDS = {
    "variables",
    "referencias",
}

# ==================================================
# CAMPOS VARIABLES
# ==================================================
VARIABLE_REQUIRED_FIELDS = {
    "nombre",
    "etiqueta",
    "tipo_dato",
}

# ==================================================
# CAMPOS REFERENCIAS
# ==================================================
REFERENCIA_REQUIRED_FIELDS = {
    "nombre",
    "etiqueta",
    "tabla",
    "campo",
}

# ==================================================
# CAMPOS NIVELES
# ==================================================
NIVEL_REQUIRED_FIELDS = {
    "nivel",
    "query",
    "columnas",
    "vinculos",
    "totales",
}

# ==================================================
# CAMPOS VINCULOS
# ==================================================
VINCULOS_REQUIRED_FIELDS = {
    "campo_padre",
    "campo_hijo",
}

# ==================================================
# CAMPOS TOTALES
# ==================================================
TOTAL_REQUIRED_FIELDS = {
    "columna",
    "tipo",
}

# ==================================================
# CAMPOS EXPORTABLE PDF
# ==================================================
PDF_EXPORT_REQUIRED_FIELDS = {
    "Nivel",
    "TabNivel",
    "ColumnasMostrar",
    "Largos",
    "Lineas",
    "MostrarCabecera",
    "RepetirCabecera",
    "Colores",
}

PDF_EXPORT_OPTIONAL_FIELDS = {
    "Posicion",
}

PDF_COLORES_REQUIRED_FIELDS = {
    "cabecera",
    "filas",
}

# ==================================================
# CAMPOS EXPORTABLE EXCEL
# ==================================================
EXCEL_EXPORT_REQUIRED_FIELDS = {
    "Nivel",
    "ConCabecera",
    "ColumnasMostrar",
    "TipoDatoColumnas",
    "TabNivel",
}

# ==================================================
# DEFAULTS ROOT
# ==================================================
REPORT_DEFAULTS = {
    "descripcion": "",
    "modulos": [],
    "activo": True,
    "version": 1,
    "creado_por": "owner",
}

# ==================================================
# DEFAULTS EXPORTABLE
# ==================================================
EXPORTABLE_DEFAULTS = {
    "pdf": [],
    "excel": [],
}

# ==================================================
# DEFAULTS PARAMETROS
# ==================================================
PARAMETROS_DEFAULTS = {
    "variables": [],
    "referencias": [],
}

# ==================================================
# DEFAULTS VINCULOS
# ==================================================
VINCULOS_DEFAULTS = {
    "campo_padre": None,
    "campo_hijo": None,
}

# ==================================================
# DEFAULTS PDF EXPORT
# ==================================================
PDF_EXPORT_DEFAULTS = {
    "TabNivel": 10,
    "ColumnasMostrar": "*",
    "Largos": "*",
    "Lineas": True,
    "MostrarCabecera": True,
    "RepetirCabecera": True,
    "Colores": {
        "cabecera": [255, 255, 255],
        "filas": [255, 255, 255],
    },
}

# ==================================================
# DEFAULTS EXCEL EXPORT
# ==================================================
EXCEL_EXPORT_DEFAULTS = {
    "ConCabecera": "Si",
    "ColumnasMostrar": "*",
    "TipoDatoColumnas": "*",
    "TabNivel": 1,
}

# ==================================================
# TIPOS TOTALES
# ==================================================
TOTAL_TYPES = {
    "SUM",
    "COUNT",
    "AVG",
}

# ==================================================
# POSICIONES PDF
# ==================================================
PDF_POSITIONS = {
    "Horizontal",
    "Vertical",
}

# ==================================================
# VALORES EXCEL
# ==================================================
EXCEL_HEADER_VALUES = {
    "Si",
    "No",
}

# ==================================================
# TIPOS DATO EXCEL
# ==================================================
EXCEL_DATA_TYPES = {
    "textGeneral",
    "numberGeneral",
    "date",
    "dateTime",
    "number2Decimals",
    "number6Decimals",
}

# ==================================================
# MYSQL TYPES
# ==================================================
MYSQL_DATA_TYPES = {
    "varchar",
    "char",
    "text",
    "longtext",
    "int",
    "bigint",
    "decimal",
    "float",
    "double",
    "date",
    "datetime",
    "timestamp",
    "boolean",
}

# ==================================================
# QUERY PROHIBIDA
# ==================================================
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