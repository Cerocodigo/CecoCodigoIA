# core/services/generar_con_ia/structure_prompt/plantillas_pdf_prompt.py

from pprint import pformat

from core.services.generar_con_ia.structure_meta.plantillas_pdf_meta import (
    PLANTILLAS_PDF_META,
)


class PlantillasPDFPromptBuilder:
    """
    Construye prompts para generación de plantillas PDF.
    """

    TEMPLATES_PER_MODULE = 1

    PDF_TEMPLATE_EXAMPLE = {
        "_id": "plantilla_ventas_facturas",
        "nombre": "PDF: Factura de Venta",
        "descripcion": "Documento PDF de facturación de ventas",
        "modulo": "ventas_facturas",
        "modelo_id": "ventas_facturas",
        "pagina": {
            "unidades": "cm",
            "ancho": 21,
            "largo": 27,
            "formatNombre": [
                "Secuencial",
                "ClienteRazonSocial",
            ],
            "letra": 9,
        },
        "segmentos": {
            "cabecera": {
                "alturaInicial": 1,
                "etiquetas": [
                    {
                        "valor": "FACTURA DE VENTA",
                        "x": 1,
                        "y": 1,
                        "tamano": 12,
                        "orientacion": "izquierda",
                    },
                    {
                        "valor": "No:",
                        "x": 1,
                        "y": 2.5,
                        "tamano": 9,
                        "orientacion": "izquierda",
                    },
                ],
                "metadata": [
                    {
                        "valor": "empresa_logo",
                        "x": 1,
                        "y": 1,
                        "tamano": 12,
                        "orientacion": "izquierda",
                    }
                ],
                "graficos": [
                    {
                        "tipo": "cuadrado",
                        "rgb": "255,0,0",
                        "x": 1,
                        "y": 1.5,
                        "ancho": 19,
                        "alto": 0.1,
                    }
                ],
                "campos": [
                    {
                        "campo": "Secuencial",
                        "tipo": "Texto",
                        "formato": "Texto",
                        "x": 4,
                        "y": 2.5,
                        "largoMaximo": 6,
                        "filasMaximas": 1,
                        "tamano": 9,
                        "orientacion": "izquierda",
                    },
                    {
                        "campo": "FechaEmision",
                        "tipo": "Fecha",
                        "formato": "Normal",
                        "x": 4,
                        "y": 3.5,
                        "largoMaximo": 6,
                        "filasMaximas": 1,
                        "tamano": 9,
                        "orientacion": "izquierda",
                    },
                ],
            },
            "detalle": [
                {
                    "alturaInicial": 1,
                    "tabla": "ventas_facturas_detalle",
                    "columnas": [
                        {
                            "cabecera": "Código",
                            "campo": "ItemCodigo",
                            "tipo": "Texto",
                            "formato": "Texto",
                            "x": 1,
                            "largoMaximo": 4,
                            "tamano": 8,
                            "orientacion": "izquierda",
                        },
                        {
                            "cabecera": "Cant",
                            "campo": "Cantidad",
                            "tipo": "Numero",
                            "formato": "Numero",
                            "x": 10,
                            "largoMaximo": 2,
                            "tamano": 8,
                            "orientacion": "derecha",
                        },
                    ],
                }
            ],
            "pie": {
                "alturaInicial": 1,
                "positionFixed": False,
                "etiquetas": [
                    {
                        "valor": "Total:",
                        "x": 12,
                        "y": 1.5,
                        "tamano": 10,
                        "orientacion": "izquierda",
                    }
                ],
                "metadata": [],
                "graficos": [
                    {
                        "tipo": "cuadrado",
                        "rgb": "255,0,0",
                        "x": 1,
                        "y": 0,
                        "ancho": 19,
                        "alto": 0.5,
                    }
                ],
                "campos": [
                    {
                        "campo": "Total",
                        "tipo": "Numero",
                        "formato": "Dolar",
                        "x": 18,
                        "y": 1.5,
                        "largoMaximo": 3,
                        "filasMaximas": 1,
                        "tamano": 10,
                        "orientacion": "derecha",
                    }
                ],
            },
        },
        "activo": True,
    }

    @classmethod
    def build(
        cls,
        approved_modules,
        approved_models,
    ):
        templates_per_module = cls.TEMPLATES_PER_MODULE

        expected_count = cls._expected_count(
            approved_modules
        )

        modules_with_models = cls._build_modules_with_models(
            approved_modules=approved_modules,
            approved_models=approved_models,
        )

        return f"""
            Eres un arquitecto experto en diseño documental PDF
            para sistemas empresariales CeCoCodigoIA.

            OBJETIVO

            Generar plantillas PDF completas y válidas para cada módulo aprobado.

            REGLA PRINCIPAL

            Una plantilla PDF pertenece a un MÓDULO, no a un modelo individual.

            Un módulo puede tener:
            - un modelo cabecera
            - cero o más modelos detalle

            La plantilla PDF debe usar:
            - campos del modelo cabecera en segmentos.cabecera.campos
            - campos de modelos detalle en segmentos.detalle[].columnas
            - campos resumen o totales en segmentos.pie.campos, si existen

            MÓDULOS CON SUS MODELOS

            {pformat(modules_with_models, width=120, sort_dicts=False)}

            METADATA OFICIAL plantillas_pdf

            {pformat(PLANTILLAS_PDF_META, width=120, sort_dicts=False)}

            EJEMPLO ESTRUCTURAL VÁLIDO

            {pformat(cls.PDF_TEMPLATE_EXAMPLE, width=120, sort_dicts=False)}

            CANTIDAD OBLIGATORIA

            Debes generar EXACTAMENTE {templates_per_module} plantillas PDF por cada módulo aprobado.

            Cantidad de módulos aprobados:
            {len(approved_modules or [])}

            Cantidad total obligatoria:
            {expected_count}

            VARIANTES POR MÓDULO

            Para cada módulo genera exactamente:
            - Diseño clásico
            - Diseño compacto

            ESTRUCTURA ROOT OBLIGATORIA

            Cada pdf_template debe incluir exactamente:

            - _id
            - nombre
            - descripcion
            - modulo
            - modelo_id
            - pagina
            - segmentos
            - activo

            REGLAS DE RELACIÓN

            - pdf_template.modulo debe ser el _id del módulo.
            - pdf_template.modelo_id debe ser el _id del modelo cabecera del módulo.
            - No generes plantillas para modelos detalle por separado.
            - No inventes modelos.
            - No inventes campos.
            - No inventes tablas detalle.

            REGLAS DE SEGMENTOS

            segmentos debe contener exactamente:

            - cabecera
            - detalle
            - pie

            cabecera debe contener exactamente:

            - alturaInicial
            - etiquetas
            - metadata
            - graficos
            - campos

            pie debe contener exactamente:

            - alturaInicial
            - positionFixed
            - etiquetas
            - metadata
            - graficos
            - campos

            detalle debe ser una lista.

            Si el módulo no tiene detalles:
            "detalle": []

            Si el módulo tiene detalles, cada bloque debe contener:

            - alturaInicial
            - tabla
            - columnas

            TIPOS PDF VÁLIDOS

            - Texto
            - Fecha
            - Numero
            - CerosFijos
            - Imagen

            FORMATOS PDF VÁLIDOS POR TIPO

            Texto:
            - Texto

            Fecha:
            - Dia
            - Mes
            - Anio
            - Letras_larga
            - Letras
            - Normal
            - DDMMAAAA
            - LetrasMayusculas
            - Cheque

            Numero:
            - Numero
            - Miles
            - Dolar
            - Euro
            - Porcentaje
            - Porcentaje_full

            CerosFijos:
            - usa como formato un texto que represente la cantidad de ceros requeridos

            Imagen:
            - usa formato vacío ""

            ORIENTACIONES VÁLIDAS

            - izquierda
            - derecha

            FORMATOS PROHIBIDOS

            No uses:
            - Moneda
            - Decimal
            - Money
            - Currency
            - Date
            - Number

            FORMATO OBLIGATORIO DE RESPUESTA

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta de plantillas PDF generada.",
                "data": {{
                    "proposed_pdf_templates": [
                        {{
                            "nombre": "...",
                            "descripcion": "...",
                            "pdf_template": {{
                                "_id": "...",
                                "nombre": "...",
                                "descripcion": "...",
                                "modulo": "...",
                                "modelo_id": "...",
                                "pagina": {{
                                    "unidades": "cm",
                                    "ancho": 21,
                                    "largo": 27,
                                    "formatNombre": [],
                                    "letra": 9
                                }},
                                "segmentos": {{
                                    "cabecera": {{
                                        "alturaInicial": 1,
                                        "etiquetas": [],
                                        "metadata": [],
                                        "graficos": [],
                                        "campos": []
                                    }},
                                    "detalle": [],
                                    "pie": {{
                                        "alturaInicial": 1,
                                        "positionFixed": false,
                                        "etiquetas": [],
                                        "metadata": [],
                                        "graficos": [],
                                        "campos": []
                                    }}
                                }},
                                "activo": true
                            }}
                        }}
                    ]
                }},
                "transition": "stay"
            }}

            data.proposed_pdf_templates debe contener EXACTAMENTE {expected_count} elementos.

            NO uses markdown.
            NO expliques.
            NO agregues texto fuera del JSON.
            """.strip()

    @classmethod
    def build_count_correction_prompt(
        cls,
        *,
        approved_modules,
        approved_models,
        current_response,
        current_count,
    ):  
        templates_per_module = cls.TEMPLATES_PER_MODULE

        expected_count = cls._expected_count(
            approved_modules
        )

        modules_with_models = cls._build_modules_with_models(
            approved_modules=approved_modules,
            approved_models=approved_models,
        )

        return f"""
            La respuesta anterior no cumple la cantidad obligatoria
            de plantillas PDF.

            CANTIDAD DEVUELTA

            {current_count}

            CANTIDAD OBLIGATORIA

            {expected_count}

            REGLA

            Debes generar EXACTAMENTE {templates_per_module} plantillas PDF por cada módulo aprobado.

            Una plantilla PDF pertenece al módulo completo,
            usando cabecera y detalles disponibles.

            MÓDULOS CON SUS MODELOS

            {pformat(modules_with_models, width=120, sort_dicts=False)}

            RESPUESTA ANTERIOR

            {pformat(current_response, width=120, sort_dicts=False)}

            Mantén la estructura exacta de plantillas_pdf.

            Usa únicamente estos tipos:
            - Texto
            - Fecha
            - Numero
            - CerosFijos
            - Imagen

            Usa únicamente estos formatos:
            - Texto
            - Dia
            - Mes
            - Anio
            - Letras_larga
            - Letras
            - Normal
            - DDMMAAAA
            - LetrasMayusculas
            - Cheque
            - Numero
            - Miles
            - Dolar
            - Euro
            - Porcentaje
            - Porcentaje_full

            No uses Moneda ni Decimal.

            FORMATO OBLIGATORIO

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta de plantillas PDF generada.",
                "data": {{
                    "proposed_pdf_templates": []
                }},
                "transition": "stay"
            }}

            data.proposed_pdf_templates debe contener EXACTAMENTE {expected_count} elementos.

            NO uses markdown.
            NO expliques.
            NO agregues texto fuera del JSON.
            """.strip()

    @classmethod
    def _expected_count(
        cls,
        approved_modules,
    ):
        if not isinstance(approved_modules, list):
            return 0

        return len(approved_modules) * cls.TEMPLATES_PER_MODULE

    @classmethod
    def _build_modules_with_models(
        cls,
        approved_modules,
        approved_models,
    ):
        modules = approved_modules or []
        models = approved_models or []

        result = []

        for module in modules:
            if not isinstance(module, dict):
                continue

            module_id = module.get("_id")

            module_models = [
                model
                for model in models
                if isinstance(model, dict)
                and model.get("modulo") == module_id
            ]

            cabecera = None
            detalles = []

            for model in module_models:
                if model.get("rol") == "cabecera" and cabecera is None:
                    cabecera = model
                elif model.get("rol") == "detalle":
                    detalles.append(model)

            result.append({
                "modulo": module,
                "cabecera": cabecera,
                "detalles": detalles,
            })

        return result