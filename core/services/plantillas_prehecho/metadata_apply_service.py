# core/services/plantillas_prehecho/metadata_apply_service.py

from copy import deepcopy

from core.db.mongo.services.plantillas_prehecho.metadata_query_service import (
    MetadataQueryService,
)

from core.services.plantillas_prehecho.metadata_file_service import (
    MetadataFileService,
)

from core.services.standardize_collections.metadata.constants import (
    TIPO_METADATA_UI_RELATION,
    HTML_TYPE_VALIDATION_DEFAULTS,
    FILE_HTML_TYPES,
    FILE_HTML_DIRECTORIES,
)


class MetadataApplyService:
    """
    Servicio encargado de procesar
    metadata dinámica y aplicarla
    en MongoDB.
    """

    # =========================
    # Resolver tipo metadata
    # =========================
    @staticmethod
    def resolve_metadata_type(
        *,
        tipo_html,
    ):
        """
        Convierte tipo html
        hacia tipo lógico metadata.

        Ejemplo:
        - texto -> valor
        - imagen -> imagen
        - p12 -> p12
        """

        for (
            metadata_type,
            valid_html_types,
        ) in TIPO_METADATA_UI_RELATION.items():

            if tipo_html in valid_html_types:
                return metadata_type

        return "valor"

    # =========================
    # Aplicar metadata
    # =========================
    @staticmethod
    def apply_metadata(
        *,
        company,
        metadata_definition,
        request_files,
        request_post,
    ):
        """
        Procesa metadata dinámica enviada
        desde frontend.

        Reglas:
        - _id = variable
        - si existe -> reemplaza
        - si no existe -> inserta
        """

        processed_documents = []

        # =========================
        # Recorrer definición
        # =========================
        for item in metadata_definition:

            # Base sqlite
            variable = item["variable"]

            # Este tipo representa: el tipo html a renderizar
            tipo_html = item["tipo"]

            label = item.get("label",variable)

            help_text = item.get("help_text","")

            validaciones = item.get("validaciones", {})

            directorio = item.get("directorio", None)

            valor_final = None

            # =========================
            # Resolver tipo metadata
            # =========================
            metadata_type = MetadataApplyService.resolve_metadata_type(
                tipo_html=tipo_html,
            )

            # =========================
            # Defaults validaciones
            # =========================
            default_validations = deepcopy(
                HTML_TYPE_VALIDATION_DEFAULTS.get(
                    tipo_html,
                    {},
                )
            )

            # =========================
            # Merge validaciones
            # =========================
            merged_validations = {
                **default_validations,
                **validaciones,
            }

            # =========================
            # Directorio automático
            # =========================
            if (tipo_html in FILE_HTML_TYPES and not directorio):
                directorio = (FILE_HTML_DIRECTORIES.get(tipo_html))

            # =========================
            # Archivos
            # =========================
            if tipo_html in FILE_HTML_TYPES:
                uploaded_file = request_files.get(variable)

                if uploaded_file:
                    saved_file = (
                        MetadataFileService.save_file(
                            company_id=str(company.id),
                            uploaded_file=uploaded_file,
                            file_type=tipo_html,
                        )
                    )
                    valor_final = (saved_file["relative_url"])

            # =========================
            # Valores normales
            # =========================
            else:
                valor_final = request_post.get(variable,"")

            # =========================
            # Documento metadata
            # =========================
            document = {
                # =========================
                # Base metadata
                # =========================
                "_id": variable,
                "variable": variable,
                "valor": valor_final,
                "tipo": metadata_type, # valor | imagen | p12

                # =========================
                # Configuración UI
                # =========================
                "configuracion_ui": {
                    "tipo_html": tipo_html, # texto | textarea | etc
                    "label": label,
                    "help_text": help_text,
                    "validaciones": (
                        merged_validations
                    ),
                    "directorio": directorio,
                },
            }

            # =========================
            # Upsert metadata
            # =========================
            MetadataQueryService.upsert_metadata(
                company=company,
                document=document,
            )

            processed_documents.append(document)

        return processed_documents