# core/services/standardize_collections/metadata/metadata_validator_service.py

import copy
import json
import re

from core.services.standardize_collections.metadata.constants import (
    METADATA_REQUIRED_FIELDS,
    CONFIG_UI_REQUIRED_FIELDS,
    METADATA_TYPES,
    VALID_HTML_TYPES,
    TIPO_METADATA_UI_RELATION,
    HTML_TYPE_VALIDATION_STRUCTURE,
    FILE_HTML_TYPES,
)


class MetadataValidatorService:
    """
    Servicio encargado de validar documentos
    de colección metadata.

    IMPORTANTE:
    - NO corrige.
    - SOLO valida.
    - Se basa completamente en constants.py
    """

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def validate(cls, metadata_json):

        errors = []

        data = cls._validate_json(metadata_json, errors)

        if data is None:
            return cls._build_response(errors)

        if not isinstance(data, list):
            errors.append({
                "tipoError": "Tipo inválido",
                "ubicacion": "root",
                "elemento": type(data).__name__,
                "sugerenciaCorreccion": "Debe ser lista"
            })

            return cls._build_response(errors)

        for index, item in enumerate(data):

            path = f"metadata[{index}]"

            cls._validate_metadata_structure(
                item,
                path,
                errors
            )

            cls._validate_metadata_semantics(
                item,
                path,
                errors
            )

            cls._validate_config_ui_structure(
                item,
                path,
                errors
            )

            cls._validate_config_ui_semantics(
                item,
                path,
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
            "errors": errors
        }

    # ==================================================
    # JSON
    # ==================================================
    @staticmethod
    def _validate_json(metadata_json, errors):

        if isinstance(metadata_json, list):
            return metadata_json

        try:
            return json.loads(metadata_json)

        except Exception:

            errors.append({
                "tipoError": "JSON inválido",
                "ubicacion": "root",
                "elemento": "JSON inválido",
                "sugerenciaCorreccion": "Debe ser JSON válido"
            })

            return None

    # ==================================================
    # ESTRUCTURA METADATA
    # ==================================================
    @classmethod
    def _validate_metadata_structure(
        cls,
        item,
        path,
        errors
    ):

        cls._validate_exact_keys(
            item,
            METADATA_REQUIRED_FIELDS,
            path,
            errors
        )

    # ==================================================
    # SEMÁNTICA METADATA
    # ==================================================
    @classmethod
    def _validate_metadata_semantics(
        cls,
        item,
        path,
        errors
    ):

        # =========================
        # tipo válido
        # =========================
        tipo = item.get("tipo")

        if tipo not in METADATA_TYPES:

            errors.append({
                "tipoError": "tipo inválido",
                "ubicacion": f"{path}.tipo",
                "elemento": tipo,
                "sugerenciaCorreccion": f"Debe ser uno de {list(METADATA_TYPES)}"
            })

        # =========================
        # slug válido
        # =========================
        for key in ["_id", "variable"]:

            value = item.get(key)

            if value and not re.match(r"^[a-z0-9_]+$", value):

                errors.append({
                    "tipoError": "Slug inválido",
                    "ubicacion": f"{path}.{key}",
                    "elemento": value,
                    "sugerenciaCorreccion": "Debe contener solo a-z, 0-9 y _"
                })

    # ==================================================
    # ESTRUCTURA CONFIG UI
    # ==================================================
    @classmethod
    def _validate_config_ui_structure(
        cls,
        item,
        path,
        errors
    ):

        config_ui = item.get("configuracion_ui")

        cls._validate_exact_keys(
            config_ui,
            CONFIG_UI_REQUIRED_FIELDS,
            f"{path}.configuracion_ui",
            errors
        )

    # ==================================================
    # SEMÁNTICA CONFIG UI
    # ==================================================
    @classmethod
    def _validate_config_ui_semantics(
        cls,
        item,
        path,
        errors
    ):

        config_ui = item.get("configuracion_ui", {})

        tipo = item.get("tipo")
        tipo_html = config_ui.get("tipo_html")

        # =========================
        # tipo_html válido
        # =========================
        if tipo_html not in VALID_HTML_TYPES:

            errors.append({
                "tipoError": "tipo_html inválido",
                "ubicacion": f"{path}.configuracion_ui.tipo_html",
                "elemento": tipo_html,
                "sugerenciaCorreccion": f"Debe ser uno de {list(VALID_HTML_TYPES)}"
            })

            return

        # =========================
        # relación tipo vs html
        # =========================
        valid_htmls = TIPO_METADATA_UI_RELATION.get(tipo, set())

        if tipo_html not in valid_htmls:

            errors.append({
                "tipoError": "tipo_html incompatible",
                "ubicacion": f"{path}.configuracion_ui.tipo_html",
                "elemento": tipo_html,
                "sugerenciaCorreccion": f"Para tipo={tipo} debe ser uno de {list(valid_htmls)}"
            })

        # =========================
        # validaciones requeridas
        # =========================
        validaciones = config_ui.get("validaciones", {})

        required_validations = (
            HTML_TYPE_VALIDATION_STRUCTURE.get(
                tipo_html,
                set()
            )
        )

        cls._validate_exact_keys(
            validaciones,
            required_validations,
            f"{path}.configuracion_ui.validaciones",
            errors
        )

        # =========================
        # directorio obligatorio
        # =========================
        directorio = config_ui.get("directorio")

        if tipo_html in FILE_HTML_TYPES:

            if not directorio:

                errors.append({
                    "tipoError": "directorio requerido",
                    "ubicacion": f"{path}.configuracion_ui.directorio",
                    "elemento": directorio,
                    "sugerenciaCorreccion": "Debe definir directorio"
                })

    # ==================================================
    # VALIDACIÓN EXACTA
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

        # =========================
        # faltantes
        # =========================
        for missing in required_keys - keys:

            errors.append({
                "tipoError": "Campo requerido faltante",
                "ubicacion": f"{path}.{missing}",
                "elemento": None,
                "sugerenciaCorreccion": f"Agregar {missing}"
            })

        # =========================
        # sobrantes
        # =========================
        for extra in keys - required_keys:

            errors.append({
                "tipoError": "Campo no permitido",
                "ubicacion": f"{path}.{extra}",
                "elemento": data.get(extra),
                "sugerenciaCorreccion": f"Eliminar {extra}"
            })

