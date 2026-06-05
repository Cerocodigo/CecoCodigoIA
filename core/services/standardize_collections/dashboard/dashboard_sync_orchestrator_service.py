# core/services/standardize_collections/dashboard/dashboard_sync_orchestrator_service.py

from core.services.standardize_collections.dashboard.dashboard_validator_service import (
    DashboardValidatorService,
)

from core.services.standardize_collections.dashboard.dashboard_correction_service import (
    DashboardCorrectionService,
)


class DashboardSyncOrchestratorService:
    """
    Orquestador principal de dashboard.
    """

    # ==========================================================
    # ENTRYPOINT
    # ==========================================================
    @classmethod
    def process_dashboard(cls, dashboard):

        # ======================================================
        # VALIDACIÓN INICIAL
        # ======================================================
        validation_1 = (
            DashboardValidatorService.validate(
                dashboard
            )
        )

        if validation_1["is_valid"]:

            corrected_data = dashboard
            changes = []

        else:

            # ==================================================
            # CORRECCIÓN
            # ==================================================
            correction = (
                DashboardCorrectionService.correct(
                    dashboard
                )
            )

            corrected_data = correction[
                "corrected_data"
            ]

            changes = correction[
                "changes"
            ]

        # ======================================================
        # REVALIDACIÓN
        # ======================================================
        validation_2 = (
            DashboardValidatorService.validate(
                corrected_data
            )
        )

        if not validation_2["is_valid"]:

            return {
                "success": False,
                "stage": "validation",
                "errors": validation_2["errors"],
                "changes": changes,
                "final_data": corrected_data,
            }

        # ======================================================
        # OK
        # ======================================================
        return {
            "success": True,
            "stage": (
                "correction"
                if changes
                else "validation"
            ),
            "errors": [],
            "changes": changes,
            "final_data": corrected_data,
        }