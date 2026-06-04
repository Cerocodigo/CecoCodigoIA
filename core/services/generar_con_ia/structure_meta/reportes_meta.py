# core/services/generar_con_ia/structure_meta/reportes_meta.py

from core.services.standardize_collections.reportes.constants import (
    REPORT_REQUIRED_FIELDS,
    EXPORTABLE_REQUIRED_FIELDS,
    PARAMETROS_REQUIRED_FIELDS,
    VARIABLE_REQUIRED_FIELDS,
    REFERENCIA_REQUIRED_FIELDS,
    NIVEL_REQUIRED_FIELDS,
    VINCULOS_REQUIRED_FIELDS,
    TOTAL_REQUIRED_FIELDS,
    PDF_EXPORT_REQUIRED_FIELDS,
    PDF_EXPORT_OPTIONAL_FIELDS,
    PDF_COLORES_REQUIRED_FIELDS,
    EXCEL_EXPORT_REQUIRED_FIELDS,
    REPORT_DEFAULTS,
    EXPORTABLE_DEFAULTS,
    PARAMETROS_DEFAULTS,
    VINCULOS_DEFAULTS,
    PDF_EXPORT_DEFAULTS,
    EXCEL_EXPORT_DEFAULTS,
    TOTAL_TYPES,
    PDF_POSITIONS,
    EXCEL_HEADER_VALUES,
    EXCEL_DATA_TYPES,
    MYSQL_DATA_TYPES,
    FORBIDDEN_SQL_WORDS,
)

REPORTES_META = {
    # ==================================================
    # IDENTIFICACIÓN
    # ==================================================
    "collection": "reportes",
    "description": (
        "Define reportes dinámicos complejos multinivel, con consultas SQL por nivel, "
        "parametrización global, vínculos entre niveles y exportación a PDF y Excel."
    ),

    # ==================================================
    # ESTRUCTURA BASE
    # ==================================================
    "required_fields": REPORT_REQUIRED_FIELDS,
    "defaults": REPORT_DEFAULTS,

    # ==================================================
    # REGLAS SEMÁNTICAS
    # ==================================================
    "rules": [
        "El reporte puede combinar elementos de varias tablas o modelos.",
        "El nivel 0 es obligatorio.",
        "Los niveles deben relacionarse de forma sucesiva: 0 -> 1 -> 2 -> ...",
        "Un nivel 0 nunca tiene campo_padre.",
        "Un nivel N solo puede tener campo_hijo si existe el nivel N+1.",
        "Todos los niveles distintos de 0 deben tener campo_padre.",
        "Solo se permite un campo_padre y un campo_hijo por nivel.",
        "Los vínculos no se reemplazan dentro de la query; solo se usan para enlazar visualmente los niveles.",
        "Las columnas visibles deben coincidir exactamente con los alias definidos en la query.",
        "Los parámetros se reemplazan globalmente en todos los niveles.",
        "Las variables son inputs generales del usuario.",
        "Las referencias son inputs de búsqueda sobre una tabla existente.",
        "La query debe ser solo SELECT.",
        "Se prohíbe el uso de palabras SQL destructivas o de mutación.",
        "Los exportables PDF y Excel se generan por nivel y deben respetar la estructura establecida.",
        "El PDF utiliza bloques de configuración por nivel con columnas, largos, líneas, colores y posición.",
        "Excel usa configuración por nivel con cabecera, columnas visibles, tipos de dato y tabulación.",
        "metadata transversal no forma parte de este contrato; esto pertenece a otra fase.",
    ],

    # ==================================================
    # VALIDADORES SEMÁNTICOS
    # ==================================================
    "validators": {
        "forbidden_sql_words": FORBIDDEN_SQL_WORDS,
        "total_types": TOTAL_TYPES,
        "pdf_positions": PDF_POSITIONS,
        "excel_header_values": EXCEL_HEADER_VALUES,
        "excel_data_types": EXCEL_DATA_TYPES,
        "mysql_data_types": MYSQL_DATA_TYPES,
    },

    # ==================================================
    # ESTRUCTURA ROOT
    # ==================================================
    "structure": {
        "root": REPORT_REQUIRED_FIELDS,
        "exportable": EXPORTABLE_REQUIRED_FIELDS,
        "parametros": PARAMETROS_REQUIRED_FIELDS,
        "nivel": NIVEL_REQUIRED_FIELDS,
        "vinculos": VINCULOS_REQUIRED_FIELDS,
        "totales": TOTAL_REQUIRED_FIELDS,

        "pdf_export": PDF_EXPORT_REQUIRED_FIELDS,
        "pdf_export_optional": PDF_EXPORT_OPTIONAL_FIELDS,
        "pdf_colores": PDF_COLORES_REQUIRED_FIELDS,

        "excel_export": EXCEL_EXPORT_REQUIRED_FIELDS,

        "variable": VARIABLE_REQUIRED_FIELDS,
        "referencia": REFERENCIA_REQUIRED_FIELDS,
    },

    # ==================================================
    # DEFAULTS DERIVADOS
    # ==================================================
    "defaults": {
        "exportable": EXPORTABLE_DEFAULTS,
        "parametros": PARAMETROS_DEFAULTS,
        "vinculos": VINCULOS_DEFAULTS,
        "pdf_export": PDF_EXPORT_DEFAULTS,
        "excel_export": EXCEL_EXPORT_DEFAULTS,
    },

    # ==================================================
    # GUÍA SEMÁNTICA DE COMPONENTES
    # ==================================================
    "components": {
        "root": {
            "_id": {
                "type": "slug",
                "required": True,
                "description": (
                    "Identificador único del reporte. Debe usar slug con guiones bajos."
                ),
            },
            "nombre": {
                "type": "string",
                "required": True,
                "description": "Nombre visible del reporte.",
            },
            "descripcion": {
                "type": "string",
                "required": True,
                "description": "Descripción funcional del reporte.",
            },
            "modulos": {
                "type": "array[string]",
                "required": True,
                "description": (
                    "Lista de módulos desde los cuales se puede acceder o ejecutar el reporte."
                ),
            },
            "exportable": {
                "type": "object",
                "required": True,
                "description": "Configuración de exportación a PDF y/o Excel.",
            },
            "parametros": {
                "type": "object",
                "required": True,
                "description": (
                    "Parámetros globales del reporte, usados para reemplazo en todas las queries."
                ),
            },
            "niveles": {
                "type": "array[object]",
                "required": True,
                "description": (
                    "Lista de niveles del reporte. Debe existir al menos el nivel 0."
                ),
            },
            "activo": {
                "type": "boolean",
                "required": True,
                "description": "Indica si el reporte está activo.",
            },
            "version": {
                "type": "integer",
                "required": True,
                "description": "Versión del reporte.",
            },
            "creado_en": {
                "type": "datetime",
                "required": True,
                "description": "Fecha de creación.",
            },
            "actualizado_en": {
                "type": "datetime",
                "required": True,
                "description": "Fecha de última actualización.",
            },
            "creado_por": {
                "type": "string",
                "required": True,
                "description": "Usuario creador del reporte.",
            },
        },

        "exportable": {
            "pdf": {
                "type": "array[object]",
                "required": False,
                "description": (
                    "Configuración PDF por nivel. Cada objeto define el renderizado de un nivel."
                ),
            },
            "excel": {
                "type": "array[object]",
                "required": False,
                "description": (
                    "Configuración Excel por nivel. Cada objeto define cómo se exporta ese nivel."
                ),
            },
        },

        "parametros": {
            "variables": {
                "type": "array[object]",
                "required": True,
                "description": (
                    "Variables globales del reporte. Se reemplazan en todas las queries donde existan."
                ),
                "object_structure": VARIABLE_REQUIRED_FIELDS,
            },
            "referencias": {
                "type": "array[object]",
                "required": True,
                "description": (
                    "Referencias globales del reporte. Se reemplazan en todas las queries donde existan."
                ),
                "object_structure": REFERENCIA_REQUIRED_FIELDS,
            },
        },

        "nivel": {
            "nivel": {
                "type": "integer",
                "required": True,
                "description": "Número de nivel. El nivel 0 es obligatorio.",
            },
            "query": {
                "type": "sql_select",
                "required": True,
                "description": (
                    "Consulta SQL SELECT del nivel. No puede contener palabras prohibidas."
                ),
            },
            "columnas": {
                "type": "array[string]",
                "required": True,
                "description": (
                    "Lista exacta de columnas visibles. Debe coincidir con los alias usados en la query."
                ),
            },
            "vinculos": {
                "type": "object",
                "required": False,
                "description": (
                    "Relación visual entre niveles. Solo se usa para enlazar padre/hijo al renderizar."
                ),
                "object_structure": VINCULOS_REQUIRED_FIELDS,
            },
            "totales": {
                "type": "array[object]",
                "required": False,
                "description": (
                    "Totales agregados del nivel, por ejemplo SUM, COUNT o AVG."
                ),
                "object_structure": TOTAL_REQUIRED_FIELDS,
            },
        },

        "pdf_export": {
            "Nivel": {
                "type": "integer",
                "required": True,
                "description": "Nivel del reporte al que aplica esta configuración PDF.",
            },
            "TabNivel": {
                "type": "integer",
                "required": True,
                "description": "Espaciado izquierdo del nivel en el PDF.",
            },
            "ColumnasMostrar": {
                "type": "string",
                "required": True,
                "description": (
                    "Columnas visibles del nivel o '*' para usar todas las columnas definidas."
                ),
            },
            "Largos": {
                "type": "string",
                "required": True,
                "description": (
                    "Anchos de columnas en PDF o '*' para dejar valor por defecto."
                ),
            },
            "Lineas": {
                "type": "boolean",
                "required": True,
                "description": "Indica si el nivel mostrará bordes o líneas.",
            },
            "MostrarCabecera": {
                "type": "boolean",
                "required": True,
                "description": "Indica si se mostrará cabecera en este nivel.",
            },
            "RepetirCabecera": {
                "type": "boolean",
                "required": True,
                "description": "Se mantiene por compatibilidad, normalmente true.",
            },
            "Colores": {
                "type": "object",
                "required": True,
                "description": "Colores RGB de cabecera y filas.",
            },
            "Posicion": {
                "type": "enum",
                "required": False,
                "allowed_values": sorted(PDF_POSITIONS),
                "description": (
                    "Orientación de la página PDF. Solo se define en el nivel 0."
                ),
            },
        },

        "excel_export": {
            "Nivel": {
                "type": "integer",
                "required": True,
                "description": "Nivel del reporte al que aplica esta configuración Excel.",
            },
            "ConCabecera": {
                "type": "enum",
                "required": True,
                "allowed_values": sorted(EXCEL_HEADER_VALUES),
                "description": "Indica si el nivel mostrará cabecera en Excel.",
            },
            "ColumnasMostrar": {
                "type": "string",
                "required": True,
                "description": (
                    "Columnas visibles del nivel o '*' para usar todas las definidas."
                ),
            },
            "TipoDatoColumnas": {
                "type": "string",
                "required": True,
                "allowed_values": sorted(EXCEL_DATA_TYPES),
                "description": (
                    "Tipo de formato de celdas para las columnas del nivel."
                ),
            },
            "TabNivel": {
                "type": "integer",
                "required": True,
                "description": "Cantidad de celdas vacías a la izquierda en Excel.",
            },
        },

        "totales": {
            "columna": {
                "type": "string",
                "required": True,
                "description": "Nombre exacto de la columna a totalizar.",
            },
            "tipo": {
                "type": "enum",
                "required": True,
                "allowed_values": sorted(TOTAL_TYPES),
                "description": "Tipo de totalización: SUM, COUNT o AVG.",
            },
        },

        "variable": {
            "nombre": {
                "type": "string",
                "required": True,
                "description": "Nombre de la variable usada en la query.",
            },
            "etiqueta": {
                "type": "string",
                "required": True,
                "description": "Etiqueta visible en el formulario previo a ejecutar el reporte.",
            },
            "tipo_dato": {
                "type": "enum",
                "required": True,
                "allowed_values": sorted(MYSQL_DATA_TYPES),
                "description": (
                    "Tipo de dato compatible con MySQL para construir el input del usuario."
                ),
            },
        },

        "referencia": {
            "nombre": {
                "type": "string",
                "required": True,
                "description": "Nombre de la referencia usada en la query.",
            },
            "etiqueta": {
                "type": "string",
                "required": True,
                "description": "Etiqueta visible para el selector de referencia.",
            },
            "tabla": {
                "type": "string",
                "required": True,
                "description": "Tabla origen de la referencia.",
            },
            "campo": {
                "type": "string",
                "required": True,
                "description": "Campo que se extraerá al reemplazar la referencia.",
            },
        },
    },
}