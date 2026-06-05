// ==================================================
// Estado global del flujo "Generar con IA"
// ==================================================

window.GENERAR_IA_STATE = {
    current_flow: "modulos_modelos",
    current_state: "",
    currentStep: "modulos_modelos",

    processing: false,

    conversation: [],

    approved_modules: [],
    approved_models: [],
    approved_pdf_templates: [],
    approved_reports: [],
    approved_dashboards: [],
    approved_metadata: [],

    proposed_modules: [],
    proposed_models: [],
    proposed_pdf_templates: [],
    proposed_reports: [],
    proposed_dashboards: [],
    proposed_metadata: [],

    metadata_values: {},
};

function syncGenerarIAStateFromResponse(response) {
    if (!response || !response.data) {
        return;
    }

    const data = response.data;

    Object.keys(data).forEach((key) => {
        if (key in window.GENERAR_IA_STATE) {
            window.GENERAR_IA_STATE[key] = data[key];
        }
    });

    if (data.current_flow) {
        window.GENERAR_IA_STATE.current_flow = data.current_flow;
        window.GENERAR_IA_STATE.currentStep = data.current_flow;
    }

    if (data.current_state) {
        window.GENERAR_IA_STATE.current_state = data.current_state;
    }

    inferCurrentStepFromResponse(response);
}

function inferCurrentStepFromResponse(response) {
    const data = response?.data || {};

    if (data.finished) {
        window.GENERAR_IA_STATE.currentStep = "finish";
        return;
    }

    if (data.application_started || data.application_result) {
        window.GENERAR_IA_STATE.currentStep = "application";
        return;
    }

    if (data.proposed_metadata || data.approved_metadata) {
        window.GENERAR_IA_STATE.currentStep = "metadata";
        return;
    }

    if (data.proposed_dashboards || data.approved_dashboards) {
        window.GENERAR_IA_STATE.currentStep = "dashboards";
        return;
    }

    if (data.proposed_reports || data.approved_reports) {
        window.GENERAR_IA_STATE.currentStep = "reportes";
        return;
    }

    if (data.proposed_pdf_templates || data.approved_pdf_templates) {
        window.GENERAR_IA_STATE.currentStep = "plantillas_pdf";
        return;
    }

    if (data.proposed_modules || data.proposed_models || data.approved_models) {
        window.GENERAR_IA_STATE.currentStep = "modulos_modelos";
    }
}