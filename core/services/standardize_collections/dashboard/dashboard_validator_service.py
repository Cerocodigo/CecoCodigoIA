# core/services/standardize_collections/dashboard/dashboard_validator_service.py

import json
import re

from core.services.standardize_collections.dashboard.constants import (
    DASHBOARD_REQUIRED_FIELDS,
    DASHBOARD_MODELS,
    DASHBOARD_CONFIG_REQUIRED_FIELDS,
    VALID_HTML_CLASSES,
    FORBIDDEN_SQL_WORDS,
)


class DashboardValidatorService:

    # ==========================================================
    # ENTRYPOINT
    # ==========================================================
    @classmethod
    def validate(cls, dashboard_json):

        errors = []

        data = cls._validate_json(
            dashboard_json,
            errors
        )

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

            path = f"dashboard[{index}]"

            cls._validate_structure(
                item,
                path,
                errors
            )

            cls._validate_semantics(
                item,
                path,
                errors
            )

        return cls._build_response(errors)

    # ==========================================================
    # RESPONSE
    # ==========================================================
    @staticmethod
    def _build_response(errors):

        return {
            "is_valid": len(errors) == 0,
            "errors": errors
        }

    # ==========================================================
    # JSON
    # ==========================================================
    @staticmethod
    def _validate_json(data, errors):

        if isinstance(data, list):
            return data

        try:
            return json.loads(data)

        except Exception:

            errors.append({
                "tipoError": "JSON inválido",
                "ubicacion": "root",
                "elemento": "JSON inválido",
                "sugerenciaCorreccion": "Debe ser JSON válido"
            })

            return None

    # ==========================================================
    # ESTRUCTURA
    # ==========================================================
    @classmethod
    def _validate_structure(
        cls,
        item,
        path,
        errors
    ):

        cls._validate_exact_keys(
            item,
            DASHBOARD_REQUIRED_FIELDS,
            path,
            errors
        )

    # ==========================================================
    # SEMÁNTICA
    # ==========================================================
    @classmethod
    def _validate_semantics(
        cls,
        item,
        path,
        errors
    ):

        modelo = item.get("modeloChart")

        # ======================================================
        # modeloChart válido
        # ======================================================
        if modelo not in DASHBOARD_MODELS:

            errors.append({
                "tipoError": "modeloChart inválido",
                "ubicacion": f"{path}.modeloChart",
                "elemento": modelo,
                "sugerenciaCorreccion": f"Debe ser uno de {list(DASHBOARD_MODELS)}"
            })

            return

        # ======================================================
        # _id slug
        # ======================================================
        _id = item.get("_id")

        if _id and not re.match(
            r"^[a-z0-9_]+$",
            _id
        ):

            errors.append({
                "tipoError": "_id inválido",
                "ubicacion": f"{path}._id",
                "elemento": _id,
                "sugerenciaCorreccion": "Solo a-z, 0-9 y _"
            })

        # ======================================================
        # htmlClass válida
        # ======================================================
        html_class = item.get("htmlClass")

        if html_class not in VALID_HTML_CLASSES:

            errors.append({
                "tipoError": "htmlClass inválida",
                "ubicacion": f"{path}.htmlClass",
                "elemento": html_class,
                "sugerenciaCorreccion": f"Debe ser una de {list(VALID_HTML_CLASSES)}"
            })

        # ======================================================
        # orden
        # ======================================================
        orden = item.get("orden")

        if not isinstance(orden, int):

            errors.append({
                "tipoError": "orden inválido",
                "ubicacion": f"{path}.orden",
                "elemento": orden,
                "sugerenciaCorreccion": "Debe ser integer"
            })

        # ======================================================
        # configuración
        # ======================================================
        config = item.get("configuracion")

        if not isinstance(config, dict):

            errors.append({
                "tipoError": "configuracion inválida",
                "ubicacion": f"{path}.configuracion",
                "elemento": type(config).__name__,
                "sugerenciaCorreccion": "Debe ser objeto"
            })

            return

        required = DASHBOARD_CONFIG_REQUIRED_FIELDS.get(
            modelo,
            set()
        )

        cls._validate_exact_keys(
            config,
            required,
            f"{path}.configuracion",
            errors
        )

        # ======================================================
        # sql
        # ======================================================
        sql = config.get("sql", "")

        upper_sql = sql.upper()

        for word in FORBIDDEN_SQL_WORDS:

            if word in upper_sql:

                errors.append({
                    "tipoError": "SQL prohibido",
                    "ubicacion": f"{path}.configuracion.sql",
                    "elemento": word,
                    "sugerenciaCorreccion": f"No usar {word}"
                })

    # ==========================================================
    # VALIDAR KEYS
    # ==========================================================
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
                "tipoError": "Campo faltante",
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