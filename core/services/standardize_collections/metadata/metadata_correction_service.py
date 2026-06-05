# core/services/standardize_collections/metadata/metadata_correction_service.py

import copy
import re
import unicodedata

from core.services.standardize_collections.metadata.constants import (
    METADATA_REQUIRED_FIELDS,
    CONFIG_UI_REQUIRED_FIELDS,
    METADATA_DEFAULTS,
    CONFIG_UI_DEFAULTS,
    METADATA_TYPES,
    VALID_HTML_TYPES,
    TIPO_METADATA_UI_RELATION,
    HTML_TYPE_VALIDATION_STRUCTURE,
    HTML_TYPE_VALIDATION_DEFAULTS,
    FILE_HTML_TYPES,
    FILE_HTML_DIRECTORIES,
)


class MetadataCorrectionService:
    """
    Servicio encargado de aplicar correcciones
    automáticas sobre colección metadata.
    """

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def correct(cls, metadata):
        data = copy.deepcopy(metadata)
        changes = []

        if not isinstance(data, list):
            return {
                "corrected_data": [],
                "changes": [
                    "root reiniciado a lista vacía"
                ]
            }

        for index, item in enumerate(data):
            path = f"metadata[{index}]"

            cls._correct_metadata(
                item,
                path,
                changes
            )

            cls._correct_config_ui(
                item,
                path,
                changes
            )

        return {
            "corrected_data": data,
            "changes": changes
        }

    # ==================================================
    # CORRECCIÓN METADATA
    # ==================================================
    @classmethod
    def _correct_metadata(
        cls,
        item,
        path,
        changes
    ):

        # =========================
        # eliminar extras
        # =========================
        for key in list(item.keys()):
            if key not in METADATA_REQUIRED_FIELDS:
                del item[key]

                changes.append(
                    f"{path}.{key} eliminado"
                )

        # =========================
        # agregar defaults
        # =========================
        for key, default in METADATA_DEFAULTS.items():
            if key not in item:
                item[key] = default

                changes.append(
                    f"{path}.{key} agregado"
                )

        # =========================
        # inferir _id
        # =========================
        if not item.get("_id") and item.get("variable"):
            item["_id"] = cls._slugify(
                item["variable"]
            )

            changes.append(
                f"{path}._id inferido"
            )

        # =========================
        # inferir variable
        # =========================
        if not item.get("variable") and item.get("_id"):
            item["variable"] = item["_id"]

            changes.append(
                f"{path}.variable inferido"
            )

        # =========================
        # tipo inválido
        # =========================
        tipo = item.get("tipo")

        if tipo not in METADATA_TYPES:
            item["tipo"] = "valor"

            changes.append(
                f"{path}.tipo corregido"
            )

        # =========================
        # config_ui inválido
        # =========================
        if not isinstance(
            item.get("configuracion_ui"),
            dict
        ):
            item["configuracion_ui"] = {}

            changes.append(
                f"{path}.configuracion_ui reiniciado"
            )

    # ==================================================
    # CORRECCIÓN CONFIG UI
    # ==================================================
    @classmethod
    def _correct_config_ui(
        cls,
        item,
        path,
        changes
    ):
        config_ui = item["configuracion_ui"]

        # =========================
        # eliminar extras
        # =========================
        for key in list(config_ui.keys()):
            if key not in CONFIG_UI_REQUIRED_FIELDS:
                del config_ui[key]

                changes.append(
                    f"{path}.configuracion_ui.{key} eliminado"
                )

        # =========================
        # agregar defaults
        # =========================
        for key, default in CONFIG_UI_DEFAULTS.items():
            if key not in config_ui:
                config_ui[key] = default

                changes.append(
                    f"{path}.configuracion_ui.{key} agregado"
                )

        tipo = item.get("tipo")

        tipo_html = config_ui.get("tipo_html")

        # =========================
        # tipo_html inválido
        # =========================
        valid_htmls = (
            TIPO_METADATA_UI_RELATION.get(
                tipo,
                {"texto"}
            )
        )

        if tipo_html not in valid_htmls:

            config_ui["tipo_html"] = list(valid_htmls)[0]

            tipo_html = config_ui["tipo_html"]

            changes.append(
                f"{path}.configuracion_ui.tipo_html corregido"
            )

        # =========================
        # validaciones inválidas
        # =========================
        validaciones = config_ui.get("validaciones")

        if not isinstance(validaciones, dict):

            config_ui["validaciones"] = {}

            validaciones = config_ui["validaciones"]

            changes.append(
                f"{path}.configuracion_ui.validaciones reiniciado"
            )

        required_structure = (
            HTML_TYPE_VALIDATION_STRUCTURE.get(
                tipo_html,
                set()
            )
        )

        defaults = (
            HTML_TYPE_VALIDATION_DEFAULTS.get(
                tipo_html,
                {}
            )
        )

        # =========================
        # eliminar extras
        # =========================
        for key in list(validaciones.keys()):

            if key not in required_structure:

                del validaciones[key]

                changes.append(
                    f"{path}.configuracion_ui.validaciones.{key} eliminado"
                )

        # =========================
        # agregar faltantes
        # =========================
        for key in required_structure:

            if key not in validaciones:

                validaciones[key] = defaults.get(key)

                changes.append(
                    f"{path}.configuracion_ui.validaciones.{key} agregado"
                )

        # =========================
        # directorio automático
        # =========================
        if tipo_html in FILE_HTML_TYPES:

            if not config_ui.get("directorio"):

                config_ui["directorio"] = (
                    FILE_HTML_DIRECTORIES.get(
                        tipo_html
                    )
                )

                changes.append(
                    f"{path}.configuracion_ui.directorio inferido"
                )

    # ==================================================
    # UTIL
    # ==================================================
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

