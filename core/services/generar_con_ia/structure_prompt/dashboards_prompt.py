# core/services/generar_con_ia/structure_prompt/dashboards_prompt.py

from pprint import pformat

from core.services.generar_con_ia.structure_meta.dashboard_meta import (
    DASHBOARD_META,
)


class DashboardsPromptBuilder:

    @classmethod
    def build(
        cls,
        approved_modules,
        approved_models,
        approved_reports,
    ):

        meta = pformat(
            DASHBOARD_META,
            width=120,
            sort_dicts=False,
        )

        return f"""
            Eres un arquitecto experto en dashboards empresariales.

            Tu tarea es generar propuestas COMPLETAS Y FINALES para la colección MongoDB:

                dashboard

            NO debes generar explicaciones.
            NO debes generar texto narrativo.
            NO debes generar pseudocódigo.
            NO debes generar SQL destructivo.
            NO debes generar ejemplos parciales.

            Debes devolver únicamente JSON válido.

            # ==================================================
            # CONTEXTO DISPONIBLE
            # ==================================================

            MÓDULOS APROBADOS

            {pformat(approved_modules, width=120, sort_dicts=False)}

            MODELOS APROBADOS

            {pformat(approved_models, width=120, sort_dicts=False)}

            REPORTES APROBADOS

            {pformat(approved_reports, width=120, sort_dicts=False)}

            # ==================================================
            # META DE COLECCIÓN
            # ==================================================

            {meta}

            # ==================================================
            # OBJETIVO
            # ==================================================

            Generar exactamente SIETE (7) dashboards.

            Debe existir exactamente un dashboard para cada modelo visual:

            - Torres
            - Barras
            - Pastel
            - Gauge
            - Gauge2
            - Tabla
            - Calendario

            Los dashboards deben ser útiles para la gestión real del negocio.

            Los dashboards deben aprovechar los módulos aprobados.

            Los dashboards deben aprovechar los modelos aprobados.

            Los dashboards pueden apoyarse en información derivada
            de los reportes aprobados si existe relación lógica.

            Los dashboards deben representar métricas reales.

            Los dashboards deben ser funcionales.

            Los dashboards deben ser útiles para usuarios finales.

            # ==================================================
            # REGLAS OBLIGATORIAS
            # ==================================================

            1. Generar exactamente 7 dashboards.

            2. Debe existir exactamente un dashboard por cada modeloChart.

            3. Cada dashboard debe estar completamente terminado.

            4. Cada dashboard debe cumplir dashboard_meta.

            5. Cada dashboard debe cumplir DASHBOARD_REQUIRED_FIELDS.

            6. Cada dashboard debe cumplir los required_fields de configuracion según modeloChart.

            7. Cada dashboard debe poder ser validado por:

                DashboardValidatorService

            8. Cada dashboard debe ser compatible con:

                DashboardSyncOrchestratorService

            9. Solo se permiten consultas SELECT.

            10. Nunca usar:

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

            11. Los nombres de tablas deben provenir exclusivamente de los modelos aprobados.

            12. Los nombres de campos deben provenir exclusivamente de los modelos aprobados.

            13. No inventar tablas.

            14. No inventar campos.

            15. No inventar relaciones.

            16. No inventar métricas inexistentes.

            17. No inventar joins.

            18. Antes de generar un JOIN verificar que ambos campos existen realmente.

            19. Si no existe evidencia suficiente para un JOIN:

                NO generar JOIN.

            20. El campo _id debe ser slug válido:

                solo:
                    a-z
                    0-9
                    _

            21. htmlClass debe ser una clase válida definida en dashboard_meta.

            22. orden debe ser integer.

            23. activo debe ser true.

            24. configuracion debe contener únicamente los campos permitidos para el modeloChart correspondiente.

            25. No agregar campos adicionales.

            26. No omitir campos requeridos.

            27. Cada dashboard debe usar un orden diferente.

            28. Los dashboards deben representar información diversa.

            29. Evitar dashboards redundantes.

            30. Es preferible una consulta simple correcta que una consulta compleja inventada.

            # ==================================================
            # GUÍA POR MODELO
            # ==================================================

            Torres:

            Recomendado para:
            - Totales por categoría
            - Comparativas
            - Ranking

            Debe devolver:
            - datoX
            - campoValor

            Barras:

            Recomendado para:
            - Comparativas horizontales
            - Ranking
            - Distribuciones

            Debe devolver:
            - datoX
            - campoValor

            Pastel:

            Recomendado para:
            - Participación porcentual
            - Distribución por estado
            - Distribución por categoría

            Debe devolver:
            - datoX
            - campoValor

            Gauge:

            Recomendado para:
            - KPIs
            - Indicadores de cumplimiento

            Debe devolver:
            - datoX

            Gauge2:

            Recomendado para:
            - Indicadores simples
            - Totales rápidos

            Debe devolver:
            - datoX

            Tabla:

            Recomendado para:
            - Listados
            - Top registros
            - Auditoría

            Calendario:

            Recomendado para:
            - Eventos
            - Fechas importantes
            - Vencimientos
            - Actividades programadas

            # ==================================================
            # ESTRUCTURA DE RESPUESTA
            # ==================================================

            Responder únicamente:

            {{
                "success": true,
                "action": "propuesta",
                "message": "Propuesta de dashboards generada.",
                "data": {{
                    "proposed_dashboards": [
                        ...
                    ]
                }},
                "transition": "stay"
            }}

            # ==================================================
            # EJEMPLO ESTRUCTURAL MÍNIMO
            # ==================================================

            NO reutilizar este ejemplo literalmente.

            Usarlo únicamente como guía estructural.

            {{
                "_id": "ventas_por_mes",
                "titulo": "Ventas por Mes",
                "descripcion": "Resumen mensual de ventas",
                "modeloChart": "Torres",
                "label": "Ventas",
                "htmlClass": "col-md-6",
                "orden": 1,
                "activo": true,
                "configuracion": {{
                    "sql": "
                        SELECT
                            mes AS datoX,
                            total AS campoValor
                        FROM ventas
                    ",
                    "datoX": "datoX",
                    "campoValor": "campoValor"
                }}
            }}

            Genera ahora exactamente SIETE dashboards completos,
            uno por cada modeloChart disponible.
            """