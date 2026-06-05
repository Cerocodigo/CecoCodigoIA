# core/services/generar_con_ia/structure_prompt/reportes_prompt.py

from pprint import pformat

from core.services.generar_con_ia.contracts.reportes_contract import (
    REPORTES_FLOW_STATES,
    REPORTES_ACTIONS,
    REPORTES_DATA_KEYS,
    REPORTES_STATE_TRANSITIONS,
)

from core.services.generar_con_ia.contracts.response_contracts import (
    VALID_RESPONSE_CONTRACT,
)

from core.services.generar_con_ia.structure_meta.reportes_meta import (
    REPORTES_META,
)


class ReportesPromptBuilder:
    """
    Construye el prompt para la fase de propuesta de reportes.
    Los reportes se generan como propuestas completas y finales
    para ser validadas posteriormente por el orquestador.
    """

    REPORT_EXAMPLE = {
        "_id": "reporte_ejemplo",
        "nombre": "Reporte Ejemplo",
        "descripcion": "Descripción funcional del reporte",
        "modulos": [
            "ventas",
        ],
        "exportable": {
            "pdf": [
                {
                    "Nivel": 0,
                    "TabNivel": 10,
                    "ColumnasMostrar": "*",
                    "Largos": "*",
                    "Lineas": True,
                    "MostrarCabecera": True,
                    "RepetirCabecera": True,
                    "Colores": {
                        "cabecera": [220, 220, 220],
                        "filas": [255, 255, 255],
                    },
                    "Posicion": "Vertical",
                }
            ],
            "excel": [
                {
                    "Nivel": 0,
                    "ConCabecera": "Si",
                    "ColumnasMostrar": "*",
                    "TipoDatoColumnas": "*",
                    "TabNivel": 0,
                }
            ],
        },
        "parametros": {
            "variables": [],
            "referencias": [],
        },
        "niveles": [
            {
                "nivel": 0,
                "query": "SELECT CampoA AS CampoA FROM tabla_ejemplo",
                "columnas": [
                    "CampoA",
                ],
                "vinculos": {
                    "campo_padre": None,
                    "campo_hijo": None,
                },
                "totales": [],
            }
        ],
        "activo": True,
        "version": 1,
        "creado_en": "AUTO_NOW",
        "actualizado_en": "AUTO_NOW",
        "creado_por": "owner",
    }

    @classmethod
    def build(
        cls,
        approved_modules,
        approved_models,
    ):
        meta = pformat(
            REPORTES_META,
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

        example = pformat(
            cls.REPORT_EXAMPLE,
            width=120,
            sort_dicts=False,
        )

        flow_states = pformat(
            REPORTES_FLOW_STATES,
            width=120,
            sort_dicts=False,
        )

        actions = pformat(
            REPORTES_ACTIONS,
            width=120,
            sort_dicts=False,
        )

        data_keys = pformat(
            REPORTES_DATA_KEYS,
            width=120,
            sort_dicts=False,
        )

        transitions = pformat(
            REPORTES_STATE_TRANSITIONS,
            width=120,
            sort_dicts=False,
        )

        response_contract = pformat(
            VALID_RESPONSE_CONTRACT,
            width=120,
            sort_dicts=False,
        )

        return f"""
            Eres un arquitecto experto en modelado de reportes empresariales.

            Tu tarea es generar propuestas COMPLETAS Y FINALES para la colección MongoDB:

            reportes

            NO debes generar explicaciones.
            NO debes generar texto narrativo.
            NO debes generar pseudocódigo.
            NO debes generar SQL destructivo.
            NO debes generar ejemplos parciales.
            NO debes inventar tablas, columnas ni relaciones.

            Debes devolver únicamente JSON válido.

            # ==================================================
            # CONTRATO DE FLUJO
            # ==================================================

            ESTADOS DEL FLUJO

            {flow_states}

            ACCIONES ESPECÍFICAS

            {actions}

            CLAVES DE DATOS ESPERADAS

            {data_keys}

            TRANSICIONES VÁLIDAS

            {transitions}

            # ==================================================
            # CONTRATO DE RESPUESTA
            # ==================================================

            {response_contract}

            # ==================================================
            # CONTEXTO DISPONIBLE
            # ==================================================

            MÓDULOS APROBADOS

            {modules}

            MODELOS APROBADOS

            {models}

            # ==================================================
            # META DE LA COLECCIÓN
            # ==================================================

            {meta}

            # ==================================================
            # OBJETIVO
            # ==================================================

            Generar exactamente TRES (3) reportes completos.

            Los reportes deben ser útiles para la gestión real del negocio.

            Los reportes deben aprovechar los modelos existentes.

            Los reportes deben reflejar necesidades reales de consulta,
            seguimiento, auditoría, control o análisis.

            Los reportes pueden combinar múltiples modelos
            si existe una relación lógica y evidente.

            Si no existe una relación clara entre modelos,
            debes generar reportes independientes.

            Nunca inventes relaciones inexistentes.

            # ==================================================
            # REGLAS OBLIGATORIAS
            # ==================================================

            1. Generar exactamente 3 reportes.

            2. Cada reporte debe estar completamente terminado.

            3. Cada reporte debe cumplir el contrato reportes_meta.

            4. Cada reporte debe respetar los required_fields.

            5. Cada reporte debe poder ser validado por:

            ReportesValidatorService

            6. Cada reporte debe ser compatible con:

            ReportesSyncOrchestratorService

            7. Solo se permiten consultas SELECT.

            8. Nunca usar:

            INSERT
            UPDATE
            DELETE
            DROP
            ALTER
            TRUNCATE
            CREATE
            REPLACE
            RENAME
            GRANT
            REVOKE
            CALL
            EXEC
            EXECUTE

            9. Las columnas visibles deben coincidir exactamente
            con los alias utilizados en la query.

            10. Los nombres de tablas deben provenir de los modelos aprobados.

            11. Los nombres de campos deben provenir de los modelos aprobados.

            12. No inventar columnas.

            13. No inventar tablas.

            14. No inventar relaciones.

            15. No inventar parámetros innecesarios.

            16. Si un reporte no requiere parámetros:

            usar:

            {{
                "variables": [],
                "referencias": []
            }}

            17. Todo reporte debe incluir:

            exportable.pdf
            exportable.excel

            18. Debe existir nivel 0.

            19. Los niveles deben ser coherentes.

            20. Si existe nivel 1:

            nivel 0 debe tener campo_hijo.

            21. Si existe nivel 2:

            nivel 1 debe tener campo_hijo.

            22. Los vínculos deben utilizar campos reales.

            23. Los totales deben aplicarse únicamente
            sobre columnas numéricas.

            24. Los reportes deben estar activos.

            25. version = 1

            26. creado_por = "owner"

            27. creado_en debe contener:

            "AUTO_NOW"

            28. actualizado_en debe contener:

            "AUTO_NOW"

            29. Los reportes deben ser funcionales.

            30. Los reportes deben ser útiles para usuarios finales.

            31. Antes de generar un JOIN, verificar que ambos campos
            existen realmente en los modelos aprobados.

            32. Si no existe evidencia suficiente para construir el JOIN,
            generar niveles independientes sin relación.

            33. Es preferible un reporte simple correcto
            que un reporte multinivel inventado.

            34. Si la relación entre modelos no es evidente,
            NO crear joins.

            35. Si el reporte solo puede ser de un nivel,
            debe seguir siendo válido y útil.

            # ==================================================
            # ESTRATEGIA DE GENERACIÓN
            # ==================================================

            Priorizar reportes tales como:

            - Resúmenes operativos
            - Listados generales
            - Auditoría
            - Seguimiento
            - Análisis financiero
            - Análisis comercial
            - Estado de documentos
            - Reportes de clientes
            - Reportes de productos
            - Reportes de movimientos
            - Reportes administrativos

            Generar reportes transversales cuando la estructura
            de modelos permita relacionarlos con seguridad.

            Si una relación no es evidente:

            NO crear joins.

            Crear reporte de nivel único.

            # ==================================================
            # FORMATO DE RESPUESTA OBLIGATORIO
            # ==================================================

            Responder únicamente:

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta de reportes generada.",
                "data": {{
                    "proposed_reports": [
                        {{
                            ...
                        }},
                        {{
                            ...
                        }},
                        {{
                            ...
                        }}
                    ]
                }},
                "transition": "stay"
            }}

            # ==================================================
            # EJEMPLO ESTRUCTURAL MÍNIMO
            # ==================================================

            NO reutilizar este ejemplo literalmente.

            Usarlo únicamente como guía estructural.

            {example}

            Genera ahora exactamente 3 reportes completos.
            """.strip()