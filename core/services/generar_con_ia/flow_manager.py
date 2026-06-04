# core/services/generar_con_ia/flow_manager.py

from core.services.generar_con_ia.session.session_manager import (
    AISessionManager,
)

from core.services.generar_con_ia.flow.modulos_modelos_flow import (
    ModulosModelosFlow,
)

from core.services.generar_con_ia.flow.plantillas_pdf_flow import (
    PlantillasPDFFlow,
)

from core.services.generar_con_ia.flow.reportes_flow import (
    ReportesFlow,
)

from core.services.generar_con_ia.flow.dashboards_flow import (
    DashboardsFlow,
)

from core.services.generar_con_ia.flow.metadata_flow import (
    MetadataFlow,
)

from core.services.generar_con_ia.flow.aplicacion_flow import (
    AplicacionFlow,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    DEFAULT_ERROR_RESPONSE,
)


class GenerarConIAFlowManager:
    """
    Orquestador general del flujo Crear sistema con IA.
    """

    FLOW_MODULOS_MODELOS = "modulos_modelos"
    FLOW_PLANTILLAS_PDF = "plantillas_pdf"
    FLOW_REPORTES = "reportes"
    FLOW_DASHBOARDS = "dashboards"
    FLOW_METADATA = "metadata"
    FLOW_APLICACION = "aplicacion"

    FLOW_HANDLERS = {
        FLOW_MODULOS_MODELOS: ModulosModelosFlow,
        FLOW_PLANTILLAS_PDF: PlantillasPDFFlow,
        FLOW_REPORTES: ReportesFlow,
        FLOW_DASHBOARDS: DashboardsFlow,
        FLOW_METADATA: MetadataFlow,
        FLOW_APLICACION: AplicacionFlow,
    }

    AUTO_CONTINUE_FLOWS = {
        FLOW_PLANTILLAS_PDF,
        FLOW_REPORTES,
        FLOW_DASHBOARDS,
        FLOW_METADATA,
        FLOW_APLICACION,
    }

    @classmethod
    def handle(
        cls,
        *,
        request,
        user_message="",
        company=None,
        metadata=None,
    ):
        session = AISessionManager.get_session(
            request
        )

        try:
            cls._ensure_initial_flow(
                session
            )

            response = cls._execute_current_flow(
                session=session,
                user_message=user_message,
                company=company,
                metadata=metadata,
            )

            response = cls._auto_continue_if_needed(
                session=session,
                response=response,
                company=company,
                metadata=metadata,
            )

            cls._persist_after_response(
                request=request,
                session=session,
                response=response,
            )

            return response

        except Exception as exc:

            AISessionManager.save_session(
                request,
                session,
            )

            return cls._error_response(
                message=(
                    "Ha ocurrido un error procesando el flujo IA."
                ),
                data={
                    "error": str(exc),
                    "current_flow": session.current_flow,
                    "current_state": session.current_state,
                },
            )

    @classmethod
    def reset(
        cls,
        *,
        request,
    ):
        AISessionManager.reset_session(
            request
        )

        return {
            "success": True,
            "action": "informacion",
            "message": "Flujo reiniciado correctamente.",
            "data": {},
            "transition": "stay",
        }

    @classmethod
    def delete(
        cls,
        *,
        request,
    ):
        AISessionManager.delete_session(
            request
        )

        return {
            "success": True,
            "action": "informacion",
            "message": "Sesión IA eliminada correctamente.",
            "data": {},
            "transition": "stay",
        }

    @classmethod
    def _ensure_initial_flow(
        cls,
        session,
    ):
        if not session.current_flow:
            session.current_flow = cls.FLOW_MODULOS_MODELOS

    @classmethod
    def _execute_current_flow(
        cls,
        *,
        session,
        user_message,
        company,
        metadata,
    ):
        flow_name = session.current_flow

        flow_handler = cls._get_flow_handler(
            flow_name
        )

        if flow_handler is None:
            return cls._error_response(
                message=(
                    "No existe un handler para el flujo actual."
                ),
                data={
                    "current_flow": flow_name,
                    "current_state": session.current_state,
                },
            )

        return cls._execute_flow(
            flow_handler=flow_handler,
            session=session,
            user_message=user_message,
            company=company,
            metadata=metadata,
        )

    @classmethod
    def _auto_continue_if_needed(
        cls,
        *,
        session,
        response,
        company,
        metadata,
    ):
        """
        Si un flow termina con transition="next_step",
        ejecuta automáticamente la propuesta inicial del siguiente flow.

        Ejemplos:
        - modelos aprobados -> genera plantillas PDF
        - plantillas aprobadas -> genera reportes
        - reportes aprobados -> genera dashboards
        """

        if not isinstance(response, dict):
            return response

        if response.get("transition") != "next_step":
            return response

        next_flow = session.current_flow

        if next_flow not in cls.AUTO_CONTINUE_FLOWS:
            return response

        next_handler = cls._get_flow_handler(
            next_flow
        )

        if next_handler is None:
            return response

        next_response = cls._execute_flow(
            flow_handler=next_handler,
            session=session,
            user_message="",
            company=company,
            metadata=metadata,
        )

        if not isinstance(next_response, dict):
            return response

        previous_message = response.get(
            "message",
            "",
        )

        current_message = next_response.get(
            "message",
            "",
        )

        if previous_message and current_message:
            next_response["message"] = (
                f"{previous_message} {current_message}"
            )

        data = next_response.get("data")

        if isinstance(data, dict):
            data["previous_flow_message"] = previous_message

        return next_response

    @classmethod
    def _get_flow_handler(
        cls,
        flow_name,
    ):
        return cls.FLOW_HANDLERS.get(
            flow_name
        )

    @classmethod
    def _execute_flow(
        cls,
        *,
        flow_handler,
        session,
        user_message,
        company,
        metadata,
    ):
        if flow_handler is AplicacionFlow:
            return flow_handler.handle(
                session=session,
                user_message=user_message,
                company=company,
                metadata=metadata,
            )

        return flow_handler.handle(
            session=session,
            user_message=user_message,
        )

    @classmethod
    def _persist_after_response(
        cls,
        *,
        request,
        session,
        response,
    ):
        if cls._is_finished_response(
            response
        ):
            AISessionManager.delete_session(
                request
            )
            return

        AISessionManager.save_session(
            request,
            session,
        )

    @staticmethod
    def _is_finished_response(
        response,
    ):
        if not isinstance(response, dict):
            return False

        data = response.get(
            "data",
            {},
        )

        if not isinstance(data, dict):
            return False

        return data.get("finished") is True

    @staticmethod
    def _error_response(
        message,
        data=None,
    ):
        response = DEFAULT_ERROR_RESPONSE.copy()
        response["message"] = message
        response["data"] = data or {}

        return response