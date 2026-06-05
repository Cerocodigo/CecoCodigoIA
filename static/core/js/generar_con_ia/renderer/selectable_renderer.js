// ==================================================
// SELECTABLE RENDERER
// Plantillas PDF / Reportes / Dashboards
// ==================================================

const IA_SELECTABLE_CONFIG = {
    plantillas_pdf: {
        containerId: "plantillas-pdf-container",
        title: "Plantillas PDF propuestas",
        approveMessage: "Apruebo las plantillas seleccionadas.",
        skipMessage: "Continuar sin plantillas PDF.",
        itemKey: "proposed_pdf_templates",
    },

    reportes: {
        containerId: "reportes-container",
        title: "Reportes propuestos",
        approveMessage: "Apruebo los reportes seleccionados.",
        skipMessage: "Continuar sin reportes.",
        itemKey: "proposed_reports",
    },

    dashboards: {
        containerId: "dashboard-container",
        title: "Dashboards propuestos",
        approveMessage: "Apruebo los dashboards seleccionados.",
        skipMessage: "Continuar sin dashboards.",
        itemKey: "proposed_dashboards",
    },
};

function renderSelectableFlow(
    flowName,
    items
) {
    const config = IA_SELECTABLE_CONFIG[
        flowName
    ];

    if (!config) return;

    const container = clearContainer(
        config.containerId
    );

    if (!container) return;

    container.classList.remove("d-none");

    container.innerHTML = `
        <div class="ia-section-card">
            <h5 class="mb-3">
                ${escapeHtml(config.title)}
            </h5>

            <p class="text-muted small">
                Selecciona las opciones que deseas aprobar.
                La lupa queda maquetada para previsualización posterior.
            </p>

            <div class="row">
                ${(items || []).map((item, index) => `
                    <div class="col-md-6 mb-3">
                        <div class="card h-100 shadow-sm ia-select-card">
                            <div class="card-header d-flex align-items-center justify-content-between">
                                <label class="mb-0">
                                    <input
                                        type="checkbox"
                                        class="mr-2 ia-select-option"
                                        value="${index}"
                                    >

                                    ${index + 1}. ${escapeHtml(
                                        getSelectableTitle(item)
                                    )}
                                </label>

                                <button
                                    type="button"
                                    class="btn btn-sm btn-outline-secondary"
                                    disabled
                                    title="Previsualización pendiente"
                                >
                                    <i class="fas fa-search"></i>
                                </button>
                            </div>

                            <div class="card-body">
                                <pre class="ia-json-preview">${escapeHtml(
                                    stringifyJson(item)
                                )}</pre>
                            </div>
                        </div>
                    </div>
                `).join("")}
            </div>

            <div class="d-flex justify-content-between">
                <button
                    type="button"
                    class="btn btn-outline-secondary"
                    onclick="skipSelectableFlow('${flowName}')"
                >
                    Continuar sin seleccionar
                </button>

                <button
                    type="button"
                    class="btn btn-primary"
                    onclick="sendSelectedFlowOptions('${flowName}')"
                >
                    Aprobar seleccionados
                </button>
            </div>
        </div>
    `;
}

function getSelectableTitle(item) {
    if (!item) return "Opción propuesta";

    return (
        item.nombre ||
        item.titulo ||
        item.descripcion ||
        item.pdf_template?.nombre ||
        item.report?.nombre ||
        item.dashboard?.titulo ||
        item._id ||
        "Opción propuesta"
    );
}

async function sendSelectedFlowOptions(flowName) {
    const config = IA_SELECTABLE_CONFIG[
        flowName
    ];

    if (!config) return;

    const container = document.getElementById(
        config.containerId
    );

    if (!container) return;

    const selectedIndexes = Array.from(
        container.querySelectorAll(
            ".ia-select-option:checked"
        )
    ).map((input) => Number(input.value));

    if (!selectedIndexes.length) {
        renderIAMessage(
            "Selecciona al menos una opción antes de aprobar."
        );

        return;
    }

    const humanIndexes = selectedIndexes.map(
        (index) => index + 1
    );

    renderUserMessage(
        `Apruebo las opciones: ${humanIndexes.join(", ")}`
    );

    setChatLoading(true);
    // Cerrando el div para evitar que el usuario intente hacer más selecciones mientras se procesa la aprobación
    container.classList.add("d-none");
    container.innerHTML = "";

    const response = await sendSelectionToBackend({
        message: config.approveMessage,
        selected_indexes: selectedIndexes,
    });

    handleBackendResponse(
        response
    );

    setChatLoading(false);
}

async function skipSelectableFlow(flowName) {
    const config = IA_SELECTABLE_CONFIG[
        flowName
    ];

    if (!config) return;

    renderUserMessage(
        config.skipMessage
    );

    setChatLoading(true);
    // Cerrando el div para evitar que el usuario intente hacer selecciones mientras se procesa la acción de continuar sin seleccionar
    const container = document.getElementById(
        config.containerId
    );
    if (container) {
        container.classList.add("d-none");
        container.innerHTML = "";
    }

    const response = await skipSelectionToBackend(
        config.skipMessage
    );

    handleBackendResponse(
        response
    );

    setChatLoading(false);
}