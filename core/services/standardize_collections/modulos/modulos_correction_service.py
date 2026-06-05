# core/services/standardize_collections/modulos/modulos_correction_service.py

import copy
import re
import unicodedata

from core.services.standardize_collections.modulos.constants import (
    MODULOS_REQUIRED_FIELDS,
    MODULOS_DEFAULTS,
    VALID_USOS,
    PROMPT_CONFIG_REQUIRED_FIELDS,
    PROMPT_CONFIG_OPTIONAL_FIELDS,
    PROMPT_CONFIG_DEFAULTS,
)


class ModulosCorrectionService:

    # ==========================================================
    # ENTRYPOINT
    # ==========================================================
    @classmethod
    def correct(cls, modulos):

        data = copy.deepcopy(modulos)

        changes = []

        if not isinstance(data, list):

            return {
                "corrected_data": [],
                "changes": [
                    "root reiniciado a lista vacía"
                ]
            }

        for index, item in enumerate(data):

            path = f"modulos[{index}]"

            cls._correct_item(
                item,
                path,
                changes
            )

        return {
            "corrected_data": data,
            "changes": changes
        }

    # ==========================================================
    # ITEM
    # ==========================================================
    @classmethod
    def _correct_item(
        cls,
        item,
        path,
        changes
    ):

        # ======================================================
        # eliminar extras
        # ======================================================
        for key in list(item.keys()):

            if key not in MODULOS_REQUIRED_FIELDS:

                del item[key]

                changes.append(
                    f"{path}.{key} eliminado"
                )

        # ======================================================
        # defaults
        # ======================================================
        for key, default in MODULOS_DEFAULTS.items():

            if key not in item:

                item[key] = copy.deepcopy(default)

                changes.append(
                    f"{path}.{key} agregado"
                )

        # ======================================================
        # _id
        # ======================================================
        if not item.get("_id") and item.get("nombre"):

            item["_id"] = cls._slugify(
                item["nombre"]
            )

            changes.append(
                f"{path}._id inferido"
            )

        # ======================================================
        # uso
        # ======================================================
        if item.get("uso") not in VALID_USOS:

            item["uso"] = "medio"

            changes.append(
                f"{path}.uso corregido"
            )

        # ======================================================
        # entidades
        # ======================================================
        entidades = item.get("entidades")

        if not isinstance(entidades, list):

            item["entidades"] = []

            changes.append(
                f"{path}.entidades reiniciado"
            )

        # ======================================================
        # prompt_config
        # ======================================================
        prompt_config = item.get("prompt_config")

        if not isinstance(prompt_config, dict):

            item["prompt_config"] = {}

            prompt_config = item["prompt_config"]

            changes.append(
                f"{path}.prompt_config reiniciado"
            )

        allowed = (
            PROMPT_CONFIG_REQUIRED_FIELDS
            |
            PROMPT_CONFIG_OPTIONAL_FIELDS
        )

        # eliminar extras
        for key in list(prompt_config.keys()):

            if key not in allowed:

                del prompt_config[key]

                changes.append(
                    f"{path}.prompt_config.{key} eliminado"
                )

        # defaults
        for key, default in PROMPT_CONFIG_DEFAULTS.items():

            if key not in prompt_config:

                prompt_config[key] = copy.deepcopy(default)

                changes.append(
                    f"{path}.prompt_config.{key} agregado"
                )

        # prompt
        prompt = prompt_config.get("prompt")

        if prompt is not None:

            if not isinstance(prompt, list):

                prompt_config["prompt"] = []

                changes.append(
                    f"{path}.prompt_config.prompt corregido"
                )

    # ==========================================================
    # UTIL
    # ==========================================================
    @staticmethod
    def _slugify(text):

        text = (
            unicodedata
            .normalize("NFKD", text)
            .encode("ascii", "ignore")
            .decode("ascii")
        )

        text = re.sub(
            r"[ \-]+",
            "_",
            text.lower()
        )

        text = re.sub(
            r"[^a-z0-9_]",
            "",
            text
        )

        return re.sub(
            r"_+",
            "_",
            text
        ).strip("_")