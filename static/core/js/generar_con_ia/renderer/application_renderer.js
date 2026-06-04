// ==================================================
// APPLICATION RENDERER
// ==================================================

function showApplicationLoading() {
    window.GENERAR_IA_STATE.currentStep = "application";

    updateVisibleFlowFromState();

    const container = document.getElementById(
        "application-container"
    );

    if (!container) return;

    container.classList.remove("d-none");

    const title = document.getElementById(
        "application-status-title"
    );

    const description = document.getElementById(
        "application-status-description"
    );

    const progress = document.getElementById(
        "application-progress-bar"
    );

    const log = document.getElementById(
        "application-log-container"
    );

    if (title) {
        title.innerText = "Aplicando configuración...";
    }

    if (description) {
        description.innerText = (
            "Guardando colecciones y generando estructura MySQL."
        );
    }

    if (progress) {
        progress.style.width = "60%";
        progress.innerText = "60%";
    }

    if (log) {
        log.innerHTML = `
            <div>Validando metadata...</div>
            <div>Preparando colecciones MongoDB...</div>
            <div>Generando tablas MySQL...</div>
        `;
    }
}

function renderApplicationResult(data) {
    showApplicationLoading();

    const title = document.getElementById(
        "application-status-title"
    );

    const description = document.getElementById(
        "application-status-description"
    );

    const progress = document.getElementById(
        "application-progress-bar"
    );

    const log = document.getElementById(
        "application-log-container"
    );

    if (title) {
        title.innerText = "Configuración aplicada";
    }

    if (description) {
        description.innerText = (
            "El proceso de aplicación finalizó correctamente."
        );
    }

    if (progress) {
        progress.style.width = "100%";
        progress.innerText = "100%";
    }

    if (log) {
        log.innerHTML += `
            <div class="text-success mt-2">
                Proceso finalizado correctamente.
            </div>
        `;
    }
}