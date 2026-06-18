from django.urls import path

from core.views.onboarding.select_company import select_company_view
from core.views.onboarding.create_company import create_company_view
from core.views.onboarding.join_company import join_company
from core.views.onboarding.set_active_company import set_active_company_view

from core.views.dashboard import dashboard_view
from core.views.company_join_requests import (approve_join_request,reject_join_request)
from core.views.modules.create_module_view import (create_module_view)
from core.views.modules.module_main_view import (module_main_view)
from core.views.modules.module_view_reg_view import (module_view_reg_view, module_delete_reg_view)
from core.views.modules.module_edit_ia import (module_edit_ia_main, module_edit_ia_requerimientos)

from core.views.modules.module_new_reg_view import (module_new_reg_view, calculosReferenciaBuscador, calculosNumeroSecuencial, calculosQueryBaseDatos, validarRucSri)
from core.views.modules.archivos_view import (subir_archivo)

from core.views.modules.sync_module_schema_view import (sync_module_schema_view,)

from core.views.reports.reports_main_view import reports_main_view

from core.views.reports.create_report_view import create_report_view
from core.views.reports.execute_report_view import execute_report_view

from core.views.dashboards.dashboard_charts_view import dashboards_charts_view

from core.views.dashboards.plantillas_modelos_prehechos_view import listar_modelos_prehechos_view

from core.views.dashboards.iniciar_ia_view import iniciar_ia_view

from core.views.plantillas_prehecho.main_plantilla_prehecho_view import (main_plantilla_prehecho_view)
from core.views.plantillas_prehecho.obtener_analisis_plantilla_view import (obtener_analisis_plantilla_view)
from core.views.plantillas_prehecho.aplicar_plantilla_prehecho_view import (aplicar_plantilla_prehecho_view)
from core.views.plantillas_prehecho.obtener_metadata_plantilla_view import (obtener_metadata_plantilla_view)

from core.views.generar_con_ia.chat_api_view import chat_api_view


app_name = "core"

urlpatterns = [
    # Gestión de empresa (Onboarding)
    path("select-company/", select_company_view, name="select_company"),
    path("create-company/", create_company_view, name="create_company"),
    path("join/<str:token>/", join_company, name="join_company"),
    path("set-company/<int:company_id>/",set_active_company_view, name="set_active_company"),

    # Dashboard y gestión de módulos
    path("dashboard/", dashboard_view, name="dashboard"),
    path("company/join-request/<int:request_id>/approve/",approve_join_request,name="approve_join_request"),
    path("company/join-request/<int:request_id>/reject/",reject_join_request,name="reject_join_request"),

    # Módulo
    path("module/<slug:module_id>/edit/ia/chat-requerimientos/", module_edit_ia_requerimientos, name="module_edit_ia_requerimientos"),
    path("module/<slug:module_id>/edit/ia/", module_edit_ia_main, name="module_edit_ia_main"),
    path("module/<slug:module_id>/main/", module_main_view, name="module_main"),
    path("module/<slug:module_id>/new/", module_new_reg_view, name="module_new_reg"),
    path("module/create/",create_module_view,name="create_module"),


    path("calculosNumeroSecuencial/<str:modelo>/<str:campo>/",calculosNumeroSecuencial, name="calculosNumeroSecuencial"), ##calculosCampos 
    path("calculosNumeroSecuencial/<str:modelo>/<str:campo>/<str:fila>/",calculosNumeroSecuencial, name="calculosNumeroSecuencial"), ##calculosCampos 
    
    path("calculosQueryBaseDatos/<str:modelo>/<str:campo>/",calculosQueryBaseDatos, name="calculosQueryBaseDatos"),
    path("calculosQueryBaseDatos/<str:modelo>/<str:campo>/<str:fila>/",calculosQueryBaseDatos, name="calculosQueryBaseDatos"),
    

    path("calculosReferenciaBuscador/<str:modelo>/<str:campo>/",calculosReferenciaBuscador, name="calculosReferenciaBuscador"),
    path("calculosReferenciaBuscador/<str:modelo>/<str:campo>/<str:fila>/",calculosReferenciaBuscador, name="calculosReferenciaBuscador"),
    
    path("validarRucSri/", validarRucSri, name="validarRucSri"),

    path("module/<slug:module_id>/view/<int:id>/", module_view_reg_view, name="module_view_reg_view"),
    path("module/<slug:module_id>/edit/<int:id>/", module_view_reg_view, name="module_edit_reg_view"),
    path("module/<slug:module_id>/delete/<int:id>/", module_delete_reg_view, name="module_delete_reg_view"),
    path("module/subir_archivo/", subir_archivo, name="subir_archivo"),
    
    
    # # Endpoint de desarrollo para sincronizar esquema MySQL
    path("module/<slug:module_id>/validate-module/",sync_module_schema_view,name="validate_module",),


    # Reportes Dinámicos
    path("reports/<str:report_id>/main/",reports_main_view,name="report_main"),
    path("reports/api/execute/<str:report_id>/", execute_report_view, name="api_execute_report"),

    # path("reports/create/", reports_main_view, name="create_reports"),
    path("reports/api/create/", create_report_view, name="api_create_report"),

    # Dashboard - Charts API
    path("dashboards/api/charts/", dashboards_charts_view, name="dashboards_charts_api"),

    # Dashboard - Plantillas y modelos prehechos
    path("dashboards/api/modelos-prehechos/", listar_modelos_prehechos_view, name="listar_modelos_prehechos_api"),
    path("dashboard/iniciar-ia/", iniciar_ia_view, name="iniciar_ia"),
    path("aplicar-prehecho/<int:plantilla_id>/", main_plantilla_prehecho_view, name="main_plantilla_prehecho"),
    path("aplicar-prehecho/<int:plantilla_id>/analysis/", obtener_analisis_plantilla_view, name="obtener_analisis_plantilla"),
    path("aplicar-prehecho/<int:plantilla_id>/metadata/", obtener_metadata_plantilla_view, name="obtener_metadata_plantilla"),
    path("aplicar-prehecho/<int:plantilla_id>/apply/", aplicar_plantilla_prehecho_view, name="aplicar_plantilla_prehecho"),

    # Generar con IA - Chat API
    path("api/generar-con-ia/chat/", chat_api_view, name="chat_api_view"),
    

    

]
