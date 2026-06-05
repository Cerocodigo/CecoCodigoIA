# core/services/standardize_collections/reportes/reportes_validator_service.py

import json
import re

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
    TOTAL_TYPES,
    PDF_POSITIONS,
    EXCEL_HEADER_VALUES,
    EXCEL_DATA_TYPES,
    MYSQL_DATA_TYPES,
    FORBIDDEN_SQL_WORDS,
)


class ReportesValidatorService:

    @classmethod
    def validate(cls, report_json):

        errors = []

        data = cls._validate_json(
            report_json,
            errors
        )

        if data is None:
            return cls._build_response(errors)

        cls._validate_exact_keys(
            data,
            REPORT_REQUIRED_FIELDS,
            "root",
            errors
        )

        cls._validate_slug(data, errors)

        cls._validate_exportable(data, errors)

        cls._validate_parametros(data, errors)

        cls._validate_niveles(data, errors)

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
    def _validate_json(report_json, errors):

        if isinstance(report_json, dict):
            return report_json

        try:
            return json.loads(report_json)

        except Exception:

            errors.append({
                "tipoError": "JSON inválido",
                "ubicacion": "root",
                "elemento": "JSON inválido",
                "sugerenciaCorreccion": "Debe ser JSON válido"
            })

            return None

    # ==================================================
    # SLUG
    # ==================================================
    @staticmethod
    def _validate_slug(data, errors):

        value = data.get("_id")

        if value and not re.match(r"^[a-z0-9_]+$", value):

            errors.append({
                "tipoError": "Slug inválido",
                "ubicacion": "root._id",
                "elemento": value,
                "sugerenciaCorreccion": "Solo a-z 0-9 _"
            })

    # ==================================================
    # EXPORTABLE
    # ==================================================
    @classmethod
    def _validate_exportable(
        cls,
        data,
        errors
    ):

        exportable = data.get("exportable")

        cls._validate_exact_keys(
            exportable,
            EXPORTABLE_REQUIRED_FIELDS,
            "root.exportable",
            errors
        )

    # ==================================================
    # PARAMETROS
    # ==================================================
    @classmethod
    def _validate_parametros(
        cls,
        data,
        errors
    ):

        parametros = data.get("parametros")

        cls._validate_exact_keys(
            parametros,
            PARAMETROS_REQUIRED_FIELDS,
            "root.parametros",
            errors
        )

        for index, item in enumerate(
            parametros.get("variables", [])
        ):

            cls._validate_exact_keys(
                item,
                VARIABLE_REQUIRED_FIELDS,
                f"root.parametros.variables[{index}]",
                errors
            )

            tipo_dato = item.get("tipo_dato")

            if tipo_dato not in MYSQL_DATA_TYPES:

                errors.append({
                    "tipoError": "tipo_dato inválido",
                    "ubicacion": f"root.parametros.variables[{index}].tipo_dato",
                    "elemento": tipo_dato,
                    "sugerenciaCorreccion": "Tipo MySQL válido"
                })

        for index, item in enumerate(
            parametros.get("referencias", [])
        ):

            cls._validate_exact_keys(
                item,
                REFERENCIA_REQUIRED_FIELDS,
                f"root.parametros.referencias[{index}]",
                errors
            )

    # ==================================================
    # NIVELES
    # ==================================================
    @classmethod
    def _validate_niveles(
        cls,
        data,
        errors
    ):

        niveles = data.get("niveles", [])

        if not niveles:

            errors.append({
                "tipoError": "Nivel 0 requerido",
                "ubicacion": "root.niveles",
                "elemento": [],
                "sugerenciaCorreccion": "Agregar nivel 0"
            })

            return

        detected_levels = set()

        for index, nivel in enumerate(niveles):

            path = f"root.niveles[{index}]"

            cls._validate_exact_keys(
                nivel,
                NIVEL_REQUIRED_FIELDS,
                path,
                errors
            )

            numero_nivel = nivel.get("nivel")

            detected_levels.add(numero_nivel)

            query = nivel.get("query", "")

            cls._validate_query(
                query,
                f"{path}.query",
                errors
            )

            vinculos = nivel.get("vinculos")

            cls._validate_exact_keys(
                vinculos,
                VINCULOS_REQUIRED_FIELDS,
                f"{path}.vinculos",
                errors
            )

            cls._validate_vinculos(
                niveles,
                nivel,
                path,
                errors
            )

            cls._validate_totales(
                nivel,
                path,
                errors
            )

        if 0 not in detected_levels:

            errors.append({
                "tipoError": "Nivel 0 requerido",
                "ubicacion": "root.niveles",
                "elemento": list(detected_levels),
                "sugerenciaCorreccion": "Agregar nivel 0"
            })

    # ==================================================
    # QUERY
    # ==================================================
    @staticmethod
    def _validate_query(
        query,
        path,
        errors
    ):

        upper_query = query.upper()

        for forbidden in FORBIDDEN_SQL_WORDS:

            if forbidden in upper_query:

                errors.append({
                    "tipoError": "SQL prohibido",
                    "ubicacion": path,
                    "elemento": forbidden,
                    "sugerenciaCorreccion": "Usar solo SELECT"
                })

    # ==================================================
    # VINCULOS
    # ==================================================
    @classmethod
    def _validate_vinculos(
        cls,
        niveles,
        nivel,
        path,
        errors
    ):

        numero_nivel = nivel.get("nivel")

        vinculos = nivel.get("vinculos", {})

        campo_padre = vinculos.get("campo_padre")
        campo_hijo = vinculos.get("campo_hijo")

        # =========================
        # nivel 0
        # =========================
        if numero_nivel == 0 and campo_padre:

            errors.append({
                "tipoError": "campo_padre inválido",
                "ubicacion": f"{path}.vinculos.campo_padre",
                "elemento": campo_padre,
                "sugerenciaCorreccion": "Nivel 0 no tiene padre"
            })

        # =========================
        # niveles superiores
        # =========================
        if numero_nivel > 0 and not campo_padre:

            errors.append({
                "tipoError": "campo_padre requerido",
                "ubicacion": f"{path}.vinculos.campo_padre",
                "elemento": campo_padre,
                "sugerenciaCorreccion": "Definir vínculo padre"
            })

        next_level_exists = any(
            x.get("nivel") == numero_nivel + 1
            for x in niveles
        )

        if next_level_exists and not campo_hijo:

            errors.append({
                "tipoError": "campo_hijo requerido",
                "ubicacion": f"{path}.vinculos.campo_hijo",
                "elemento": campo_hijo,
                "sugerenciaCorreccion": "Definir vínculo hijo"
            })

    # ==================================================
    # TOTALES
    # ==================================================
    @classmethod
    def _validate_totales(
        cls,
        nivel,
        path,
        errors
    ):

        for index, total in enumerate(
            nivel.get("totales", [])
        ):

            cls._validate_exact_keys(
                total,
                TOTAL_REQUIRED_FIELDS,
                f"{path}.totales[{index}]",
                errors
            )

            tipo = total.get("tipo")

            if tipo not in TOTAL_TYPES:

                errors.append({
                    "tipoError": "Tipo total inválido",
                    "ubicacion": f"{path}.totales[{index}].tipo",
                    "elemento": tipo,
                    "sugerenciaCorreccion": f"Usar {list(TOTAL_TYPES)}"
                })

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

        allowed = required_keys

        if path.endswith(".pdf[]"):
            allowed = (
                required_keys |
                PDF_EXPORT_OPTIONAL_FIELDS
            )

        for extra in keys - allowed:

            errors.append({
                "tipoError": "Campo no permitido",
                "ubicacion": f"{path}.{extra}",
                "elemento": data.get(extra),
                "sugerenciaCorreccion": f"Eliminar {extra}"
            })