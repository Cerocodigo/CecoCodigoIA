# core/services/standardize_collections/dashboard/dashboard_correction_service.py

import copy
import re
import unicodedata

from core.services.standardize_collections.dashboard.constants import (
    DASHBOARD_REQUIRED_FIELDS,
    DASHBOARD_DEFAULTS,
    DASHBOARD_MODELS,
    DASHBOARD_CONFIG_REQUIRED_FIELDS,
    DASHBOARD_CONFIG_DEFAULTS,
    VALID_HTML_CLASSES,
)


class DashboardCorrectionService:

    # ==========================================================
    # ENTRYPOINT
    # ==========================================================
    @classmethod
    def correct(cls, dashboard):

        data = copy.deepcopy(dashboard)

        changes = []

        if not isinstance(data, list):

            return {
                "corrected_data": [],
                "changes": [
                    "root reiniciado a lista vacía"
                ]
            }

        for index, item in enumerate(data):

            path = f"dashboard[{index}]"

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

            if key not in DASHBOARD_REQUIRED_FIELDS:

                del item[key]

                changes.append(
                    f"{path}.{key} eliminado"
                )

        # ======================================================
        # defaults
        # ======================================================
        for key, default in DASHBOARD_DEFAULTS.items():

            if key not in item:

                item[key] = copy.deepcopy(default)

                changes.append(
                    f"{path}.{key} agregado"
                )

        # ======================================================
        # _id
        # ======================================================
        if not item.get("_id") and item.get("titulo"):

            item["_id"] = cls._slugify(
                item["titulo"]
            )

            changes.append(
                f"{path}._id inferido"
            )

        # ======================================================
        # modeloChart
        # ======================================================
        modelo = item.get("modeloChart")

        if modelo not in DASHBOARD_MODELS:

            item["modeloChart"] = "Tabla"

            modelo = "Tabla"

            changes.append(
                f"{path}.modeloChart corregido"
            )

        # ======================================================
        # htmlClass
        # ======================================================
        if item.get("htmlClass") not in VALID_HTML_CLASSES:

            item["htmlClass"] = "col-md-12"

            changes.append(
                f"{path}.htmlClass corregido"
            )

        # ======================================================
        # orden
        # ======================================================
        if not isinstance(item.get("orden"), int):

            item["orden"] = 1

            changes.append(
                f"{path}.orden corregido"
            )

        # ======================================================
        # configuración
        # ======================================================
        config = item.get("configuracion")

        if not isinstance(config, dict):

            item["configuracion"] = {}

            config = item["configuracion"]

            changes.append(
                f"{path}.configuracion reiniciado"
            )

        required = DASHBOARD_CONFIG_REQUIRED_FIELDS.get(
            modelo,
            set()
        )

        defaults = DASHBOARD_CONFIG_DEFAULTS.get(
            modelo,
            {}
        )

        # eliminar extras
        for key in list(config.keys()):

            if key not in required:

                del config[key]

                changes.append(
                    f"{path}.configuracion.{key} eliminado"
                )

        # agregar faltantes
        for key in required:

            if key not in config:

                config[key] = defaults.get(key)

                changes.append(
                    f"{path}.configuracion.{key} agregado"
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