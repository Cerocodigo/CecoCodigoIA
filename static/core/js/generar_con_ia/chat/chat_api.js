// ==================================================
// CHAT API
// ==================================================

async function sendChatPayloadToBackend(payload) {
    try {
        const response = await fetch(
            "/api/generar-con-ia/chat/",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": getCSRFToken(),
                },
                body: JSON.stringify(payload),
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        return data;

    } catch (error) {
        console.error("Error sendChatPayloadToBackend:", error);

        return {
            success: false,
            action: "error",
            message: "Ocurrió un error al comunicarse con el servidor.",
            data: {},
            transition: "stay",
        };
    }
}

async function sendChatMessageToBackend(message) {
    return await sendChatPayloadToBackend({
        message,
    });
}

async function sendSelectionToBackend({
    message,
    selected_indexes,
}) {
    return await sendChatPayloadToBackend({
        message,
        action: "approve_selection",
        selected_indexes,
    });
}

async function skipSelectionToBackend(message) {
    return await sendChatPayloadToBackend({
        message,
        action: "skip_selection",
        selected_indexes: [],
    });
}

async function sendMetadataToBackend(metadata) {
    return await sendChatPayloadToBackend({
        message: "Aplicar configuración generada con IA.",
        metadata,
    });
}

async function resetGenerarIAFlow() {
    return await sendChatPayloadToBackend({
        action: "reset",
    });
}