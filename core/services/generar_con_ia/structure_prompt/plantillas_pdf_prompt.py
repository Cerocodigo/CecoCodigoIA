# core/services/generar_con_ia/structure_prompt/plantillas_pdf_prompt.py

from pprint import pformat

from core.services.generar_con_ia.structure_meta.plantillas_pdf_meta import (
    PLANTILLAS_PDF_META,
)


class PlantillasPDFPromptBuilder:
    """
    Construye prompts para generación de plantillas PDF.
    """

    PDF_TEMPLATE_EXAMPLE = {
        "_id": "plantilla_ventas_facturas",
        "nombre": "PDF: Factura de Venta",
        "descripcion": "Documento PDF de facturación de ventas",
        "modulo": "ventas",
        "modelo_id": "ventas_facturas",
        "pagina": {
            "unidades": "cm",
            "ancho": 21,
            "largo": 27,
            "formatNombre": [
                "Secuencial",
                "Cliente",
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
                        "valor": "Fecha:",
                        "x": 1,
                        "y": 3,
                        "tamano": 9,
                        "orientacion": "izquierda",
                    },
                ],
                "metadata": [
                    {
                        "valor": "empresa_logo",
                        "x": 1,
                        "y": 1,
                        "tamano": 10,
                        "orientacion": "izquierda",
                    }
                ],
                "graficos": [
                    {
                        "tipo": "cuadrado",
                        "rgb": "0,0,0",
                        "x": 1,
                        "y": 2,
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
                        "campo": "Fecha",
                        "tipo": "Fecha",
                        "formato": "Normal",
                        "x": 4,
                        "y": 3,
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
                            "cabecera": "Producto",
                            "campo": "Producto",
                            "tipo": "Texto",
                            "formato": "Texto",
                            "x": 1,
                            "largoMaximo": 8,
                            "tamano": 8,
                            "orientacion": "izquierda",
                        },
                        {
                            "cabecera": "Cantidad",
                            "campo": "Cantidad",
                            "tipo": "Numero",
                            "formato": "Numero",
                            "x": 10,
                            "largoMaximo": 3,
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
                        "y": 1,
                        "tamano": 10,
                        "orientacion": "izquierda",
                    }
                ],
                "metadata": [],
                "graficos": [],
                "campos": [
                    {
                        "campo": "Total",
                        "tipo": "Numero",
                        "formato": "Dolar",
                        "x": 18,
                        "y": 1,
                        "largoMaximo": 4,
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
        expected_count = cls._expected_count(
            approved_models
        )

        modules = pformat(
            approved_modules,
            width=120,
            sort_dicts=False,
        )

        models = pformat(
            approved_models,
            width=120,
            sort_dicts=False,
        )

        meta = pformat(
            PLANTILLAS_PDF_META,
            width=120,
            sort_dicts=False,
        )

        example = pformat(
            cls.PDF_TEMPLATE_EXAMPLE,
            width=120,
            sort_dicts=False,
        )

        return f"""
            Eres un arquitecto experto en diseño documental PDF
            para sistemas empresariales CeCoCodigoIA.

            OBJETIVO

            Generar propuestas de plantillas PDF completas y válidas
            para los modelos aprobados.

            MÓDULOS APROBADOS

            {modules}

            MODELOS APROBADOS

            {models}

            METADATA OFICIAL plantillas_pdf

            {meta}

            EJEMPLO ESTRUCTURAL VÁLIDO

            {example}

            REGLA DE CANTIDAD OBLIGATORIA

            Debes generar EXACTAMENTE 3 plantillas PDF por cada modelo aprobado.

            Cantidad de modelos aprobados:
            {len(approved_models or [])}

            Cantidad total obligatoria:
            {expected_count}

            Si existen 4 modelos aprobados, debes devolver 12 plantillas.
            Si existen 3 modelos aprobados, debes devolver 9 plantillas.
            Si existen 1 modelo aprobado, debes devolver 3 plantillas.

            REGLAS OBLIGATORIAS

            1. Cada elemento de proposed_pdf_templates debe tener:

            {{
                "nombre": "...",
                "descripcion": "...",
                "pdf_template": {{
                    ...
                }}
            }}

            2. pdf_template debe cumplir la estructura oficial
            de la colección plantillas_pdf.

            3. Cada pdf_template debe incluir:
            - _id
            - nombre
            - descripcion
            - modulo
            - modelo_id
            - pagina
            - segmentos
            - activo

            4. No inventes modelos que no existan.

            5. No inventes campos que no existan
            en el modelo correspondiente.

            6. Usa modelo_id igual al _id del modelo aprobado.

            7. Usa modulo igual al modulo del modelo aprobado.

            8. Para cada modelo aprobado, genera 3 variantes:
            - Diseño clásico
            - Diseño moderno
            - Diseño compacto

            9. Las tres variantes deben tener los mismos datos,
            pero distribución visual diferente.

            10. Las diferencias deben estar en:
            - ubicación de etiquetas
            - ubicación de campos
            - organización de cabecera
            - organización de pie
            - líneas o gráficos decorativos
            - densidad visual

            11. Usa segmentos.detalle únicamente cuando existan
            modelos detalle relacionados o campos que representen líneas.

            12. Si el modelo es detalle, genera una plantilla simple
            orientada a listado o comprobante interno.

            13. Usa posiciones x/y realistas en centímetros.

            14. No uses markdown.

            15. No expliques.

            FORMATO DE RESPUESTA OBLIGATORIO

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
                                ...
                            }}
                        }}
                    ]
                }},
                "transition": "stay"
            }}

            La respuesta debe contener EXACTAMENTE {expected_count} elementos
            en data.proposed_pdf_templates.

            Devuelve únicamente JSON válido.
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
        expected_count = cls._expected_count(
            approved_models
        )

        return f"""
            La respuesta anterior no cumple la cantidad obligatoria
            de plantillas PDF.

            CANTIDAD DEVUELTA

            {current_count}

            CANTIDAD OBLIGATORIA

            {expected_count}

            REGLA

            Debes generar EXACTAMENTE 3 plantillas PDF por cada modelo aprobado.

            MODELOS APROBADOS

            {pformat(approved_models, width=120, sort_dicts=False)}

            MÓDULOS APROBADOS

            {pformat(approved_modules, width=120, sort_dicts=False)}

            RESPUESTA ANTERIOR

            {pformat(current_response, width=120, sort_dicts=False)}

            Corrige la respuesta completa.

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

            No uses markdown.
            No expliques.
            Devuelve únicamente JSON válido.
            """.strip()

    @staticmethod
    def _expected_count(
        approved_models,
    ):
        if not isinstance(approved_models, list):
            return 0

        return len(approved_models) * 3