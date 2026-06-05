# core/services/standardize_collections/reportes/reportes_sync_orchestrator_service.py

from core.services.standardize_collections.reportes.reportes_validator_service import (
    ReportesValidatorService,
)

from core.services.standardize_collections.reportes.reportes_correction_service import (
    ReportesCorrectionService,
)


class ReportesSyncOrchestratorService:
    """
    Orquestador principal de reportes.
    """

    @classmethod
    def process_report(cls, report):

        # =========================
        # VALIDACIÓN INICIAL
        # =========================
        validation_1 = (
            ReportesValidatorService.validate(
                report
            )
        )

        if validation_1["is_valid"]:

            corrected_report = report

            changes = []

        else:

            # =========================
            # CORRECCIÓN
            # =========================
            correction = (
                ReportesCorrectionService.correct(
                    report
                )
            )

            corrected_report = (
                correction["corrected_data"]
            )

            changes = (
                correction["changes"]
            )

        # =========================
        # REVALIDACIÓN
        # =========================
        validation_2 = (
            ReportesValidatorService.validate(
                corrected_report
            )
        )

        if not validation_2["is_valid"]:

            return {
                "success": False,
                "stage": "validation",
                "errors": validation_2["errors"],
                "changes": changes,
                "final_report": corrected_report,
            }

        # =========================
        # RESULTADO FINAL
        # =========================
        return {
            "success": True,
            "stage": (
                "correction"
                if changes
                else "validation"
            ),
            "errors": [],
            "changes": changes,
            "final_report": corrected_report,
        }