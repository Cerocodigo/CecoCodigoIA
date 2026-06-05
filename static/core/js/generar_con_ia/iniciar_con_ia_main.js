document.addEventListener("DOMContentLoaded", () => {
    // =========================
    // Eventos chat
    // =========================
    initChatEvents();

    // =========================
    // Sidebar inicial
    // =========================
    updateWizardSidebar(
        window.GENERAR_IA_STATE.currentStep
    );

    // =========================
    // Mensaje inicial
    // =========================
    renderInitialWelcomeMessage();
});