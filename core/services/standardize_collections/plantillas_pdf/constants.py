# core/services/standardize_collections/plantillas_pdf/constants.py
# ==================================================
# Constantes compartidas para colección plantillas_pdf
# ==================================================

# ==================================================
# ROOT REQUIRED
# ==================================================
PDF_TEMPLATE_REQUIRED_FIELDS = {
    "_id",
    "nombre",
    "descripcion",
    "modulo",
    "modelo_id",
    "pagina",
    "segmentos",
    "activo",
}

# ==================================================
# PAGE REQUIRED
# ==================================================
PAGE_REQUIRED_FIELDS = {
    "unidades",
    "ancho",
    "largo",
    "formatNombre",
    "letra",
}

# ==================================================
# SEGMENTS REQUIRED
# ==================================================
SEGMENTS_REQUIRED_FIELDS = {
    "cabecera",
    "detalle",
    "pie",
}

# ==================================================
# BLOCK REQUIRED
# Cabecera
# ==================================================
BLOCK_REQUIRED_FIELDS = {
    "alturaInicial",
    "etiquetas",
    "metadata",
    "graficos",
    "campos",
}

# ==================================================
# PIE BLOCK REQUIRED
# Pie tiene positionFixed adicional
# ==================================================
PIE_BLOCK_REQUIRED_FIELDS = {
    "alturaInicial",
    "positionFixed",
    "etiquetas",
    "metadata",
    "graficos",
    "campos",
}

# ==================================================
# DETAIL BLOCK REQUIRED
# ==================================================
DETAIL_BLOCK_REQUIRED_FIELDS = {
    "alturaInicial",
    "tabla",
    "columnas",
}

# ==================================================
# LABEL REQUIRED
# ==================================================
LABEL_REQUIRED_FIELDS = {
    "valor",
    "x",
    "y",
    "tamano",
    "orientacion",
}

# ==================================================
# METADATA REQUIRED
# ==================================================
METADATA_REQUIRED_FIELDS = {
    "valor",
    "x",
    "y",
    "tamano",
    "orientacion",
}

# ==================================================
# GRAPH REQUIRED
# ==================================================
GRAPH_REQUIRED_FIELDS = {
    "tipo",
    "rgb",
    "x",
    "y",
    "ancho",
    "alto",
}

# ==================================================
# FIELD REQUIRED
# ==================================================
FIELD_REQUIRED_FIELDS = {
    "campo",
    "tipo",
    "formato",
    "x",
    "y",
    "largoMaximo",
    "filasMaximas",
    "tamano",
    "orientacion",
}

# ==================================================
# COLUMN REQUIRED
# ==================================================
COLUMN_REQUIRED_FIELDS = {
    "cabecera",
    "campo",
    "tipo",
    "formato",
    "x",
    "largoMaximo",
    "tamano",
    "orientacion",
}

# ==================================================
# ALIGNMENTS
# ==================================================
VALID_ORIENTATIONS = {
    "izquierda",
    "derecha",
}

# ==================================================
# GRAPH TYPES
# ==================================================
VALID_GRAPH_TYPES = {
    "cuadrado",
    "cuadrado_cir",
    "logo",
}

# ==================================================
# PDF FIELD TYPES
# ==================================================
VALID_FIELD_TYPES = {
    "Texto",
    "Fecha",
    "Numero",
    "CerosFijos",
    "Imagen",
}

# ==================================================
# PDF FIELD FORMATS
# ==================================================
VALID_FIELD_FORMATS = {
    "Texto",
    "Dia",
    "Mes",
    "Anio",
    "Letras_larga",
    "Letras",
    "Normal",
    "DDMMAAAA",
    "LetrasMayusculas",
    "Cheque",
    "Numero",
    "Miles",
    "Dolar",
    "Euro",
    "Porcentaje",
    "Porcentaje_full",
}

PDF_FIELD_FORMATS_BY_TYPE = {
    "Texto": {
        "Texto",
    },
    "Fecha": {
        "Dia",
        "Mes",
        "Anio",
        "Letras_larga",
        "Letras",
        "Normal",
        "DDMMAAAA",
        "LetrasMayusculas",
        "Cheque",
    },
    "Numero": {
        "Numero",
        "Miles",
        "Dolar",
        "Euro",
        "Porcentaje",
        "Porcentaje_full",
    },
    "CerosFijos": set(),
    "Imagen": set(),
}

# ==================================================
# PAGE UNITS
# ==================================================
VALID_PAGE_UNITS = {
    "cm",
    "mm",
    "px",
}

# ==================================================
# PAGE DEFAULTS
# ==================================================
PAGE_DEFAULTS = {
    "unidades": "cm",
    "ancho": 21,
    "largo": 27,
    "formatNombre": [],
    "letra": 10,
}

# ==================================================
# BLOCK DEFAULTS
# ==================================================
BLOCK_DEFAULTS = {
    "alturaInicial": 1,
    "etiquetas": [],
    "metadata": [],
    "graficos": [],
    "campos": [],
}

# ==================================================
# PIE BLOCK DEFAULTS
# ==================================================
PIE_BLOCK_DEFAULTS = {
    "alturaInicial": 1,
    "positionFixed": True,
    "etiquetas": [],
    "metadata": [],
    "graficos": [],
    "campos": [],
}

# ==================================================
# DETAIL BLOCK DEFAULTS
# ==================================================
DETAIL_BLOCK_DEFAULTS = {
    "alturaInicial": 1,
    "tabla": "",
    "columnas": [],
}

# ==================================================
# SEGMENTS DEFAULTS
# ==================================================
SEGMENTS_DEFAULTS = {
    "cabecera": BLOCK_DEFAULTS.copy(),
    "detalle": [],
    "pie": PIE_BLOCK_DEFAULTS.copy(),
}

# ==================================================
# ROOT DEFAULTS
# ==================================================
PDF_TEMPLATE_DEFAULTS = {
    "_id": "",
    "nombre": "",
    "descripcion": "",
    "modulo": "",
    "modelo_id": "",
    "pagina": PAGE_DEFAULTS.copy(),
    "segmentos": SEGMENTS_DEFAULTS.copy(),
    "activo": True,
}

# ==================================================
# DEFAULT POSITION FIXED
# ==================================================
DEFAULT_POSITION_FIXED = True