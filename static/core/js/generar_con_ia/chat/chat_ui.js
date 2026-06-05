// ==================================================
// CHAT UI
// Renderizado visual del chat
// ==================================================

const CHAT_IA_NAME = "CerocodigoIA";

const CHAT_USER_NAME =
    window.APP?.user?.firstName || "Usuario";

function getChatMessagesContainer() {
    return document.getElementById(
        "chat-messages-container"
    );
}

function scrollChatToBottom() {
    const container = getChatMessagesContainer();

    if (!container) return;

    container.scrollTop = container.scrollHeight;
}

function renderChatMessage({
    sender = "ia",
    message = "",
    html = null,
}) {
    const container = getChatMessagesContainer();

    if (!container) return;

    const wrapper = document.createElement("div");

    wrapper.classList.add("chat-message");

    wrapper.classList.add(
        sender === "user"
            ? "chat-message-user"
            : "chat-message-ia"
    );

    const bubble = document.createElement("div");

    bubble.classList.add("chat-bubble");

    bubble.classList.add(
        sender === "user"
            ? "chat-bubble-user"
            : "chat-bubble-ia"
    );

    const label = document.createElement("div");

    label.classList.add("chat-message-label");

    label.innerHTML = `
        <strong>
            ${
                sender === "user"
                    ? CHAT_USER_NAME
                    : CHAT_IA_NAME
            }
        </strong>
    `;

    const content = document.createElement("div");

    content.classList.add("chat-message-content");

    if (html !== null) {
        content.innerHTML = html;
    } else {
        content.innerText = message;
    }

    bubble.appendChild(label);
    bubble.appendChild(content);

    wrapper.appendChild(bubble);

    container.appendChild(wrapper);

    window.GENERAR_IA_STATE.conversation.push({
        sender,
        message: html !== null ? "[contenido estructurado]" : message,
        createdAt: new Date().toISOString(),
    });

    scrollChatToBottom();
}

function renderIAMessage(message) {
    renderChatMessage({
        sender: "ia",
        message,
    });
}

function renderIAHtmlMessage(html) {
    renderChatMessage({
        sender: "ia",
        html,
    });
}

function renderUserMessage(message) {
    renderChatMessage({
        sender: "user",
        message,
    });
}

function setChatLoading(isLoading = false) {
    const loadingContainer = document.getElementById(
        "chat-loading-container"
    );

    const input = document.getElementById(
        "chat-input"
    );

    const button = document.getElementById(
        "send-chat-btn"
    );

    if (!loadingContainer || !input || !button) {
        return;
    }

    window.GENERAR_IA_STATE.processing = isLoading;

    if (isLoading) {
        loadingContainer.classList.remove("d-none");
    } else {
        loadingContainer.classList.add("d-none");
    }

    input.disabled = isLoading;
    button.disabled = isLoading;
}

function renderInitialWelcomeMessage() {
    renderIAMessage(
        "Hola. Soy CerocodigoIA y te ayudaré a construir tu sistema paso a paso. Describe qué tipo de negocio o sistema deseas crear."
    );
}