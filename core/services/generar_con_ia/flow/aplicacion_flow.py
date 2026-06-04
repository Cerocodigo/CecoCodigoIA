# core/services/generar_con_ia/flow/aplicacion_flow.py

from core.db.mongo.services.plantillas_prehecho.template_import_query_service import (
    TemplateImportQueryService,
)

from core.db.mongo.services.models.model_query_service import (
    ModelQueryService,
)

from core.services.modules.update_model_mysql_schema_service import (
    UpdateModelMySQLSchemaService,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class AplicacionFlow:
    """
    Flow final de aplicación del sistema generado con IA.

    Responsabilidades:

    1. Recibir metadata completada desde frontend.
    2. Reemplazar colecciones MongoDB de la empresa.
    3. Leer modelos ya insertados en MongoDB.
    4. Sincronizar estructura MySQL desde los modelos.
    5. Limpiar la sesión IA.
    6. Responder finalización al frontend.

    Nota:
    - Este flow es el cierre real del backend.
    - No requiere finalizacion_flow.py en backend.
    """

    FLOW_NAME = "aplicacion"

    COLLECTION_MODULES = "modulos"
    COLLECTION_MODELS = "modelos"
    COLLECTION_PDF_TEMPLATES = "plantillas_pdf"
    COLLECTION_REPORTS = "reportes"
    COLLECTION_DASHBOARDS = "dashboard"
    COLLECTION_METADATA = "metadata"

    COLLECTION_ORDER = [
        COLLECTION_MODULES,
        COLLECTION_MODELS,
        COLLECTION_PDF_TEMPLATES,
        COLLECTION_REPORTS,
        COLLECTION_DASHBOARDS,
        COLLECTION_METADATA,
    ]

    # ==================================================
    # ENTRYPOINT
    # ==================================================
    @classmethod
    def handle(
        cls,
        session,
        user_message=None,
        company=None,
        metadata=None,
    ):
        """
        Ejecuta aplicación completa.

        Parámetros:
        - session: AISession actual.
        - company: empresa destino.
        - metadata: metadata completada por frontend.
        - user_message: opcional. Puede contener metadata si viene como dict.
        """

        if company is None:
            return cls._error_response(
                "No se recibió la empresa destino."
            )

        try:
            metadata_to_apply = cls._resolve_metadata(
                session=session,
                user_message=user_message,
                metadata=metadata,
            )

            collections_payload = cls._build_collections_payload(
                session=session,
                metadata=metadata_to_apply,
            )

            mongo_result = cls._replace_mongo_collections(
                company=company,
                collections_payload=collections_payload,
            )

            mysql_result = cls._sync_mysql_from_mongo_models(
                company=company,
            )

            cls._clear_ai_session(
                session
            )

            return cls._success_response(
                message=(
                    "Aplicación generada correctamente. "
                    "Las colecciones fueron guardadas en MongoDB "
                    "y las tablas MySQL fueron sincronizadas."
                ),
                data={
                    "mongo": mongo_result,
                    "mysql": mysql_result,
                    "finished": True,
                },
                transition="next_step",
            )

        except Exception as exc:
            return cls._error_response(
                message="No se pudo aplicar el sistema generado.",
                data={
                    "error": str(exc),
                },
            )

    # ==================================================
    # RESOLVER METADATA
    # ==================================================
    @classmethod
    def _resolve_metadata(
        cls,
        session,
        user_message=None,
        metadata=None,
    ):
        """
        Obtiene la metadata final completada por frontend.

        Prioridad:
        1. Parámetro metadata
        2. user_message["metadata"]
        3. user_message["approved_metadata"]
        4. session.approved_metadata
        """

        if isinstance(metadata, list):
            return metadata

        if isinstance(user_message, dict):

            if isinstance(user_message.get("metadata"), list):
                return user_message["metadata"]

            if isinstance(user_message.get("approved_metadata"), list):
                return user_message["approved_metadata"]

        return session.approved_metadata or []

    # ==================================================
    # PAYLOAD COLECCIONES
    # ==================================================
    @classmethod
    def _build_collections_payload(
        cls,
        session,
        metadata,
    ):
        """
        Construye el payload final por colección.
        """

        return {
            cls.COLLECTION_MODULES: cls._ensure_list(
                session.approved_modules
            ),

            cls.COLLECTION_MODELS: cls._ensure_list(
                session.approved_models
            ),

            cls.COLLECTION_PDF_TEMPLATES: cls._unwrap_documents(
                session.approved_pdf_templates,
                possible_keys=[
                    "pdf_template",
                    "plantilla_pdf",
                    "template",
                ],
            ),

            cls.COLLECTION_REPORTS: cls._unwrap_documents(
                session.approved_reports,
                possible_keys=[
                    "report",
                    "reporte",
                ],
            ),

            cls.COLLECTION_DASHBOARDS: cls._unwrap_documents(
                session.approved_dashboards,
                possible_keys=[
                    "dashboard",
                    "widget",
                ],
            ),

            cls.COLLECTION_METADATA: cls._ensure_list(
                metadata
            ),
        }

    # ==================================================
    # REEMPLAZAR MONGO
    # ==================================================
    @classmethod
    def _replace_mongo_collections(
        cls,
        company,
        collections_payload,
    ):
        """
        Vacía e inserta todas las colecciones del flujo IA.

        En este flujo metadata NO está protegida:
        también se elimina y reemplaza completamente.
        """

        result = {}

        for collection_name in cls.COLLECTION_ORDER:

            documents = collections_payload.get(
                collection_name,
                [],
            )

            deleted_count = (
                TemplateImportQueryService
                .delete_all_documents(
                    company=company,
                    collection_name=collection_name,
                )
            )

            inserted_ids = []

            if documents:
                inserted_ids = (
                    TemplateImportQueryService
                    .insert_many_documents(
                        company=company,
                        collection_name=collection_name,
                        documents=documents,
                    )
                )

            result[collection_name] = {
                "deleted_count": deleted_count,
                "inserted_count": len(inserted_ids),
                "inserted_ids": [
                    str(item)
                    for item in inserted_ids
                ],
            }

        return result

    # ==================================================
    # SINCRONIZAR MYSQL
    # ==================================================
    @classmethod
    def _sync_mysql_from_mongo_models(
        cls,
        company,
    ):
        """
        Lee modelos desde MongoDB y sincroniza MySQL.

        La sincronización real queda delegada a:
        UpdateModelMySQLSchemaService.sync_schema_for_model()
        """

        models = (
            ModelQueryService
            .get_models_for_company(
                company=company,
                is_raw=True,
            )
        )

        sync_results = []

        for model in models:

            result = (
                UpdateModelMySQLSchemaService
                .sync_schema_for_model(
                    model=model,
                    company=company,
                )
            )

            sync_results.append(
                result
            )

        return {
            "models_processed": len(models),
            "tables": sync_results,
        }

    # ==================================================
    # LIMPIAR SESIÓN IA
    # ==================================================
    @staticmethod
    def _clear_ai_session(
        session,
    ):
        """
        Limpia toda la data temporal del flujo IA.
        """

        session.current_flow = ""
        session.current_state = ""

        session.business_description = ""
        session.conversation = []

        session.approved_modules = []
        session.approved_models = []
        session.approved_pdf_templates = []
        session.approved_reports = []
        session.approved_dashboards = []
        session.approved_metadata = []

        session.proposed_modules = []
        session.proposed_models = []
        session.proposed_pdf_templates = []
        session.proposed_reports = []
        session.proposed_dashboards = []
        session.proposed_metadata = []

        session.changes_requested = []

    # ==================================================
    # HELPERS
    # ==================================================
    @staticmethod
    def _ensure_list(
        value,
    ):
        if isinstance(value, list):
            return value

        return []

    @classmethod
    def _unwrap_documents(
        cls,
        items,
        possible_keys,
    ):
        """
        Soporta propuestas envueltas tipo:
        {
            "nombre": "...",
            "descripcion": "...",
            "pdf_template": {...}
        }

        y también documentos directos.
        """

        clean_items = []

        if not isinstance(items, list):
            return clean_items

        for item in items:

            if not isinstance(item, dict):
                continue

            document = cls._extract_document(
                item=item,
                possible_keys=possible_keys,
            )

            if isinstance(document, dict):
                clean_items.append(document)

        return clean_items

    @staticmethod
    def _extract_document(
        item,
        possible_keys,
    ):
        for key in possible_keys:

            value = item.get(key)

            if isinstance(value, dict):
                return value

        return item

    # ==================================================
    # RESPONSES
    # ==================================================
    @staticmethod
    def _success_response(
        message,
        data=None,
        transition="stay",
    ):
        return {
            "success": True,
            "action": "informacion",
            "message": message,
            "data": data or {},
            "transition": transition,
        }

    @staticmethod
    def _error_response(
        message,
        data=None,
    ):
        response = DEFAULT_ERROR_RESPONSE.copy()
        response["message"] = message
        response["data"] = data or {}

        return response