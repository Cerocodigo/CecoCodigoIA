# core/views/generar_con_ia/chat_api_view.py

import json

from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

from core.services.generar_con_ia.flow_manager import (
    GenerarConIAFlowManager,
)


@require_POST
@csrf_exempt
def chat_api_view(request):

    # ==================================================
    # USER / COMPANY CONTEXT
    # ==================================================
    user = getattr(request, "user_ctx", None)
    company = getattr(request, "company_ctx", None)
    user_company = getattr(request, "user_company_ctx", None)

    if not user or not company or not user_company:
        return JsonResponse(
            {
                "success": False,
                "error": "unauthorized",
            },
            status=401,
        )

    # ==================================================
    # REQUEST BODY
    # ==================================================
    try:
        body = json.loads(
            request.body.decode("utf-8")
        )

    except json.JSONDecodeError:
        return JsonResponse(
            {
                "success": False,
                "error": "invalid JSON body",
            },
            status=400,
        )

    if not isinstance(body, dict):
        return JsonResponse(
            {
                "success": False,
                "error": "invalid request body",
            },
            status=400,
        )

    # ==================================================
    # ACTIONS ESPECIALES
    # ==================================================
    action = body.get("action")

    if action == "reset":
        response = GenerarConIAFlowManager.reset(
            request=request,
        )

        return JsonResponse(
            response,
            status=200,
        )

    if action == "delete":
        response = GenerarConIAFlowManager.delete(
            request=request,
        )

        return JsonResponse(
            response,
            status=200,
        )

    # ==================================================
    # USER MESSAGE / PAYLOAD
    # ==================================================
    user_message = _extract_user_message(
        body
    )

    if user_message is None:
        return JsonResponse(
            {
                "success": False,
                "error": "message field is required",
            },
            status=400,
        )

    # ==================================================
    # METADATA COMPLETADA DESDE FRONTEND
    # ==================================================
    metadata = body.get(
        "metadata"
    )

    # ==================================================
    # FLOW MANAGER
    # ==================================================
    response = GenerarConIAFlowManager.handle(
        request=request,
        user_message=user_message,
        company=company,
        metadata=metadata,
    )

    return JsonResponse(
        response,
        status=200,
        safe=False,
    )


# ==================================================
# HELPERS
# ==================================================
def _extract_user_message(
    body,
):
    """
    Soporta:

    1. Chat normal:
       { "message": "texto" }

    2. Selección estructurada:
       {
           "message": "Apruebo seleccionados.",
           "action": "approve_selection",
           "selected_indexes": [0, 1, 2]
       }

    3. Salto estructurado:
       {
           "message": "Continuar sin reportes.",
           "action": "skip_selection",
           "selected_indexes": []
       }

    4. Formato messages:
       { "messages": [...] }

    5. Aplicación con metadata:
       { "metadata": [...] }
    """

    if not isinstance(body, dict):
        return None

    # ==================================================
    # ACCIONES ESTRUCTURADAS DE SELECCIÓN
    # ==================================================
    action = body.get("action")

    if action in {
        "approve_selection",
        "skip_selection",
    }:
        message = body.get(
            "message",
            "",
        )

        selected_indexes = body.get(
            "selected_indexes",
            [],
        )

        if not isinstance(selected_indexes, list):
            selected_indexes = []

        return {
            "message": (
                message.strip()
                if isinstance(message, str)
                else ""
            ),
            "action": action,
            "selected_indexes": selected_indexes,
        }

    # ==================================================
    # FORMATO DIRECTO NORMAL
    # ==================================================
    message = body.get("message")

    if isinstance(message, str):
        return message.strip()

    if isinstance(message, dict):
        return message

    # ==================================================
    # FORMATO MESSAGES
    # ==================================================
    messages = body.get("messages")

    if isinstance(messages, list) and messages:

        last_message = messages[-1]

        if isinstance(last_message, str):
            return last_message.strip()

        if isinstance(last_message, dict):

            content = last_message.get("content")

            if isinstance(content, str):
                return content.strip()

            if isinstance(content, dict):
                return content

    # ==================================================
    # FORMATO APLICACIÓN CON METADATA
    # ==================================================
    if isinstance(body.get("metadata"), list):
        return {
            "metadata": body.get("metadata")
        }

    return None