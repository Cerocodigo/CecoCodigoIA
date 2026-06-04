# core/services/standardize_collections/modulos/modulos_sync_orchestrator_service.py

from core.services.standardize_collections.modulos.modulos_validator_service import (
    ModulosValidatorService,
)

from core.services.standardize_collections.modulos.modulos_correction_service import (
    ModulosCorrectionService,
)


class ModulosSyncOrchestratorService:
    """
    Orquestador principal de colección modulos.
    """

    # ==========================================================
    # ENTRYPOINT
    # ==========================================================
    @classmethod
    def process_modulos(cls, modulos):

        # ======================================================
        # VALIDACIÓN INICIAL
        # ======================================================
        validation_1 = (
            ModulosValidatorService.validate(
                modulos
            )
        )

        if validation_1["is_valid"]:

            corrected_data = modulos
            changes = []

        else:

            # ==================================================
            # CORRECCIÓN
            # ==================================================
            correction = (
                ModulosCorrectionService.correct(
                    modulos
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
            ModulosValidatorService.validate(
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