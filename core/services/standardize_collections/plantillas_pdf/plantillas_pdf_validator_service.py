# core/services/standardize_collections/plantillas_pdf/plantillas_pdf_validator_service.py

import json
import re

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
    VALID_ORIENTATIONS,
    VALID_GRAPH_TYPES,
    VALID_FIELD_TYPES,
    VALID_FIELD_FORMATS,
    VALID_PAGE_UNITS,
)


class PlantillasPDFValidatorService:

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def validate(cls, pdf_json):

        errors = []

        data = cls._validate_json(
            pdf_json,
            errors
        )

        if data is None:
            return cls._build_response(errors)

        cls._validate_exact_keys(
            data,
            PDF_TEMPLATE_REQUIRED_FIELDS,
            "root",
            errors
        )

        cls._validate_page(
            data,
            errors
        )

        cls._validate_segments(
            data,
            errors
        )

        return cls._build_response(errors)

    # ==================================================
    # RESPONSE
    # ==================================================
    @staticmethod
    def _build_response(errors):

        return {
            "is_valid": len(errors) == 0,
            "errors": errors,
        }

    # ==================================================
    # JSON
    # ==================================================
    @staticmethod
    def _validate_json(pdf_json, errors):

        if isinstance(pdf_json, dict):
            return pdf_json

        try:
            return json.loads(pdf_json)

        except Exception:

            errors.append({
                "tipoError": "JSON inválido",
                "ubicacion": "root",
                "elemento": "JSON inválido",
                "sugerenciaCorreccion": "Debe ser JSON válido"
            })

            return None

    # ==================================================
    # PAGE
    # ==================================================
    @classmethod
    def _validate_page(
        cls,
        data,
        errors
    ):

        page = data.get("pagina")

        cls._validate_exact_keys(
            page,
            PAGE_REQUIRED_FIELDS,
            "pagina",
            errors
        )

        if not isinstance(page, dict):
            return

        unidades = page.get("unidades")

        if unidades not in VALID_PAGE_UNITS:

            errors.append({
                "tipoError": "Unidad inválida",
                "ubicacion": "pagina.unidades",
                "elemento": unidades,
                "sugerenciaCorreccion": f"Usar {list(VALID_PAGE_UNITS)}"
            })

    # ==================================================
    # SEGMENTS
    # ==================================================
    @classmethod
    def _validate_segments(
        cls,
        data,
        errors
    ):

        segments = data.get("segmentos")

        cls._validate_exact_keys(
            segments,
            SEGMENTS_REQUIRED_FIELDS,
            "segmentos",
            errors
        )

        if not isinstance(segments, dict):
            return

        cls._validate_block(
            segments.get("cabecera"),
            "segmentos.cabecera",
            errors
        )

        cls._validate_block(
            segments.get("pie"),
            "segmentos.pie",
            errors
        )

        detalle = segments.get("detalle")

        if not isinstance(detalle, list):

            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": "segmentos.detalle",
                "elemento": type(detalle).__name__,
                "sugerenciaCorreccion": "Debe ser lista"
            })

            return

        for index, block in enumerate(detalle):

            cls._validate_detail_block(
                block,
                f"segmentos.detalle[{index}]",
                errors
            )

    # ==================================================
    # BLOCK
    # ==================================================
    @classmethod
    def _validate_block(
        cls,
        block,
        path,
        errors
    ):

        cls._validate_exact_keys(
            block,
            BLOCK_REQUIRED_FIELDS,
            path,
            errors
        )

    # ==================================================
    # DETAIL BLOCK
    # ==================================================
    @classmethod
    def _validate_detail_block(
        cls,
        block,
        path,
        errors
    ):

        cls._validate_exact_keys(
            block,
            DETAIL_BLOCK_REQUIRED_FIELDS,
            path,
            errors
        )

    # ==================================================
    # EXACT KEYS
    # ==================================================
    @staticmethod
    def _validate_exact_keys(
        data,
        required_keys,
        path,
        errors
    ):

        if not isinstance(data, dict):

            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": path,
                "elemento": type(data).__name__,
                "sugerenciaCorreccion": "Debe ser objeto"
            })

            return

        keys = set(data.keys())

        for missing in required_keys - keys:

            errors.append({
                "tipoError": "Campo requerido faltante",
                "ubicacion": f"{path}.{missing}",
                "elemento": None,
                "sugerenciaCorreccion": f"Agregar {missing}"
            })

        for extra in keys - required_keys:

            errors.append({
                "tipoError": "Campo no permitido",
                "ubicacion": f"{path}.{extra}",
                "elemento": data.get(extra),
                "sugerenciaCorreccion": f"Eliminar {extra}"
            })