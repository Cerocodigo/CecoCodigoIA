# core/services/generar_con_ia/session/session_manager.py

from core.services.generar_con_ia.session.session_model import (
    AISession,
)

from core.services.generar_con_ia.session.session_serializer import (
    AISessionSerializer,
)


class AISessionManager:
    """
    Punto único de acceso al estado del asistente IA.

    Responsabilidades:

    - Obtener sesión actual
    - Crear sesión inicial
    - Guardar sesión
    - Reiniciar sesión

    Persistencia:
    Django Session
    """

    SESSION_KEY = "generar_con_ia_session"

    # ==================================================
    # GET OR CREATE
    # ==================================================
    @classmethod
    def get_session(
        cls,
        request,
    ):
        """
        Obtiene la sesión actual.

        Si no existe:
        crea una nueva.
        """

        data = request.session.get(
            cls.SESSION_KEY
        )

        if not data:

            session = AISession()

            cls.save_session(
                request,
                session,
            )

            return session

        return AISessionSerializer.from_dict(
            data
        )

    # ==================================================
    # SAVE
    # ==================================================
    @classmethod
    def save_session(
        cls,
        request,
        session: AISession,
    ):
        """
        Persiste la sesión actual.
        """

        request.session[
            cls.SESSION_KEY
        ] = AISessionSerializer.to_dict(
            session
        )

        request.session.modified = True

    # ==================================================
    # RESET
    # ==================================================
    @classmethod
    def reset_session(
        cls,
        request,
    ):
        """
        Reinicia completamente
        el flujo IA.
        """

        session = AISession()

        cls.save_session(
            request,
            session,
        )

        return session

    # ==================================================
    # DELETE
    # ==================================================
    @classmethod
    def delete_session(
        cls,
        request,
    ):
        """
        Elimina la sesión IA.
        """

        if cls.SESSION_KEY in request.session:

            del request.session[
                cls.SESSION_KEY
            ]

            request.session.modified = True

    # ==================================================
    # EXISTS
    # ==================================================
    @classmethod
    def exists(
        cls,
        request,
    ):
        """
        Indica si existe
        una sesión IA activa.
        """

        return (
            cls.SESSION_KEY
            in request.session
        )