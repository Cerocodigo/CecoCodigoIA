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
# ==================================================
BLOCK_REQUIRED_FIELDS = {
    "alturaInicial",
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
# PAGE DEFAULTS
# ==================================================
PAGE_DEFAULTS = {
    "unidades": "cm",
    "ancho": 21,
    "largo": 29.7,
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
# DETAIL BLOCK DEFAULTS
# ==================================================
DETAIL_BLOCK_DEFAULTS = {
    "alturaInicial": 1,
    "tabla": "",
    "columnas": [],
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
    "Numero",
    "Decimal",
    "Fecha",
}

# ==================================================
# PDF FIELD FORMAT
# ==================================================
VALID_FIELD_FORMATS = {
    "Texto",
    "Numero",
    "Decimal",
    "Fecha",
    "Moneda",
    "Porcentaje",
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
# ROOT DEFAULTS
# ==================================================
PDF_TEMPLATE_DEFAULTS = {
    "descripcion": "",
}

# ==================================================
# SEGMENTS DEFAULTS
# ==================================================
SEGMENTS_DEFAULTS = {
    "cabecera": {},
    "detalle": [],
    "pie": {},
}

# ==================================================
# DEFAULT POSITION FIXED
# ==================================================
DEFAULT_POSITION_FIXED = True