# core/services/standardize_collections/modulos/modulos_validator_service.py

import json
import re

from core.services.standardize_collections.modulos.constants import (
    MODULOS_REQUIRED_FIELDS,
    PROMPT_CONFIG_REQUIRED_FIELDS,
    PROMPT_CONFIG_OPTIONAL_FIELDS,
    VALID_USOS,
    MIN_ENTITY_LENGTH,
    SLUG_REGEX,
)


class ModulosValidatorService:

    # ==========================================================
    # ENTRYPOINT
    # ==========================================================
    @classmethod
    def validate(cls, modulos_json):

        errors = []

        data = cls._validate_json(
            modulos_json,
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

            path = f"modulos[{index}]"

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
            MODULOS_REQUIRED_FIELDS,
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

        # ======================================================
        # _id
        # ======================================================
        _id = item.get("_id")

        if _id and not re.match(
            SLUG_REGEX,
            _id
        ):

            errors.append({
                "tipoError": "_id inválido",
                "ubicacion": f"{path}._id",
                "elemento": _id,
                "sugerenciaCorreccion": "Debe ser slug válido"
            })

        # ======================================================
        # uso
        # ======================================================
        uso = item.get("uso")

        if uso not in VALID_USOS:

            errors.append({
                "tipoError": "uso inválido",
                "ubicacion": f"{path}.uso",
                "elemento": uso,
                "sugerenciaCorreccion": f"Debe ser uno de {list(VALID_USOS)}"
            })

        # ======================================================
        # entidades
        # ======================================================
        entidades = item.get("entidades")

        if not isinstance(entidades, list):

            errors.append({
                "tipoError": "entidades inválido",
                "ubicacion": f"{path}.entidades",
                "elemento": type(entidades).__name__,
                "sugerenciaCorreccion": "Debe ser lista"
            })

        else:

            if len(entidades) < MIN_ENTITY_LENGTH:

                errors.append({
                    "tipoError": "entidades vacío",
                    "ubicacion": f"{path}.entidades",
                    "elemento": entidades,
                    "sugerenciaCorreccion": "Debe contener al menos una entidad"
                })

            for entity in entidades:

                if not isinstance(entity, str):

                    errors.append({
                        "tipoError": "Entidad inválida",
                        "ubicacion": f"{path}.entidades",
                        "elemento": entity,
                        "sugerenciaCorreccion": "Cada entidad debe ser string"
                    })

        # ======================================================
        # prompt_config
        # ======================================================
        prompt_config = item.get("prompt_config")

        if not isinstance(prompt_config, dict):

            errors.append({
                "tipoError": "prompt_config inválido",
                "ubicacion": f"{path}.prompt_config",
                "elemento": type(prompt_config).__name__,
                "sugerenciaCorreccion": "Debe ser objeto"
            })

            return

        allowed = (
            PROMPT_CONFIG_REQUIRED_FIELDS
            |
            PROMPT_CONFIG_OPTIONAL_FIELDS
        )

        cls._validate_exact_keys(
            prompt_config,
            allowed,
            f"{path}.prompt_config",
            errors
        )

        # required
        for required in PROMPT_CONFIG_REQUIRED_FIELDS:

            if required not in prompt_config:

                errors.append({
                    "tipoError": "Campo faltante",
                    "ubicacion": f"{path}.prompt_config.{required}",
                    "elemento": None,
                    "sugerenciaCorreccion": f"Agregar {required}"
                })

        # prompt
        prompt = prompt_config.get("prompt")

        if prompt is not None:

            if not isinstance(prompt, list):

                errors.append({
                    "tipoError": "prompt inválido",
                    "ubicacion": f"{path}.prompt_config.prompt",
                    "elemento": type(prompt).__name__,
                    "sugerenciaCorreccion": "Debe ser lista"
                })

            else:

                for line in prompt:

                    if not isinstance(line, str):

                        errors.append({
                            "tipoError": "prompt inválido",
                            "ubicacion": f"{path}.prompt_config.prompt",
                            "elemento": line,
                            "sugerenciaCorreccion": "Cada línea debe ser string"
                        })

    # ==========================================================
    # VALIDATE KEYS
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

        for extra in keys - required_keys:

            errors.append({
                "tipoError": "Campo no permitido",
                "ubicacion": f"{path}.{extra}",
                "elemento": data.get(extra),
                "sugerenciaCorreccion": f"Eliminar {extra}"
            })