// ==================================================
// WIZARD SIDEBAR
// Manejo visual de pasos
// ==================================================


// ==================================================
// STEPS ORDER
// ==================================================

const IA_WIZARD_STEPS = [
    "modulos_modelos",
    "plantillas_pdf",
    "reportes",
    "dashboards",
    "metadata",
    "application",
    "finish",
];


// ==================================================
// STEP -> DATA-STEP MAP
// ==================================================

const IA_STEP_DOM_MAP = {
    modulos_modelos:
        "modulos-modelos-step",

    plantillas_pdf:
        "plantillas-pdf-step",

    reportes:
        "reportes-step",

    dashboards:
        "dashboard-step",

    metadata:
        "metadata-step",

    application:
        "application-step",

    finish:
        "finish-step",
};


// ==================================================
// GET STEP INDEX
// ==================================================

function getStepIndex(step) {
    return IA_WIZARD_STEPS.indexOf(
        step
    );

}


// ==================================================
// UPDATE SIDEBAR
// ==================================================

function updateWizardSidebar(
    currentStep
) {

    const items = document.querySelectorAll(
        "#wizard-steps-crear-con-ia .list-group-item"
    );

    if (!items.length) {
        return;
    }

    const currentIndex =
        getStepIndex(currentStep);

    items.forEach((item) => {

        // =========================
        // Reset
        // =========================
        item.classList.remove(
            "active",
            "wizard-step-completed"
        );

        const stepDomName =
            item.dataset.step;

        // =========================
        // Encontrar step lógico
        // =========================
        const logicalStep =
            Object.keys(
                IA_STEP_DOM_MAP
            ).find(
                key =>
                    IA_STEP_DOM_MAP[key]
                    === stepDomName
            );

        if (!logicalStep) {
            return;
        }

        const itemIndex =
            getStepIndex(
                logicalStep
            );

        // =========================
        // Active
        // =========================
        if (
            itemIndex === currentIndex
        ) {

            item.classList.add(
                "active"
            );

        }

        // =========================
        // Completed
        // =========================
        if (
            itemIndex < currentIndex
        ) {

            item.classList.add(
                "wizard-step-completed"
            );

        }

    });

}