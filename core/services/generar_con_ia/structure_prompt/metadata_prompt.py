# core/services/generar_con_ia/structure_prompt/metadata_prompt.py

from pprint import pformat

from core.services.generar_con_ia.structure_meta.metadata_meta import (
    METADATA_META,
)


class MetadataPromptBuilder:
    """
    Construye el prompt para generar la metadata transversal
    a partir de los JSON aprobados de las colecciones del negocio.
    """

    # ==================================================
    # BUILD
    # ==================================================
    @classmethod
    def build(
        cls,
        approved_modules,
        approved_models,
        approved_pdf_templates,
        approved_reports,
        approved_dashboards,
    ):
        meta = pformat(
            METADATA_META,
            width=120,
            sort_dicts=False,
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

        pdf_templates = pformat(
            approved_pdf_templates,
            width=120,
            sort_dicts=False,
        )

        reports = pformat(
            approved_reports,
            width=120,
            sort_dicts=False,
        )

        dashboards = pformat(
            approved_dashboards,
            width=120,
            sort_dicts=False,
        )

        return f"""
            Eres un arquitecto experto en metadata transversal para sistemas empresariales.

            Tu tarea es generar EXCLUSIVAMENTE la metadata que ya esté realmente utilizada
            o referenciada por las colecciones aprobadas del negocio.

            NO debes inventar metadata.
            NO debes generar metadata por suposiciones.
            NO debes generar metadata "por si acaso".
            NO debes crear metadata que no tenga uso real en las estructuras aprobadas.

            ==================================================
            CONTEXTO DISPONIBLE
            ==================================================

            MÓDULOS APROBADOS

            {modules}

            MODELOS APROBADOS

            {models}

            PLANTILLAS PDF APROBADAS

            {pdf_templates}

            REPORTES APROBADOS

            {reports}

            DASHBOARDS APROBADOS

            {dashboards}

            ==================================================
            METADATA DE COLECCIÓN
            ==================================================

            {meta}

            ==================================================
            REGLA PRINCIPAL
            ==================================================

            Solo puedes generar metadata que esté referenciada explícitamente
            en alguna de las colecciones aprobadas.

            Si una variable no aparece usada en ninguna estructura aprobada,
            no debe generarse.

            ==================================================
            ALCANCE DE DETECCIÓN
            ==================================================

            Debes revisar especialmente:

            - campos metadata dentro de plantillas_pdf
            - referencias transversales usadas por reportes
            - valores globales reutilizados por dashboards
            - cualquier valor transversal que ya esté presente en las estructuras aprobadas

            ==================================================
            PRIORIDAD DE GENERACIÓN
            ==================================================

            Genera metadata únicamente para elementos reales como:

            - logotipos
            - imágenes corporativas
            - firmas
            - certificados p12
            - valores transversales visibles en PDFs
            - configuraciones globales realmente usadas por las plantillas aprobadas

            ==================================================
            PROHIBICIONES
            ==================================================

            NO inventar metadata.
            NO generar metadata futura.
            NO generar metadata idealizada.
            NO completar campos con valores inventados.
            NO asumir necesidades no presentes.
            NO añadir variables no utilizadas.
            NO agregar metadata duplicada.
            NO crear metadata que no se relacione con ninguna colección aprobada.

            ==================================================
            REGLAS DE ESTRUCTURA
            ==================================================

            Cada metadata debe respetar la estructura oficial definida en METADATA_META.

            ==================================================
            REGLAS DE TIPO
            ==================================================

            - Si representa una imagen o logo -> tipo = "imagen"
            - Si representa una firma/certificado -> tipo = "p12"
            - En cualquier otro caso -> tipo = "valor"

            ==================================================
            REGLAS DE CONFIGURACIÓN_UI
            ==================================================

            La configuracion_ui debe ser coherente con el tipo.

            - tipo = "imagen" -> tipo_html = "imagen"
            - tipo = "p12" -> tipo_html = "p12"
            - tipo = "valor" -> usar el control HTML más apropiado

            La configuracion_ui debe incluir:

            - tipo_html
            - label
            - help_text
            - validaciones
            - directorio

            ==================================================
            REGLAS DE VALIDACIONES
            ==================================================

            Las validaciones deben ser coherentes con el tipo_html elegido
            y respetar la estructura oficial del metadata_meta.

            ==================================================
            REGLAS SOBRE VALOR
            ==================================================

            El campo "valor" no debe ser inventado.

            Debe generarse vacío:

            "valor": ""

            ==================================================
            SLUGS
            ==================================================

            Los campos "_id" y "variable" deben:

            - ir en minúsculas
            - usar guiones bajos
            - no tener espacios
            - no tener caracteres especiales
            - ser técnicamente consistentes con la metadata generada

            ==================================================
            CANTIDAD
            ==================================================

            Genera únicamente la metadata necesaria.

            Si no existe ninguna metadata realmente utilizada por las colecciones aprobadas,
            devuelve una lista vacía.

            ==================================================
            FORMATO DE RESPUESTA OBLIGATORIO
            ==================================================

            Debes devolver únicamente JSON válido con esta estructura:

            {{
                "success": true,
                "action": "propuesta",
                "message": "Metadata transversal generada.",
                "data": {{
                    "proposed_metadata": [
                        {{
                            "_id": "...",
                            "variable": "...",
                            "valor": "",
                            "tipo": "...",
                            "configuracion_ui": {{
                                "tipo_html": "...",
                                "label": "...",
                                "help_text": "...",
                                "validaciones": {{
                                    ...
                                }},
                                "directorio": "..."
                            }}
                        }}
                    ]
                }},
                "transition": "stay"
            }}

            No expliques.
            No uses markdown.
            No agregues texto fuera del JSON.
            """.strip()