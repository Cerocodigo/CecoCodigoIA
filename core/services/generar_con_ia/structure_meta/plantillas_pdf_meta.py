# core/services/generar_con_ia/structure_meta/plantillas_pdf_meta.py

from core.services.standardize_collections.plantillas_pdf.constants import (
    PDF_TEMPLATE_REQUIRED_FIELDS,
    PAGE_REQUIRED_FIELDS,
    SEGMENTS_REQUIRED_FIELDS,
    BLOCK_REQUIRED_FIELDS,
    PIE_BLOCK_REQUIRED_FIELDS,
    DETAIL_BLOCK_REQUIRED_FIELDS,
    LABEL_REQUIRED_FIELDS,
    METADATA_REQUIRED_FIELDS,
    GRAPH_REQUIRED_FIELDS,
    FIELD_REQUIRED_FIELDS,
    COLUMN_REQUIRED_FIELDS,

    PAGE_DEFAULTS,
    BLOCK_DEFAULTS,
    PIE_BLOCK_DEFAULTS,
    DETAIL_BLOCK_DEFAULTS,
    SEGMENTS_DEFAULTS,
    PDF_TEMPLATE_DEFAULTS,

    VALID_ORIENTATIONS,
    VALID_GRAPH_TYPES,
    VALID_FIELD_TYPES,
    VALID_FIELD_FORMATS,
    PDF_FIELD_FORMATS_BY_TYPE,
    VALID_PAGE_UNITS,
    DEFAULT_POSITION_FIXED,
)

PLANTILLAS_PDF_META = {

    "collection": "plantillas_pdf",

    "description": (
        "Define plantillas de generación de documentos PDF basadas en segmentos, "
        "bloques, textos fijos, metadata, gráficos y campos dinámicos."
    ),

    "required_fields": PDF_TEMPLATE_REQUIRED_FIELDS,

    "defaults": PDF_TEMPLATE_DEFAULTS,

    "rules": [
        "Una plantilla PDF pertenece a un módulo.",
        "modelo_id apunta al modelo cabecera del módulo.",
        "La cabecera usa campos del modelo cabecera.",
        "El detalle usa modelos detalle del mismo módulo.",
        "Si el módulo no tiene modelos detalle, segmentos.detalle debe ser lista vacía.",
        "El pie puede usar campos calculados o campos de cabecera.",
        "metadata representa variables transversales del sistema.",
        "campos representa valores dinámicos del registro actual.",
        "No se deben inventar campos no existentes en los modelos del módulo.",
        "No se deben inventar tablas detalle no existentes.",
        "pie debe incluir positionFixed.",
        "cabecera no debe incluir positionFixed.",
    ],

    "structure": {
        "page": PAGE_REQUIRED_FIELDS,
        "segments": SEGMENTS_REQUIRED_FIELDS,
        "block": BLOCK_REQUIRED_FIELDS,
        "pie_block": PIE_BLOCK_REQUIRED_FIELDS,
        "detail_block": DETAIL_BLOCK_REQUIRED_FIELDS,
        "label": LABEL_REQUIRED_FIELDS,
        "metadata": METADATA_REQUIRED_FIELDS,
        "graph": GRAPH_REQUIRED_FIELDS,
        "field": FIELD_REQUIRED_FIELDS,
        "column": COLUMN_REQUIRED_FIELDS,
    },

    "defaults": {
        "root": PDF_TEMPLATE_DEFAULTS,
        "page": PAGE_DEFAULTS,
        "block": BLOCK_DEFAULTS,
        "pie_block": PIE_BLOCK_DEFAULTS,
        "detail_block": DETAIL_BLOCK_DEFAULTS,
        "segments": SEGMENTS_DEFAULTS,
        "position_fixed": DEFAULT_POSITION_FIXED,
    },

    "validators": {
        "orientations": VALID_ORIENTATIONS,
        "graph_types": VALID_GRAPH_TYPES,
        "field_types": VALID_FIELD_TYPES,
        "field_formats": VALID_FIELD_FORMATS,
        "field_formats_by_type": PDF_FIELD_FORMATS_BY_TYPE,
        "page_units": VALID_PAGE_UNITS,
    },
}