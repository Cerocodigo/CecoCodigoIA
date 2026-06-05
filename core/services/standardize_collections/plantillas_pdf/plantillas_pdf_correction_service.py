# core/services/standardize_collections/plantillas_pdf/plantillas_pdf_correction_service.py

import copy

from core.services.standardize_collections.plantillas_pdf.constants import (
    PDF_TEMPLATE_REQUIRED_FIELDS,
    PDF_TEMPLATE_DEFAULTS,
    PAGE_REQUIRED_FIELDS,
    PAGE_DEFAULTS,
    SEGMENTS_REQUIRED_FIELDS,
    SEGMENTS_DEFAULTS,
    BLOCK_REQUIRED_FIELDS,
    BLOCK_DEFAULTS,
    PIE_BLOCK_REQUIRED_FIELDS,
    PIE_BLOCK_DEFAULTS,
    DETAIL_BLOCK_REQUIRED_FIELDS,
    DETAIL_BLOCK_DEFAULTS,
    LABEL_REQUIRED_FIELDS,
    METADATA_REQUIRED_FIELDS,
    GRAPH_REQUIRED_FIELDS,
    FIELD_REQUIRED_FIELDS,
    COLUMN_REQUIRED_FIELDS,
    VALID_ORIENTATIONS,
    VALID_GRAPH_TYPES,
    VALID_FIELD_TYPES,
    PDF_FIELD_FORMATS_BY_TYPE,
)


class PlantillasPDFCorrectionService:

    @classmethod
    def correct(cls, data):
        pdf = copy.deepcopy(data)

        changes = []

        if not isinstance(pdf, dict):
            pdf = copy.deepcopy(PDF_TEMPLATE_DEFAULTS)
            changes.append("root reiniciado")

            return {
                "corrected_data": pdf,
                "changes": changes,
            }

        cls._normalize_dict(
            pdf,
            PDF_TEMPLATE_REQUIRED_FIELDS,
            PDF_TEMPLATE_DEFAULTS,
            "root",
            changes,
        )

        if not isinstance(pdf.get("pagina"), dict):
            pdf["pagina"] = copy.deepcopy(PAGE_DEFAULTS)
            changes.append("pagina reiniciada")

        cls._normalize_dict(
            pdf["pagina"],
            PAGE_REQUIRED_FIELDS,
            PAGE_DEFAULTS,
            "pagina",
            changes,
        )

        if not isinstance(pdf.get("segmentos"), dict):
            pdf["segmentos"] = copy.deepcopy(SEGMENTS_DEFAULTS)
            changes.append("segmentos reiniciado")

        cls._normalize_dict(
            pdf["segmentos"],
            SEGMENTS_REQUIRED_FIELDS,
            SEGMENTS_DEFAULTS,
            "segmentos",
            changes,
        )

        if not isinstance(pdf["segmentos"].get("cabecera"), dict):
            pdf["segmentos"]["cabecera"] = copy.deepcopy(BLOCK_DEFAULTS)
            changes.append("segmentos.cabecera reiniciado")

        if not isinstance(pdf["segmentos"].get("pie"), dict):
            pdf["segmentos"]["pie"] = copy.deepcopy(PIE_BLOCK_DEFAULTS)
            changes.append("segmentos.pie reiniciado")

        cls._normalize_block(
            pdf["segmentos"]["cabecera"],
            "segmentos.cabecera",
            changes,
        )

        cls._normalize_pie_block(
            pdf["segmentos"]["pie"],
            "segmentos.pie",
            changes,
        )

        detalle = pdf["segmentos"].get("detalle")

        if not isinstance(detalle, list):
            pdf["segmentos"]["detalle"] = []
            changes.append("segmentos.detalle reiniciado")

        else:
            for index, block in enumerate(detalle):
                cls._normalize_detail_block(
                    block,
                    f"segmentos.detalle[{index}]",
                    changes,
                )

        return {
            "corrected_data": pdf,
            "changes": changes,
        }

    @classmethod
    def _normalize_block(
        cls,
        block,
        path,
        changes,
    ):
        cls._normalize_dict(
            block,
            BLOCK_REQUIRED_FIELDS,
            BLOCK_DEFAULTS,
            path,
            changes,
        )

        cls._normalize_visual_items(
            block,
            path,
            changes,
        )

    @classmethod
    def _normalize_pie_block(
        cls,
        block,
        path,
        changes,
    ):
        cls._normalize_dict(
            block,
            PIE_BLOCK_REQUIRED_FIELDS,
            PIE_BLOCK_DEFAULTS,
            path,
            changes,
        )

        cls._normalize_visual_items(
            block,
            path,
            changes,
        )

        if not isinstance(block.get("positionFixed"), bool):
            block["positionFixed"] = True
            changes.append(f"{path}.positionFixed corregido")

    @classmethod
    def _normalize_detail_block(
        cls,
        block,
        path,
        changes,
    ):
        if not isinstance(block, dict):
            return

        cls._normalize_dict(
            block,
            DETAIL_BLOCK_REQUIRED_FIELDS,
            DETAIL_BLOCK_DEFAULTS,
            path,
            changes,
        )

        columnas = block.get("columnas")

        if not isinstance(columnas, list):
            block["columnas"] = []
            changes.append(f"{path}.columnas reiniciado")
            return

        for index, column in enumerate(columnas):
            if not isinstance(column, dict):
                columnas[index] = {}
                column = columnas[index]
                changes.append(f"{path}.columnas[{index}] reiniciado")

            cls._normalize_dict(
                column,
                COLUMN_REQUIRED_FIELDS,
                {},
                f"{path}.columnas[{index}]",
                changes,
            )

            cls._normalize_pdf_type_format(
                item=column,
                path=f"{path}.columnas[{index}]",
                changes=changes,
            )

            cls._normalize_orientation(
                item=column,
                path=f"{path}.columnas[{index}]",
                changes=changes,
            )

    @classmethod
    def _normalize_visual_items(
        cls,
        block,
        path,
        changes,
    ):
        cls._normalize_list_of_dicts(
            parent=block,
            key="etiquetas",
            required_fields=LABEL_REQUIRED_FIELDS,
            path=f"{path}.etiquetas",
            changes=changes,
            normalize_callback=cls._normalize_orientation,
        )

        cls._normalize_list_of_dicts(
            parent=block,
            key="metadata",
            required_fields=METADATA_REQUIRED_FIELDS,
            path=f"{path}.metadata",
            changes=changes,
            normalize_callback=cls._normalize_orientation,
        )

        cls._normalize_list_of_dicts(
            parent=block,
            key="graficos",
            required_fields=GRAPH_REQUIRED_FIELDS,
            path=f"{path}.graficos",
            changes=changes,
            normalize_callback=cls._normalize_graph,
        )

        cls._normalize_list_of_dicts(
            parent=block,
            key="campos",
            required_fields=FIELD_REQUIRED_FIELDS,
            path=f"{path}.campos",
            changes=changes,
            normalize_callback=cls._normalize_field_item,
        )

    @classmethod
    def _normalize_list_of_dicts(
        cls,
        parent,
        key,
        required_fields,
        path,
        changes,
        normalize_callback=None,
    ):
        items = parent.get(key)

        if not isinstance(items, list):
            parent[key] = []
            changes.append(f"{path} reiniciado")
            return

        for index, item in enumerate(items):
            item_path = f"{path}[{index}]"

            if not isinstance(item, dict):
                items[index] = {}
                item = items[index]
                changes.append(f"{item_path} reiniciado")

            cls._normalize_dict(
                item,
                required_fields,
                {},
                item_path,
                changes,
            )

            if normalize_callback:
                normalize_callback(
                    item=item,
                    path=item_path,
                    changes=changes,
                )

    @classmethod
    def _normalize_field_item(
        cls,
        item,
        path,
        changes,
    ):
        cls._normalize_pdf_type_format(
            item=item,
            path=path,
            changes=changes,
        )

        cls._normalize_orientation(
            item=item,
            path=path,
            changes=changes,
        )

    @staticmethod
    def _normalize_graph(
        item,
        path,
        changes,
    ):
        graph_type = item.get("tipo")

        if graph_type not in VALID_GRAPH_TYPES:
            item["tipo"] = "cuadrado"
            changes.append(f"{path}.tipo corregido")

    @staticmethod
    def _normalize_orientation(
        item,
        path,
        changes,
    ):
        orientation = item.get("orientacion")

        if orientation not in VALID_ORIENTATIONS:
            item["orientacion"] = "izquierda"
            changes.append(f"{path}.orientacion corregida")

    @staticmethod
    def _normalize_pdf_type_format(
        item,
        path,
        changes,
    ):
        field_type = item.get("tipo")

        if field_type not in VALID_FIELD_TYPES:
            item["tipo"] = "Texto"
            item["formato"] = "Texto"
            changes.append(f"{path}.tipo corregido")
            changes.append(f"{path}.formato corregido")
            return

        field_format = item.get("formato")

        if field_type == "Imagen":
            if field_format not in {"", None}:
                item["formato"] = ""
                changes.append(f"{path}.formato corregido")
            return

        if field_type == "CerosFijos":
            if not isinstance(field_format, str):
                item["formato"] = "0"
                changes.append(f"{path}.formato corregido")
            return

        valid_formats = PDF_FIELD_FORMATS_BY_TYPE.get(
            field_type,
            set(),
        )

        if field_format not in valid_formats:
            default_format = {
                "Texto": "Texto",
                "Fecha": "Normal",
                "Numero": "Numero",
            }.get(field_type, "Texto")

            item["formato"] = default_format
            changes.append(f"{path}.formato corregido")

    @staticmethod
    def _normalize_dict(
        data,
        required_fields,
        defaults,
        path,
        changes,
    ):
        if not isinstance(data, dict):
            return

        for key in list(data.keys()):
            if key not in required_fields:
                del data[key]
                changes.append(
                    f"{path}.{key} eliminado"
                )

        for field in required_fields:
            if field not in data:
                data[field] = copy.deepcopy(
                    defaults.get(field)
                )

                changes.append(
                    f"{path}.{field} agregado"
                )