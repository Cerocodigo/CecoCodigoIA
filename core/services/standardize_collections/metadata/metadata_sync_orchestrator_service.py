# core/services/standardize_collections/metadata/metadata_sync_orchestrator_service.py
# ==================================================
# Orquestador principal de metadata
# ==================================================

from core.services.standardize_collections.metadata.metadata_correction_service import (
    MetadataCorrectionService,
)

from core.services.standardize_collections.metadata.metadata_validator_service import (
    MetadataValidatorService,
)


class MetadataSyncOrchestratorService:
    """
    Orquesta el flujo completo:

    1. Validación inicial
    2. Corrección automática
    3. Re-validación

    Garantiza:
    - No marcar metadata inválida como válida
    - Aplicar defaults automáticos
    - Estandarizar estructura final
    """

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def process_metadata(
        cls,
        metadata,
    ):
        """
        Retorna:
        {
            "success": bool,
            "stage": "validation" | "correction",
            "errors": [],
            "changes": [],
            "final_data": []
        }
        """

        # ==================================================
        # 1. VALIDACIÓN INICIAL
        # ==================================================
        validation_1 = (
            MetadataValidatorService.validate(
                metadata
            )
        )

        # ==================================================
        # YA ES VÁLIDO
        # ==================================================
        if validation_1["is_valid"]:
            corrected_data = metadata
            changes = []

        # ==================================================
        # CORRECCIÓN
        # ==================================================
        else:
            correction = (
                MetadataCorrectionService.correct(
                    metadata
                )
            )

            corrected_data = (
                correction["corrected_data"]
            )

            changes = correction["changes"]

        # ==================================================
        # 3. RE-VALIDACIÓN
        # ==================================================
        validation_2 = (
            MetadataValidatorService.validate(
                corrected_data
            )
        )

        # ==================================================
        # FALLÓ RE-VALIDACIÓN
        # ==================================================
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
