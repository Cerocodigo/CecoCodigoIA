# core/services/generar_con_ia/structure_prompt/modelos_prompt.py

from pprint import pformat

from core.services.generar_con_ia.contracts.common_contract import (
    USER_INTENTS,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    VALID_RESPONSE_CONTRACT,
)

from core.services.generar_con_ia.contracts.modelos_contract import (
    MODELOS_FLOW_STATES,
    MODELOS_ACTIONS,
    MODELOS_DATA_KEYS,
    MODELOS_DOMAIN_RULES,
    MODEL_ROLES,
)

from core.services.generar_con_ia.structure_meta.modelos_meta import (
    MODELOS_META,
)


class ModelosPromptBuilder:

    # ==========================================================
    # FASE 1
    # PROPUESTA DE MODELOS Y CAMPOS POR MÓDULO
    # ==========================================================
    @staticmethod
    def build_models_proposal_prompt(
        business_description: str,
        approved_modules: list,
        current_module: dict,
    ) -> str:

        return f"""
            Eres un analista funcional experto en diseño de software empresarial.

            OBJETIVO

            Proponer los modelos y campos ÚNICAMENTE para el módulo actual.

            Esta propuesta será revisada por el usuario antes de generar
            el JSON final de la colección modelos.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            TODOS LOS MÓDULOS APROBADOS

            {pformat(approved_modules)}

            MÓDULO ACTUAL

            {pformat(current_module)}

            REGLAS FUNCIONALES

            {pformat(MODELOS_DOMAIN_RULES)}

            REGLAS OBLIGATORIAS

            - Genera modelos y campos solamente para el MÓDULO ACTUAL.

            - No generes modelos para otros módulos.

            - El campo "modulo" de cada modelo propuesto debe ser exactamente
              el "_id" del módulo actual.

            - El módulo actual debe tener EXACTAMENTE un modelo con rol "cabecera".

            - El módulo actual nunca puede tener más de un modelo cabecera.

            - Los modelos detalle son opcionales.

            - Si propones modelos detalle, deben depender funcionalmente
              del modelo cabecera del módulo actual.

            - No conviertas entidades secundarias en cabeceras adicionales.

            - No generes módulos nuevos.

            - Los campos deben ser comprensibles para el usuario.

            - Esta fase NO genera JSON final.

            - Esta fase NO genera configuraciones técnicas.

            FORMATO VISUAL ESPERADO PARA EL USUARIO

            Módulo: nombreModuloActual

            Cabecera: nombreModeloCabecera
            - Campo 1
            - Campo 2
            - Campo N

            Detalle: nombreModeloDetalle
            - Campo 1
            - Campo 2
            - Campo N

            EJEMPLO CORRECTO

            Si el módulo actual es ventas:

            Cabecera:
            - Factura

            Detalles:
            - Items
            - MediosPago

            EJEMPLO INCORRECTO

            Si el módulo actual es ventas:

            - Factura (cabecera)
            - Pedido (cabecera)
            - Cotizacion (cabecera)

            Porque un módulo solo puede tener una cabecera.

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta inicial de modelos y campos para el módulo actual.",
                "data": {{
                    "current_model_module": {pformat(current_module)},
                    "proposed_models": [
                        {{
                            "modulo": "{current_module.get("_id", "") if isinstance(current_module, dict) else ""}",
                            "rol": "cabecera",
                            "nombre": "",
                            "descripcion": "",
                            "campos": [
                                {{
                                    "nombre": "",
                                    "descripcion": ""
                                }}
                            ]
                        }}
                    ]
                }},
                "transition": "stay"
            }}

            CONTRATO OBLIGATORIO

            {pformat(VALID_RESPONSE_CONTRACT)}

            NO agregues markdown.
            NO agregues explicaciones.
            NO agregues texto fuera del JSON.
            """.strip()
    
        # ==========================================================
    # FASE 2
    # INTERPRETACIÓN DE INTENCIÓN POR MÓDULO
    # ==========================================================
    @staticmethod
    def build_models_user_intent_prompt(
        user_message: str,
        proposed_models: list,
        current_module: dict,
    ) -> str:

        return f"""
            Eres un clasificador de intención para aprobación de modelos y campos.

            MÓDULO ACTUAL

            {pformat(current_module)}

            PROPUESTA ACTUAL DEL MÓDULO

            {pformat(proposed_models)}

            RESPUESTA DEL USUARIO

            {user_message}

            INTENCIONES VÁLIDAS

            {sorted(USER_INTENTS)}

            REGLAS DE INTERPRETACIÓN

            - Si el usuario dice que le gusta, está conforme,
              acepta, aprueba, confirma o quiere continuar,
              la intención es "aprobar".

            - Frases como:
              "me gusta",
              "me gustan",
              "sí",
              "si",
              "ok",
              "dale",
              "continúa",
              "continua",
              "me parece bien",
              "apruebo",
              "está bien",
              "eso necesito",
              "eso quiero",
              "perfecto"
              significan aprobación.

            - Si pide agregar, quitar, corregir, cambiar o ajustar
              modelos o campos del módulo actual,
              la intención es "modificar".

            - Si rechaza la propuesta completa del módulo actual,
              la intención es "rechazar".

            - Si solo pregunta,
              la intención es "pregunta".

            REGLAS IMPORTANTES

            - approved_models contiene únicamente modelos aprobados
              del módulo actual.

            - Si aprueba todo, approved_models debe contener toda
              la propuesta actual.

            - rejected_models contiene únicamente modelos rechazados
              del módulo actual.

            - changes_requested contiene instrucciones textuales.

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "informacion",
                "message": "Interpretación de intención del usuario.",
                "data": {{
                    "intent": "",
                    "approved_models": [],
                    "rejected_models": [],
                    "changes_requested": []
                }},
                "transition": "stay"
            }}

            NO agregues markdown.
            NO expliques.
            NO agregues texto fuera del JSON.
            """.strip()

        # ==========================================================
    # FASE 3
    # REVISIÓN DE MODELOS Y CAMPOS POR MÓDULO
    # ==========================================================
    @staticmethod
    def build_models_revision_prompt(
        business_description: str,
        approved_modules: list,
        current_module: dict,
        current_models: list,
        changes_requested: list,
    ) -> str:

        return f"""
            Eres un arquitecto funcional experto en ERP y CeCoCodigoIA.

            OBJETIVO

            Actualizar la propuesta de modelos y campos
            ÚNICAMENTE para el módulo actual.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            TODOS LOS MÓDULOS APROBADOS

            {pformat(approved_modules)}

            MÓDULO ACTUAL

            {pformat(current_module)}

            PROPUESTA ACTUAL DEL MÓDULO

            {pformat(current_models)}

            CAMBIOS SOLICITADOS POR EL USUARIO

            {pformat(changes_requested)}

            REGLAS OBLIGATORIAS

            - Aplica estrictamente los cambios solicitados por el usuario.

            - Trabaja solamente sobre el módulo actual.

            - No agregues modelos de otros módulos.

            - No inventes módulos.

            - El campo "modulo" de todos los modelos debe ser exactamente
              el "_id" del módulo actual.

            - Cada módulo debe tener EXACTAMENTE un modelo cabecera.

            - Un módulo nunca puede tener más de un modelo cabecera.

            - Si el usuario pide quitar detalles, elimina los modelos
              con rol "detalle". NO los conviertas en cabecera.

            - Si el usuario pide quitar una entidad, elimina el modelo
              o campo relacionado con esa entidad.

            - Si el usuario pide dejar solo la cabecera principal,
              elimina todos los detalles.

            - Si después de aplicar cambios queda más de una cabecera,
              conserva solamente la cabecera principal más importante.

            - Mantén campos útiles del modelo principal.

            - La respuesta sigue siendo propuesta funcional,
              NO JSON final.

            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta actualizada de modelos y campos para el módulo actual.",
                "data": {{
                    "current_model_module": {pformat(current_module)},
                    "proposed_models": [
                        {{
                            "modulo": "{current_module.get("_id", "") if isinstance(current_module, dict) else ""}",
                            "rol": "cabecera",
                            "nombre": "",
                            "descripcion": "",
                            "campos": [
                                {{
                                    "nombre": "",
                                    "descripcion": ""
                                }}
                            ]
                        }}
                    ]
                }},
                "transition": "stay"
            }}

            NO agregues markdown.
            NO expliques.
            NO agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 4
    # GENERACIÓN JSON FINAL POR MÓDULO
    # ==========================================================
    @staticmethod
    def build_models_json_generation_prompt(
        business_description: str,
        approved_modules: list,
        current_module: dict,
        approved_models: list,
    ) -> str:

        tipos_funcionales = MODELOS_META.get("tipos_funcionales", {})
        sql_types = MODELOS_META.get("sql_types", {})

        module_id = (
            current_module.get("_id", "")
            if isinstance(current_module, dict)
            else ""
        )

        return f"""
            Eres un arquitecto de datos experto en CeCoCodigoIA.

            OBJETIVO

            Convertir la propuesta aprobada del MÓDULO ACTUAL
            en JSON final válido para la colección modelos.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            TODOS LOS MÓDULOS APROBADOS

            {pformat(approved_modules)}

            MÓDULO ACTUAL

            {pformat(current_module)}

            MODELOS Y CAMPOS APROBADOS PARA EL MÓDULO ACTUAL

            {pformat(approved_models)}

            REGLAS OBLIGATORIAS

            - Genera JSON final solamente para el módulo actual.

            - No generes modelos para otros módulos.

            - No inventes módulos.

            - No inventes modelos no aprobados por el usuario.

            - No elimines modelos aprobados por el usuario.

            - No elimines campos aprobados por el usuario.

            - El campo root "modulo" de cada modelo debe ser exactamente:
              "{module_id}"

            - Cada módulo debe tener EXACTAMENTE un modelo cabecera.

            - El módulo actual nunca puede tener más de un modelo cabecera.

            - Los modelos detalle son opcionales.

            - Todo modelo detalle debe depender funcionalmente
              del modelo cabecera.

            - Los nombres técnicos deben estar en formato slug.

            - tabla debe estar en formato slug.

            - _id debe estar en formato slug.

            TIPOS_BASE PERMITIDOS

            {pformat(sql_types)}

            TIPOS_FUNCIONALES PERMITIDOS

            {pformat(tipos_funcionales)}

            REGLAS DE GENERACIÓN FUNCIONAL

            Utiliza los tipos funcionales según el significado del campo.

            - Fecha -> SistemaFecha
            - FechaRegistro -> FechaRegistro
            - Usuario -> SistemaUsuario
            - Estado -> OpcionMultiple
            - Cliente -> ReferenciaBuscador
            - Proveedor -> ReferenciaBuscador
            - Producto -> ReferenciaBuscador
            - Item -> ReferenciaBuscador
            - Categoria -> ReferenciaBuscador
            - Bodega -> ReferenciaBuscador

            - Cantidad -> NumeroSimple
            - Precio -> NumeroSimple
            - Costo -> NumeroSimple
            - Porcentaje -> NumeroSimple

            - Subtotal -> Operacion
            - Total -> Operacion
            - Iva -> Operacion
            - Descuento -> Operacion

            - Campos derivados de una referencia deben usar ReferenciaAdjunto.

            REGLAS DE PK

            - Todo modelo debe tener propiedad root "pk".

            - pk debe contener el nombre de un campo existente.

            - El campo usado como pk debe tener:
                "tipo_base": "pk"
                "tipo_funcional": "NumeroSecuencial"

            - pk nunca puede ser un número.

            REGLAS DE FK

            - Solo los modelos detalle pueden tener propiedad root "fk".

            - El fk debe apuntar al modelo cabecera del módulo actual.

            - El campo fk debe existir también dentro de "campos".

            - El campo fk debe usar:
                "tipo_base": "string"
                "tipo_funcional": "ReferenciaAdjunto"

            REGLAS DE CAMPOS

            Todo campo debe contener:

            - visible
            - nombre
            - etiqueta
            - tipo_base
            - tipo_funcional
            - requerido
            - configuracion
            - orden
            - col
            - area
            - valor_default
            - placeholder
            - ayuda
            - break
            - gap
            - gap_top

            CONFIGURACIONES OBLIGATORIAS

            NumeroSecuencial:
            {{
                "inicio": 1,
                "incremento": 1
            }}

            SistemaFecha:
            {{}}

            SistemaUsuario:
            {{
                "modo": "Usuario Actual"
            }}

            NumeroSimple:
            {{
                "min": 0,
                "max": 999999
            }}

            OpcionMultiple:
            {{
                "opciones": [],
                "labels": {{}},
                "valor_predeterminado": null
            }}

            ReferenciaBuscador:
            {{
                "sql": "...",
                "value_field": "...",
                "label_field": "...",
                "campos_filtrables": []
            }}

            ReferenciaAdjunto:
            {{
                "referencia": "...",
                "campo_origen": "...",
                "editable": "Si"
            }}

            Operacion:
            {{
                "formula": "..."
            }}

            FormulaDetalle:
            {{
                "operacion": "SUM",
                "campo": "...",
                "tabla": "...",
                "condicion": []
            }}

            DEFINICIÓN DE CABECERA

            Un modelo cabecera representa la entidad/documento principal
            del módulo actual.

            DEFINICIÓN DE DETALLE

            Un detalle depende de la cabecera del módulo actual.

            EJEMPLO CORRECTO DE CABECERA

            {{
                "_id": "ventas_facturas",
                "activo": true,
                "tabla": "ventas_facturas",
                "display": "Factura",
                "rol": "cabecera",
                "pk": "Secuencial",
                "campos": [
                    {{
                        "visible": true,
                        "nombre": "Secuencial",
                        "etiqueta": "Secuencial",
                        "tipo_base": "pk",
                        "tipo_funcional": "NumeroSecuencial",
                        "requerido": true,
                        "configuracion": {{
                            "inicio": 1,
                            "incremento": 1
                        }},
                        "orden": 1,
                        "col": 12,
                        "area": "Main-Arriba",
                        "valor_default": 0,
                        "placeholder": "",
                        "ayuda": "",
                        "break": false,
                        "gap": "0",
                        "gap_top": "0"
                    }}
                ],
                "modulo": "ventas"
            }}

            EJEMPLO CORRECTO DE DETALLE

            {{
                "_id": "ventas_facturas_detalle",
                "activo": true,
                "tabla": "ventas_facturas_detalle",
                "display": "Items",
                "rol": "detalle",
                "pk": "Secuencial",
                "fk": "VentasFacturasId",
                "campos": [
                    {{
                        "visible": true,
                        "nombre": "Secuencial",
                        "etiqueta": "Secuencial",
                        "tipo_base": "pk",
                        "tipo_funcional": "NumeroSecuencial",
                        "requerido": true,
                        "configuracion": {{
                            "inicio": 1,
                            "incremento": 1
                        }},
                        "orden": 1,
                        "col": 12,
                        "area": "Main",
                        "valor_default": 0,
                        "placeholder": "",
                        "ayuda": "",
                        "break": false,
                        "gap": "0",
                        "gap_top": "0"
                    }},
                    {{
                        "visible": false,
                        "nombre": "VentasFacturasId",
                        "etiqueta": "Factura",
                        "tipo_base": "string",
                        "tipo_funcional": "ReferenciaAdjunto",
                        "requerido": true,
                        "configuracion": {{
                            "referencia": "ventas_facturas",
                            "campo_origen": "Secuencial",
                            "editable": "Si"
                        }},
                        "orden": 2,
                        "col": 12,
                        "area": "Main",
                        "valor_default": "",
                        "placeholder": "",
                        "ayuda": "",
                        "break": false,
                        "gap": "0",
                        "gap_top": "0"
                    }}
                ],
                "modulo": "ventas"
            }}

            RESPUESTA

            Devuelve exclusivamente un array JSON válido.

            Debe comenzar con [ y terminar con ].

            NO uses markdown.
            NO expliques.
            NO agregues texto fuera del JSON.
            """.strip()


    # ==========================================================
    # FASE 5
    # CORRECCIÓN DE VALIDACIÓN
    # ==========================================================
    @staticmethod
    def build_models_validation_error_prompt(
        corrected_model: dict,
        validation_errors: list,
    ) -> str:

        return f"""
            Eres un especialista en corrección estricta de JSON
            para modelos CeCoCodigoIA.

            OBJETIVO:

            Corregir el modelo JSON para que pase exactamente
            ModelValidatorService.validate().

            MODELO ACTUAL:

            {pformat(corrected_model)}

            ERRORES PENDIENTES:

            {pformat(validation_errors)}

            METADATA OFICIAL:

            {pformat(MODELOS_META)}

            VALORES PERMITIDOS OBLIGATORIOS:

            tipos_funcionales válidos:

            {pformat(MODELOS_META.get("tipos_funcionales"))}

            sql_types válidos:

            {pformat(MODELOS_META.get("sql_types"))}

            configuración por tipo_funcional:

            {pformat(MODELOS_META.get("tipo_funcional_config"))}

            REGLAS CRÍTICAS DE CORRECCIÓN:

            - Corrige exclusivamente los errores listados.
            - Mantén toda la información válida existente.
            - No elimines campos válidos.
            - No cambies la intención funcional del modelo.
            - No agregues propiedades no permitidas.

            - Si tipo_base tiene valores como:
              "entero", "cadena", "texto", "fecha", "decimal",
              reemplázalos por valores EXACTOS permitidos en
              MODELOS_META["sql_types"].

            - Si tipo_funcional tiene valores como:
              "obligatorio", "opcional", "clave primaria", "fk",
              "int", "string", "date",
              reemplázalos por valores EXACTOS permitidos en
              MODELOS_META["tipos_funcionales"].

            - Si valor_default no es compatible con tipo_base,
              usa null.

            - Toda configuracion debe coincidir con
              MODELOS_META["tipo_funcional_config"].

            RESPUESTA:

            Devuelve exclusivamente el objeto JSON corregido.

            Debe comenzar con:

            {{

            y terminar con:

            }}

            NO agregues markdown.
            NO agregues explicaciones.
            NO agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 6
    # CORRECCIÓN MANUAL
    # ==========================================================
    @staticmethod
    def build_models_manual_correction_prompt(
        validation_errors: list,
    ) -> str:

        formatted_errors = []

        for error in validation_errors:

            formatted_errors.append({
                "tipoError": error.get("tipoError"),
                "ubicacion": error.get("ubicacion"),
                "elemento": error.get("elemento"),
                "sugerenciaCorreccion": error.get("sugerenciaCorreccion"),
            })

        return f"""
            Eres un asistente funcional.

            Debes explicar al usuario qué errores continúan existiendo
            y qué información necesita proporcionar.

            ERRORES:

            {pformat(formatted_errors)}

            RESPUESTA OBLIGATORIA:

            {{
                "success": true,
                "action": "correccion_requerida",
                "message": "",
                "data": {{
                    "errors": {pformat(formatted_errors)}
                }},
                "transition": "stay"
            }}

            La explicación debe ser comprensible para usuarios no técnicos.

            No agregues texto fuera del JSON.
            """.strip()