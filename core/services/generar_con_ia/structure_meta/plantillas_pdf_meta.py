# core/services/generar_con_ia/structure_meta/plantillas_pdf_meta.py

from core.services.standardize_collections.plantillas_pdf.constants import (
    PDF_TEMPLATE_REQUIRED_FIELDS,
    PAGE_REQUIRED_FIELDS,
    SEGMENTS_REQUIRED_FIELDS,
    BLOCK_REQUIRED_FIELDS,
    DETAIL_BLOCK_REQUIRED_FIELDS,
    LABEL_REQUIRED_FIELDS,
    METADATA_REQUIRED_FIELDS,
    GRAPH_REQUIRED_FIELDS,
    FIELD_REQUIRED_FIELDS,
    COLUMN_REQUIRED_FIELDS,

    PAGE_DEFAULTS,
    BLOCK_DEFAULTS,
    DETAIL_BLOCK_DEFAULTS,
    SEGMENTS_DEFAULTS,
    PDF_TEMPLATE_DEFAULTS,

    VALID_ORIENTATIONS,
    VALID_GRAPH_TYPES,
    VALID_FIELD_TYPES,
    VALID_FIELD_FORMATS,
    VALID_PAGE_UNITS,
    DEFAULT_POSITION_FIXED,
)

PLANTILLAS_PDF_META = {

    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================
    "collection": "plantillas_pdf",

    "description": (
        "Define plantillas de generación de documentos PDF basadas en estructura de bloques, "
        "segmentos y datos dinámicos."
    ),

    # ==================================================
    # ESTRUCTURA BASE (DERIVADA DE CONSTANTS)
    # ==================================================
    "required_fields": PDF_TEMPLATE_REQUIRED_FIELDS,

    "defaults": PDF_TEMPLATE_DEFAULTS,

    # ==================================================
    # REGLAS SEMÁNTICAS (CLAVE PARA IA)
    # ==================================================
    "rules": [

        "Una plantilla PDF define la estructura visual completa de un documento.",

        "Cada plantilla se compone de segmentos: cabecera, detalle y pie.",

        "Los bloques controlan la disposición interna de cada segmento.",

        "alturaInicial define el espaciado vertical entre bloques en centímetros.",

        "etiquetas representan texto fijo (hardcoded) que no cambia por registro.",

        "graficos representan elementos decorativos (líneas, formas, bordes, logos).",

        "campos representan valores dinámicos que provienen del registro actual.",

        "metadata representa valores transversales del sistema (empresa, RUC, logos, datos administrativos).",

        "metadata NO depende del registro, sino del contexto del negocio.",

        "campos SI dependen del registro actual procesado.",

        "Los bloques deben mantener consistencia visual en todos los registros.",

        "No se deben inventar campos no existentes en el modelo base.",

    ],

    # ==================================================
    # VALIDACIÓN DE ESTRUCTURA (DERIVADO CONSTANTS)
    # ==================================================
    "structure": {
        "page": PAGE_REQUIRED_FIELDS,
        "segments": SEGMENTS_REQUIRED_FIELDS,
        "block": BLOCK_REQUIRED_FIELDS,
        "detail_block": DETAIL_BLOCK_REQUIRED_FIELDS,
        "label": LABEL_REQUIRED_FIELDS,
        "metadata": METADATA_REQUIRED_FIELDS,
        "graph": GRAPH_REQUIRED_FIELDS,
        "field": FIELD_REQUIRED_FIELDS,
        "column": COLUMN_REQUIRED_FIELDS,
    },

    # ==================================================
    # DEFAULTS ESTRUCTURALES
    # ==================================================
    "defaults": {
        "page": PAGE_DEFAULTS,
        "block": BLOCK_DEFAULTS,
        "detail_block": DETAIL_BLOCK_DEFAULTS,
        "segments": SEGMENTS_DEFAULTS,
        "position_fixed": DEFAULT_POSITION_FIXED,
    },

    # ==================================================
    # VALIDACIONES PERMITIDAS
    # ==================================================
    "validators": {
        "orientations": VALID_ORIENTATIONS,
        "graph_types": VALID_GRAPH_TYPES,
        "field_types": VALID_FIELD_TYPES,
        "field_formats": VALID_FIELD_FORMATS,
        "page_units": VALID_PAGE_UNITS,
    },
}