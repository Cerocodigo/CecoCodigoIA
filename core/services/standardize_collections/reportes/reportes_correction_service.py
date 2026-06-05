# core/services/standardize_collections/reportes/reportes_correction_service.py

import copy
import re
import unicodedata

from core.services.standardize_collections.reportes.constants import (
    REPORT_REQUIRED_FIELDS,
    EXPORTABLE_DEFAULTS,
    PARAMETROS_DEFAULTS,
    REPORT_DEFAULTS,
    VINCULOS_DEFAULTS,
)


class ReportesCorrectionService:

    @classmethod
    def correct(cls, report):

        data = copy.deepcopy(report)

        changes = []

        if not isinstance(data, dict):

            return {
                "corrected_data": {},
                "changes": [
                    "root reiniciado"
                ]
            }

        # =========================
        # eliminar extras
        # =========================
        for key in list(data.keys()):

            if key not in REPORT_REQUIRED_FIELDS:

                del data[key]

                changes.append(
                    f"root.{key} eliminado"
                )

        # =========================
        # defaults
        # =========================
        for key, value in REPORT_DEFAULTS.items():

            if key not in data:

                data[key] = value

                changes.append(
                    f"root.{key} agregado"
                )

        # =========================
        # slug
        # =========================
        if not data.get("_id") and data.get("nombre"):

            data["_id"] = cls._slugify(
                data["nombre"]
            )

            changes.append(
                "root._id inferido"
            )

        # =========================
        # exportable
        # =========================
        if not isinstance(
            data.get("exportable"),
            dict
        ):

            data["exportable"] = (
                copy.deepcopy(
                    EXPORTABLE_DEFAULTS
                )
            )

            changes.append(
                "root.exportable reiniciado"
            )

        # =========================
        # parametros
        # =========================
        if not isinstance(
            data.get("parametros"),
            dict
        ):

            data["parametros"] = (
                copy.deepcopy(
                    PARAMETROS_DEFAULTS
                )
            )

            changes.append(
                "root.parametros reiniciado"
            )

        # =========================
        # niveles
        # =========================
        if not isinstance(
            data.get("niveles"),
            list
        ):

            data["niveles"] = []

            changes.append(
                "root.niveles reiniciado"
            )

        for index, nivel in enumerate(
            data["niveles"]
        ):

            path = f"root.niveles[{index}]"

            if not isinstance(
                nivel.get("vinculos"),
                dict
            ):

                nivel["vinculos"] = (
                    copy.deepcopy(
                        VINCULOS_DEFAULTS
                    )
                )

                changes.append(
                    f"{path}.vinculos reiniciado"
                )

        return {
            "corrected_data": data,
            "changes": changes
        }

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