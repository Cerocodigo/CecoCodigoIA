// ==================================================
// FLOW UI
// Manejo de contenedores por fase
// ==================================================

const IA_FLOW_CONTAINERS = {
    modulos_modelos: "modulos-modelos-container",
    plantillas_pdf: "plantillas-pdf-container",
    reportes: "reportes-container",
    dashboards: "dashboard-container",
    metadata: "metadata-container",
    application: "application-container",
    finish: "finish-container",
};

function hideAllFlowContainers() {
    Object.values(IA_FLOW_CONTAINERS).forEach((id) => {
        const element = document.getElementById(id);

        if (element) {
            element.classList.add("d-none");
        }
    });
}

function showFlowContainer(flowName) {
    hideAllFlowContainers();

    const containerId = IA_FLOW_CONTAINERS[flowName];

    if (!containerId) {
        return null;
    }

    const container = document.getElementById(containerId);

    if (!container) {
        return null;
    }

    container.classList.remove("d-none");

    return container;
}

function updateVisibleFlowFromState() {
    return showFlowContainer(
        window.GENERAR_IA_STATE.currentStep
    );
}