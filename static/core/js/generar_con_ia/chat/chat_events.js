// ==================================================
// CHAT EVENTS
// ==================================================

function getChatInput() {
    return document.getElementById(
        "chat-input"
    );
}

function getSendChatButton() {
    return document.getElementById(
        "send-chat-btn"
    );
}

async function handleSendMessage() {
    if (window.GENERAR_IA_STATE.processing) {
        return;
    }

    const input = getChatInput();

    if (!input) return;

    const message = input.value.trim();

    if (!message) return;

    renderUserMessage(
        message
    );

    input.value = "";

    setChatLoading(true);

    const response = await sendChatMessageToBackend(
        message
    );

    handleBackendResponse(
        response
    );

    setChatLoading(false);
}

function handleBackendResponse(response) {
    if (!response) {
        renderIAMessage(
            "No se recibió respuesta del servidor."
        );

        return;
    }

    syncGenerarIAStateFromResponse(
        response
    );

    if (response.message) {
        renderIAMessage(
            response.message
        );
    }

    renderFlowData(
        response
    );

    updateWizardSidebar(
        window.GENERAR_IA_STATE.currentStep
    );
}

function renderFlowData(response) {
    const data = response.data || {};

    updateVisibleFlowFromState();

    if (
        data.proposed_modules ||
        data.proposed_models ||
        data.approved_modules ||
        data.approved_models
    ) {
        renderModulosModelosData(data);
        return;
    }

    if (data.proposed_pdf_templates) {
        renderSelectableFlow(
            "plantillas_pdf",
            data.proposed_pdf_templates
        );
        return;
    }

    if (data.proposed_reports) {
        renderSelectableFlow(
            "reportes",
            data.proposed_reports
        );
        return;
    }

    if (data.proposed_dashboards) {
        renderSelectableFlow(
            "dashboards",
            data.proposed_dashboards
        );
        return;
    }

    if (data.proposed_metadata) {
        renderMetadataForm(
            data.proposed_metadata
        );
        return;
    }

    if (
        data.application_started ||
        data.application_result
    ) {
        renderApplicationResult(
            data
        );
        return;
    }

    if (data.finished) {
        renderFinishContainer();
    }
}

function handleChatInputKeydown(event) {
    if (
        event.key === "Enter"
        &&
        !event.shiftKey
    ) {
        event.preventDefault();

        handleSendMessage();
    }
}

function initChatEvents() {
    const input = getChatInput();

    const button = getSendChatButton();

    if (!input || !button) {
        return;
    }

    button.addEventListener(
        "click",
        handleSendMessage
    );

    input.addEventListener(
        "keydown",
        handleChatInputKeydown
    );
}