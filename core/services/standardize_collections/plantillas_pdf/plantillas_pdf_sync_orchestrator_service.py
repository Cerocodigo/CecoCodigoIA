# core/services/standardize_collections/plantillas_pdf/plantillas_pdf_sync_orchestrator_service.py

from core.services.standardize_collections.plantillas_pdf.plantillas_pdf_validator_service import (
    PlantillasPDFValidatorService,
)

from core.services.standardize_collections.plantillas_pdf.plantillas_pdf_correction_service import (
    PlantillasPDFCorrectionService,
)


class PlantillasPDFSyncOrchestratorService:
    """
    Orquesta validación y corrección
    de colección plantillas_pdf
    """

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def process_pdf_template(
        cls,
        pdf_template,
    ):

        # ==================================================
        # VALIDACIÓN INICIAL
        # ==================================================
        validation_1 = (
            PlantillasPDFValidatorService.validate(
                pdf_template
            )
        )

        if validation_1["is_valid"]:

            corrected_data = pdf_template

            changes = []

        else:

            correction = (
                PlantillasPDFCorrectionService.correct(
                    pdf_template
                )
            )

            corrected_data = (
                correction["corrected_data"]
            )

            changes = correction["changes"]

        # ==================================================
        # REVALIDACIÓN
        # ==================================================
        validation_2 = (
            PlantillasPDFValidatorService.validate(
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

        # ==================================================
        # RESULTADO FINAL
        # ==================================================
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