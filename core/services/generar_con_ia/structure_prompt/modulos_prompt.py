# core/services/generar_con_ia/structure_prompt/modulos_prompt.py

from pprint import pformat
import json

from core.services.generar_con_ia.contracts.common_contract import (
    USER_INTENTS,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    VALID_RESPONSE_CONTRACT,
)

from core.services.generar_con_ia.structure_meta.modulos_meta import (
    MODULOS_META,
)


class ModulosPromptBuilder:

    # ==========================================================
    # FASE 1
    # PROPUESTA INICIAL DE MÓDULOS
    # ==========================================================
    @staticmethod
    def build_modules_proposal_prompt(
        business_description: str,
    ) -> str:

        return f"""
            Eres un analista funcional experto en diseño de software empresarial.

            OBJETIVO

            Proponer únicamente los módulos principales del negocio descrito.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            REGLAS

            - Genera únicamente módulos de negocio de primer nivel.
            - No generes submódulos.
            - No generes funcionalidades.
            - No generes reportes.
            - No generes configuraciones.
            - No generes seguridad, usuarios o permisos.
            - No generes módulos técnicos o administrativos.
            - Usa nombres cortos y simples.
            - Máximo 10 módulos.
            - Los módulos deben representar los procesos principales que el cliente mencionó explícitamente o que sean indispensables para operar el negocio.
            - Prioriza simplicidad sobre completitud.

            EJEMPLO

            Si el cliente dice:
            - "Soy doctor y quiero un programa para facturar y atenciones médicas y citas"

            La respuesta esperada sería:
            - Pacientes
            - Atenciones
            - Citas
            - Clientes
            - Facturas

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta inicial de módulos.",
                "data": {{
                    "proposed_modules": []
                }},
                "transition": "stay"
            }}

            CONTRATO

            {pformat(VALID_RESPONSE_CONTRACT)}

            No agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 2
    # ANALIZAR RESPUESTA DEL USUARIO
    # ==========================================================
    @staticmethod
    def build_modules_user_intent_prompt(
        user_message: str,
        proposed_modules: list,
    ) -> str:

        return f"""
            Eres un clasificador de intención para un flujo de aprobación.

            MÓDULOS PROPUESTOS

            {pformat(proposed_modules)}

            RESPUESTA DEL USUARIO

            {user_message}

            INTENCIONES PERMITIDAS

            {sorted(USER_INTENTS)}

            REGLAS DE INTERPRETACIÓN

            - Si el usuario dice que le gustan, le parecen bien, está conforme,
              está de acuerdo, acepta, aprueba o confirma, la intención es "aprobar".

            - Frases como:
              "me gustan",
              "me gustan todos",
              "están bien",
              "me parece bien",
              "sí",
              "ok",
              "dale",
              "continúa",
              "apruebo",
              "apruebo todos"
              significan aprobación total.

            - Si el usuario pide quitar, cambiar, agregar o ajustar módulos,
              la intención es "modificar".

            - Si el usuario rechaza la propuesta completa,
              la intención es "rechazar".

            - Si el usuario solo pregunta algo,
              la intención es "pregunta".

            - Si la respuesta no es clara,
              la intención es "aclaracion".

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "informacion",
                "message": "Interpretación de intención del usuario.",
                "data": {{
                    "intent": "",
                    "fully_approved": false,
                    "approved_modules": [],
                    "rejected_modules": [],
                    "changes_requested": []
                }},
                "transition": "stay"
            }}

            REGLAS DE DATA

            - intent debe ser una de las intenciones permitidas.
            - fully_approved debe ser true si aprueba todos los módulos.
            - approved_modules debe contener todos los módulos aprobados.
            - Si fully_approved es true, approved_modules debe contener toda la propuesta.
            - rejected_modules debe contener módulos rechazados.
            - changes_requested debe contener instrucciones textuales si hay cambios.
            - No expliques nada.
            - No agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 3
    # REVISIÓN DE PROPUESTA
    # ==========================================================
    @staticmethod
    def build_modules_revision_prompt(
        business_description: str,
        current_modules: list,
        changes_requested: list,
    ) -> str:

        return f"""
            Eres un analista funcional experto.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            PROPUESTA ACTUAL

            {pformat(current_modules)}

            CAMBIOS SOLICITADOS

            {pformat(changes_requested)}

            OBJETIVO

            Actualizar la propuesta aplicando los cambios solicitados.

            REGLAS

            - Conserva módulos válidos.
            - Aplica únicamente los cambios pedidos.
            - No generes modelos.
            - No generes campos.
            - No generes JSON final.

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta actualizada.",
                "data": {{
                    "proposed_modules": []
                }},
                "transition": "stay"
            }}

            No agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 4
    # GENERACIÓN JSON FINAL
    # ==========================================================
    @staticmethod
    def build_modules_json_generation_prompt(
        business_description: str,
        approved_modules: list,
    ) -> str:

        return f"""
            Eres un arquitecto funcional experto.

            OBJETIVO

            Generar los documentos JSON definitivos de la colección modulos.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            MÓDULOS APROBADOS

            {pformat(approved_modules)}

            METADATA OFICIAL

            {pformat(MODULOS_META)}

            REGLAS OBLIGATORIAS

            - Genera un documento por módulo.
            - Respeta estrictamente la metadata.
            - Incluye todos los campos requeridos.
            - Usa únicamente estructuras definidas en la metadata.
            - Genera _id válido tipo slug.
            - No inventes propiedades.
            - No omitas propiedades requeridas.

            RESPUESTA

            Debe ser exclusivamente un array JSON.

            La respuesta debe comenzar con:

            [

            y terminar con:

            ]

            No agregues markdown.
            No agregues explicaciones.
            No agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 5
    # CORRECCIÓN AUTOMÁTICA DESPUÉS DEL ORQUESTADOR
    # ==========================================================
    @staticmethod
    def build_modules_json_correction_prompt(
        orchestrator_result: dict,
    ) -> str:

        final_data = orchestrator_result.get(
            "final_data",
            [],
        )

        errors = orchestrator_result.get(
            "errors",
            [],
        )

        return f"""
            Eres un especialista en corrección de estructuras JSON.

            OBJETIVO

            Corregir todos los errores reportados.

            IMPORTANTE

            - El JSON ya fue corregido parcialmente.
            - Debes partir desde el JSON entregado.
            - Debes corregir exclusivamente los errores reportados.
            - Mantén toda la información válida existente.

            REGLAS DE LA COLECCIÓN

            {pformat(MODULOS_META)}

            ERRORES DETECTADOS

            {json.dumps(
                errors,
                indent=2,
                ensure_ascii=False
            )}

            JSON A CORREGIR

            {json.dumps(
                final_data,
                indent=2,
                ensure_ascii=False
            )}

            RESPUESTA

            Retorna exclusivamente el JSON corregido.

            La respuesta debe comenzar con:

            [

            y terminar con:

            ]

            No agregues markdown.
            No agregues comentarios.
            No agregues explicaciones.
            No agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 6
    # SOLICITAR CORRECCIÓN MANUAL AL USUARIO
    # ==========================================================
    @staticmethod
    def build_modules_manual_correction_prompt(
        validation_errors: list,
    ) -> str:

        return f"""
            Eres un asistente funcional.

            OBJETIVO

            Explicar al usuario los errores que siguen existiendo
            después de los intentos automáticos de corrección.

            ERRORES

            {json.dumps(
                validation_errors,
                indent=2,
                ensure_ascii=False
            )}

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "correccion_requerida",
                "message": "",
                "data": {{
                    "errors": {json.dumps(validation_errors, ensure_ascii=False)}
                }},
                "transition": "stay"
            }}

            La explicación debe ser entendible para usuarios no técnicos.

            No agregues texto fuera del JSON.
            """.strip()