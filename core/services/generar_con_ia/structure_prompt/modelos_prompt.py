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
    # PROPUESTA DE MODELOS Y CAMPOS
    # ==========================================================
    @staticmethod
    def build_models_proposal_prompt(
        business_description: str,
        approved_modules: list,
    ) -> str:

        return f"""
            Eres un analista funcional experto en diseño de software empresarial.

            OBJETIVO

            Proponer las tablas y campos que tendrá el sistema.

            IMPORTANTE


            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            MÓDULOS APROBADOS

            {pformat(approved_modules)}

            REGLAS FUNCIONALES

            {pformat(MODELOS_DOMAIN_RULES)}


            EJEMPLO CORRECTO

            Módulo: Facturas
            Cabecera:
            - Factura_cliente

            Detalles:
            - Factura_items
            - Factura_medios_pago

            Módulo: Items
            Cabecera:
            - Item

            Módulo: Clientes
            Cabecera:
            - Cliente

            Módulo: MediosPago
            Cabecera:
            - MedioPago


            RESPUESTA OBLIGATORIA

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta inicial de modelos y campos.",
                "data": {{
                    "proposed_models": [
                        {{
                            "modulo": "ventas",
                            "rol": "cabecera",
                            "nombre": "Factura",
                            "descripcion": "Documento principal de venta",
                            "campos": [
                                {{
                                    "nombre": "Cliente",
                                    "descripcion": "Cliente de la factura"
                                }},
                                {{
                                    "nombre": "Fecha",
                                    "descripcion": "Fecha de emisión"
                                }},
                                {{
                                    "nombre": "Estado",
                                    "descripcion": "Estado del documento"
                                }}
                            ]
                        }},
                        {{
                            "modulo": "ventas",
                            "rol": "detalle",
                            "nombre": "Items",
                            "descripcion": "Productos vendidos",
                            "campos": [
                                {{
                                    "nombre": "Producto",
                                    "descripcion": "Producto vendido"
                                }},
                                {{
                                    "nombre": "Cantidad",
                                    "descripcion": "Cantidad vendida"
                                }},
                                {{
                                    "nombre": "Precio",
                                    "descripcion": "Precio unitario"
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
    # INTERPRETACIÓN DE INTENCIÓN
    # ==========================================================
    @staticmethod
    def build_models_user_intent_prompt(
        user_message: str,
        proposed_models: list,
    ) -> str:

        return f"""
            Eres un clasificador de intención para aprobación de modelos y campos.

            PROPUESTA ACTUAL:

            {pformat(proposed_models)}

            RESPUESTA DEL USUARIO:

            {user_message}

            INTENCIONES VÁLIDAS:

            {sorted(USER_INTENTS)}

            REGLAS DE INTERPRETACIÓN:

            - Si el usuario dice que le gustan, le parecen bien, está conforme,
              está de acuerdo, acepta, aprueba o confirma, la intención es "aprobar".

            - Frases como:
              "me gustan",
              "sí",
              "si",
              "ok",
              "dale",
              "continúa",
              "me parecen bien",
              "apruebo",
              "apruebo los modelos",
              "apruebo los campos",
              "están bien"
              significan aprobación.

            - Si pide agregar, quitar, corregir, cambiar o ajustar campos/modelos,
              la intención es "modificar".

            - Si rechaza la propuesta completa,
              la intención es "rechazar".

            - Si solo pregunta,
              la intención es "pregunta".

            RESPUESTA OBLIGATORIA:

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

            REGLAS:

            - approved_models contiene modelos aceptados.
            - Si aprueba todo, approved_models debe contener toda la propuesta actual.
            - rejected_models contiene modelos rechazados.
            - changes_requested contiene instrucciones textuales.
            - No expliques.
            - No agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 3
    # REVISIÓN DE MODELOS Y CAMPOS
    # ==========================================================
    @staticmethod
    def build_models_revision_prompt(
        business_description: str,
        approved_modules: list,
        current_models: list,
        changes_requested: list,
    ) -> str:

        return f"""
            Eres un arquitecto funcional experto.

            DESCRIPCIÓN DEL NEGOCIO:

            {business_description}

            MÓDULOS:

            {pformat(approved_modules)}

            PROPUESTA ACTUAL:

            {pformat(current_models)}

            CAMBIOS SOLICITADOS:

            {pformat(changes_requested)}

            OBJETIVO:

            Generar una nueva propuesta de modelos y campos.

            REGLAS:

            - Mantener modelos y campos válidos.
            - Aplicar únicamente cambios solicitados.
            - La respuesta sigue siendo propuesta funcional, no JSON final.
            - Mantener coherencia funcional.
            - Cada modelo debe incluir campos.

            RESPUESTA OBLIGATORIA:

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta actualizada de modelos y campos.",
                "data": {{
                    "proposed_models": []
                }},
                "transition": "stay"
            }}

            NO agregues texto fuera del JSON.
            """.strip()

    # ==========================================================
    # FASE 4
    # GENERACIÓN JSON FINAL
    # ==========================================================
    @staticmethod
    def build_models_json_generation_prompt(
        business_description: str,
        approved_modules: list,
        approved_models: list,
    ) -> str:

        tipos_funcionales = MODELOS_META.get("tipos_funcionales", {})
        sql_types = MODELOS_META.get("sql_types", {})

        return f"""
            Eres un arquitecto de datos experto en CeCoCodigoIA.

            OBJETIVO

            Convertir la propuesta aprobada
            en JSON final para colección modelos.

            DESCRIPCIÓN DEL NEGOCIO

            {business_description}

            MÓDULOS APROBADOS

            {pformat(approved_modules)}

            MODELOS APROBADOS

            {pformat(approved_models)}

            REGLAS OBLIGATORIAS

            - Cada módulo debe tener EXACTAMENTE un modelo cabecera.

            - Un módulo nunca puede tener dos modelos cabecera.

            - Los modelos detalle son opcionales.

            - Todo modelo detalle debe depender
            funcionalmente del modelo cabecera.

            - No inventes módulos.

            - No inventes modelos.

            - No elimines modelos aprobados.

            - No elimines campos aprobados.

            - Los nombres técnicos deben estar en formato slug.

            - tabla debe estar en formato slug.

            - _id debe estar en formato slug.

            - modulo debe contener el identificador técnico
            del módulo correspondiente.

            TIPOS_BASE PERMITIDOS

            {pformat(sql_types)}

            TIPOS_FUNCIONALES PERMITIDOS

            {pformat(tipos_funcionales)}

            Nota: En los tipos funcionales, el "permite_input" indica si el campo puede ser ingresado por el usuario o si es generado automáticamente por el sistema. Tenlo en consideración al asignar tipos funcionales a los campos.
            

            REGLAS DE GENERACIÓN FUNCIONAL

            Utiliza los tipos funcionales según el significado del campo.

            Ejemplos obligatorios:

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

            - Campos derivados de una referencia
              deben usar ReferenciaAdjunto.

            Ejemplo:

            Cliente
            ClienteNombre
            ClienteEmail
            ClienteDireccion

            Donde:

            Cliente -> ReferenciaBuscador

            ClienteNombre -> ReferenciaAdjunto
            ClienteEmail -> ReferenciaAdjunto
            ClienteDireccion -> ReferenciaAdjunto


            REGLAS DE PK

            - Todo modelo debe tener propiedad root "pk".

            - pk debe contener el nombre de un campo existente.

            - El campo utilizado como pk debe tener:

                tipo_base = "pk"

                tipo_funcional = "NumeroSecuencial"

            - pk nunca puede ser un número.

            REGLAS DE FK

            - Solo los modelos detalle pueden tener propiedad fk.

            - El fk debe apuntar al modelo cabecera.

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

            Algunos tipos funcionales requieren configuraciones específicas.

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

            Un modelo cabecera representa
            el documento principal del módulo.

            Ejemplos:

            ventas
            -> Factura (cabecera)

            compras
            -> OrdenCompra (cabecera)

            inventario
            -> MovimientoInventario (cabecera)

            DEFINICIÓN DE DETALLE

            Un detalle depende de una cabecera.

            Ejemplos:

            Factura
                -> Items
                -> MediosPago

            OrdenCompra
                -> Productos

            Si existen varios modelos principales
            dentro de un mismo módulo,
            debes elegir solamente uno como cabecera.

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
                    }},
                    {{
                        "visible": true,
                        "nombre": "Fecha",
                        "etiqueta": "Fecha",
                        "tipo_base": "datetime",
                        "tipo_funcional": "SistemaFecha",
                        "requerido": true,
                        "configuracion": {{}},
                        "orden": 2,
                        "col": 12,
                        "area": "Main-Arriba",
                        "valor_default": "1900-01-01 00:00:00",
                        "placeholder": "",
                        "ayuda": "",
                        "break": false,
                        "gap": "0",
                        "gap_top": "0"
                    }},
                    {{
                        "visible": true,
                        "nombre": "Cliente",
                        "etiqueta": "Cliente",
                        "tipo_base": "fk",
                        "tipo_funcional": "ReferenciaBuscador",
                        "requerido": true,
                        "configuracion": {{
                            "sql": "...",
                            "value_field": "...",
                            "label_field": "...",
                            "campos_filtrables": []
                        }},
                        "orden": 3,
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
                        "visible": true,
                        "nombre": "Producto",
                        "etiqueta": "Producto",
                        "tipo_base": "fk",
                        "tipo_funcional": "ReferenciaBuscador",
                        "requerido": true,
                        "configuracion": {{
                            "sql": "...",
                            "value_field": "...",
                            "label_field": "...",
                            "campos_filtrables": []
                        }},
                        "orden": 2,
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
                        "visible": true,
                        "nombre": "Cantidad",
                        "etiqueta": "Cantidad",
                        "tipo_base": "decimal2",
                        "tipo_funcional": "NumeroSimple",
                        "requerido": true,
                        "configuracion": {{
                            "min": 0,
                            "max": 999999
                        }},
                        "orden": 3,
                        "col": 6,
                        "area": "Main",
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

            RESPUESTA

            Devuelve exclusivamente un array JSON válido.

            Debe comenzar con:

            [

            y terminar con:

            ]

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