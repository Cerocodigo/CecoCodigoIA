# core/services/standardize_collections/plantillas_pdf/plantillas_pdf_validator_service.py

import json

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
    VALID_ORIENTATIONS,
    VALID_GRAPH_TYPES,
    VALID_FIELD_TYPES,
    VALID_PAGE_UNITS,
    PDF_FIELD_FORMATS_BY_TYPE,
)


class PlantillasPDFValidatorService:

    @classmethod
    def validate(cls, pdf_json):
        errors = []

        data = cls._validate_json(
            pdf_json,
            errors,
        )

        if data is None:
            return cls._build_response(errors)

        cls._validate_exact_keys(
            data,
            PDF_TEMPLATE_REQUIRED_FIELDS,
            "root",
            errors,
        )

        cls._validate_root_semantics(
            data,
            errors,
        )

        cls._validate_page(
            data,
            errors,
        )

        cls._validate_segments(
            data,
            errors,
        )

        return cls._build_response(errors)

    @staticmethod
    def _build_response(errors):
        return {
            "is_valid": len(errors) == 0,
            "errors": errors,
        }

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
                "sugerenciaCorreccion": "Debe ser JSON válido",
            })

            return None

    @staticmethod
    def _validate_root_semantics(data, errors):
        activo = data.get("activo")

        if not isinstance(activo, bool):
            errors.append({
                "tipoError": "activo inválido",
                "ubicacion": "root.activo",
                "elemento": activo,
                "sugerenciaCorreccion": "Debe ser boolean true/false",
            })

    @classmethod
    def _validate_page(
        cls,
        data,
        errors,
    ):
        page = data.get("pagina")

        cls._validate_exact_keys(
            page,
            PAGE_REQUIRED_FIELDS,
            "pagina",
            errors,
        )

        if not isinstance(page, dict):
            return

        unidades = page.get("unidades")

        if unidades not in VALID_PAGE_UNITS:
            errors.append({
                "tipoError": "Unidad inválida",
                "ubicacion": "pagina.unidades",
                "elemento": unidades,
                "sugerenciaCorreccion": f"Usar {list(VALID_PAGE_UNITS)}",
            })

        format_nombre = page.get("formatNombre")

        if not isinstance(format_nombre, list):
            errors.append({
                "tipoError": "formatNombre inválido",
                "ubicacion": "pagina.formatNombre",
                "elemento": type(format_nombre).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })

    @classmethod
    def _validate_segments(
        cls,
        data,
        errors,
    ):
        segments = data.get("segmentos")

        cls._validate_exact_keys(
            segments,
            SEGMENTS_REQUIRED_FIELDS,
            "segmentos",
            errors,
        )

        if not isinstance(segments, dict):
            return

        cls._validate_block(
            block=segments.get("cabecera"),
            path="segmentos.cabecera",
            required_fields=BLOCK_REQUIRED_FIELDS,
            errors=errors,
        )

        cls._validate_block(
            block=segments.get("pie"),
            path="segmentos.pie",
            required_fields=PIE_BLOCK_REQUIRED_FIELDS,
            errors=errors,
        )

        detalle = segments.get("detalle")

        if not isinstance(detalle, list):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": "segmentos.detalle",
                "elemento": type(detalle).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })

            return

        for index, block in enumerate(detalle):
            cls._validate_detail_block(
                block,
                f"segmentos.detalle[{index}]",
                errors,
            )

    @classmethod
    def _validate_block(
        cls,
        block,
        path,
        required_fields,
        errors,
    ):
        cls._validate_exact_keys(
            block,
            required_fields,
            path,
            errors,
        )

        if not isinstance(block, dict):
            return

        cls._validate_position_fixed_rule(
            block=block,
            path=path,
            errors=errors,
        )

        cls._validate_labels(
            items=block.get("etiquetas"),
            path=f"{path}.etiquetas",
            errors=errors,
        )

        cls._validate_metadata(
            items=block.get("metadata"),
            path=f"{path}.metadata",
            errors=errors,
        )

        cls._validate_graphs(
            items=block.get("graficos"),
            path=f"{path}.graficos",
            errors=errors,
        )

        cls._validate_fields(
            items=block.get("campos"),
            path=f"{path}.campos",
            errors=errors,
        )

    @classmethod
    def _validate_detail_block(
        cls,
        block,
        path,
        errors,
    ):
        cls._validate_exact_keys(
            block,
            DETAIL_BLOCK_REQUIRED_FIELDS,
            path,
            errors,
        )

        if not isinstance(block, dict):
            return

        columns = block.get("columnas")

        if not isinstance(columns, list):
            errors.append({
                "tipoError": "columnas inválidas",
                "ubicacion": f"{path}.columnas",
                "elemento": type(columns).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })

            return

        for index, column in enumerate(columns):
            cls._validate_column(
                column=column,
                path=f"{path}.columnas[{index}]",
                errors=errors,
            )

    @staticmethod
    def _validate_position_fixed_rule(
        block,
        path,
        errors,
    ):
        if path == "segmentos.cabecera" and "positionFixed" in block:
            errors.append({
                "tipoError": "Campo no permitido",
                "ubicacion": f"{path}.positionFixed",
                "elemento": block.get("positionFixed"),
                "sugerenciaCorreccion": "positionFixed solo corresponde al pie",
            })

        if path == "segmentos.pie":
            position_fixed = block.get("positionFixed")

            if not isinstance(position_fixed, bool):
                errors.append({
                    "tipoError": "positionFixed inválido",
                    "ubicacion": f"{path}.positionFixed",
                    "elemento": position_fixed,
                    "sugerenciaCorreccion": "Debe ser boolean true/false",
                })

    @classmethod
    def _validate_labels(
        cls,
        items,
        path,
        errors,
    ):
        if not isinstance(items, list):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": path,
                "elemento": type(items).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })
            return

        for index, item in enumerate(items):
            item_path = f"{path}[{index}]"

            cls._validate_exact_keys(
                item,
                LABEL_REQUIRED_FIELDS,
                item_path,
                errors,
            )

            cls._validate_orientation(
                item=item,
                path=item_path,
                errors=errors,
            )

    @classmethod
    def _validate_metadata(
        cls,
        items,
        path,
        errors,
    ):
        if not isinstance(items, list):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": path,
                "elemento": type(items).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })
            return

        for index, item in enumerate(items):
            item_path = f"{path}[{index}]"

            cls._validate_exact_keys(
                item,
                METADATA_REQUIRED_FIELDS,
                item_path,
                errors,
            )

            cls._validate_orientation(
                item=item,
                path=item_path,
                errors=errors,
            )

    @classmethod
    def _validate_graphs(
        cls,
        items,
        path,
        errors,
    ):
        if not isinstance(items, list):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": path,
                "elemento": type(items).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })
            return

        for index, item in enumerate(items):
            item_path = f"{path}[{index}]"

            cls._validate_exact_keys(
                item,
                GRAPH_REQUIRED_FIELDS,
                item_path,
                errors,
            )

            if not isinstance(item, dict):
                continue

            graph_type = item.get("tipo")

            if graph_type not in VALID_GRAPH_TYPES:
                errors.append({
                    "tipoError": "Tipo de gráfico inválido",
                    "ubicacion": f"{item_path}.tipo",
                    "elemento": graph_type,
                    "sugerenciaCorreccion": f"Debe ser uno de {list(VALID_GRAPH_TYPES)}",
                })

    @classmethod
    def _validate_fields(
        cls,
        items,
        path,
        errors,
    ):
        if not isinstance(items, list):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": path,
                "elemento": type(items).__name__,
                "sugerenciaCorreccion": "Debe ser lista",
            })
            return

        for index, item in enumerate(items):
            cls._validate_field_like(
                item=item,
                path=f"{path}[{index}]",
                required_fields=FIELD_REQUIRED_FIELDS,
                errors=errors,
            )

    @classmethod
    def _validate_column(
        cls,
        column,
        path,
        errors,
    ):
        cls._validate_field_like(
            item=column,
            path=path,
            required_fields=COLUMN_REQUIRED_FIELDS,
            errors=errors,
        )

    @classmethod
    def _validate_field_like(
        cls,
        item,
        path,
        required_fields,
        errors,
    ):
        cls._validate_exact_keys(
            item,
            required_fields,
            path,
            errors,
        )

        if not isinstance(item, dict):
            return

        cls._validate_orientation(
            item=item,
            path=path,
            errors=errors,
        )

        field_type = item.get("tipo")
        field_format = item.get("formato")

        if field_type not in VALID_FIELD_TYPES:
            errors.append({
                "tipoError": "Tipo PDF inválido",
                "ubicacion": f"{path}.tipo",
                "elemento": field_type,
                "sugerenciaCorreccion": f"Debe ser uno de {list(VALID_FIELD_TYPES)}",
            })

            return

        valid_formats = PDF_FIELD_FORMATS_BY_TYPE.get(
            field_type,
            set(),
        )

        if field_type == "CerosFijos":
            if not isinstance(field_format, str):
                errors.append({
                    "tipoError": "Formato PDF inválido",
                    "ubicacion": f"{path}.formato",
                    "elemento": field_format,
                    "sugerenciaCorreccion": "Para CerosFijos debe ser texto con la cantidad de ceros requeridos",
                })

            return

        if field_type == "Imagen":
            if field_format not in {"", None}:
                errors.append({
                    "tipoError": "Formato PDF inválido",
                    "ubicacion": f"{path}.formato",
                    "elemento": field_format,
                    "sugerenciaCorreccion": "Para Imagen usar formato vacío",
                })

            return

        if field_format not in valid_formats:
            errors.append({
                "tipoError": "Formato PDF inválido",
                "ubicacion": f"{path}.formato",
                "elemento": field_format,
                "sugerenciaCorreccion": (
                    f"Para tipo {field_type} debe ser uno de "
                    f"{list(valid_formats)}"
                ),
            })

    @staticmethod
    def _validate_orientation(
        item,
        path,
        errors,
    ):
        if not isinstance(item, dict):
            return

        orientation = item.get("orientacion")

        if orientation not in VALID_ORIENTATIONS:
            errors.append({
                "tipoError": "Orientación inválida",
                "ubicacion": f"{path}.orientacion",
                "elemento": orientation,
                "sugerenciaCorreccion": f"Debe ser una de {list(VALID_ORIENTATIONS)}",
            })

    @staticmethod
    def _validate_exact_keys(
        data,
        required_keys,
        path,
        errors,
    ):
        if not isinstance(data, dict):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": path,
                "elemento": type(data).__name__,
                "sugerenciaCorreccion": "Debe ser objeto",
            })

            return

        keys = set(data.keys())

        for missing in required_keys - keys:
            errors.append({
                "tipoError": "Campo requerido faltante",
                "ubicacion": f"{path}.{missing}",
                "elemento": None,
                "sugerenciaCorreccion": f"Agregar {missing}",
            })

        for extra in keys - required_keys:
            errors.append({
                "tipoError": "Campo no permitido",
                "ubicacion": f"{path}.{extra}",
                "elemento": data.get(extra),
                "sugerenciaCorreccion": f"Eliminar {extra}",
            })