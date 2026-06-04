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
    DETAIL_BLOCK_REQUIRED_FIELDS,
    DETAIL_BLOCK_DEFAULTS,
)


class PlantillasPDFCorrectionService:

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def correct(cls, data):

        pdf = copy.deepcopy(data)

        changes = []

        if not isinstance(pdf, dict):

            return {
                "corrected_data": {},
                "changes": [
                    "root reiniciado"
                ]
            }

        cls._normalize_dict(
            pdf,
            PDF_TEMPLATE_REQUIRED_FIELDS,
            PDF_TEMPLATE_DEFAULTS,
            "root",
            changes
        )

        cls._normalize_dict(
            pdf["pagina"],
            PAGE_REQUIRED_FIELDS,
            PAGE_DEFAULTS,
            "pagina",
            changes
        )

        cls._normalize_dict(
            pdf["segmentos"],
            SEGMENTS_REQUIRED_FIELDS,
            SEGMENTS_DEFAULTS,
            "segmentos",
            changes
        )

        cls._normalize_block(
            pdf["segmentos"]["cabecera"],
            "segmentos.cabecera",
            changes
        )

        cls._normalize_block(
            pdf["segmentos"]["pie"],
            "segmentos.pie",
            changes
        )

        detalle = pdf["segmentos"]["detalle"]

        if not isinstance(detalle, list):

            pdf["segmentos"]["detalle"] = []

            changes.append(
                "segmentos.detalle reiniciado"
            )

        else:

            for index, block in enumerate(detalle):

                cls._normalize_detail_block(
                    block,
                    f"segmentos.detalle[{index}]",
                    changes
                )

        return {
            "corrected_data": pdf,
            "changes": changes,
        }

    # ==================================================
    # NORMALIZE BLOCK
    # ==================================================
    @classmethod
    def _normalize_block(
        cls,
        block,
        path,
        changes
    ):

        cls._normalize_dict(
            block,
            BLOCK_REQUIRED_FIELDS,
            BLOCK_DEFAULTS,
            path,
            changes
        )

    # ==================================================
    # NORMALIZE DETAIL BLOCK
    # ==================================================
    @classmethod
    def _normalize_detail_block(
        cls,
        block,
        path,
        changes
    ):

        cls._normalize_dict(
            block,
            DETAIL_BLOCK_REQUIRED_FIELDS,
            DETAIL_BLOCK_DEFAULTS,
            path,
            changes
        )

    # ==================================================
    # NORMALIZE DICT
    # ==================================================
    @staticmethod
    def _normalize_dict(
        data,
        required_fields,
        defaults,
        path,
        changes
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