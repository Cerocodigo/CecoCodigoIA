// ==================================================
// GENERIC RENDERER
// Helpers compartidos
// ==================================================

function escapeHtml(value) {
    return String(value ?? "")
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}

function stringifyJson(value) {
    try {
        return JSON.stringify(
            value,
            null,
            2
        );
    } catch (error) {
        return String(value ?? "");
    }
}

function clearContainer(containerId) {
    const container = document.getElementById(
        containerId
    );

    if (!container) return null;

    container.innerHTML = "";

    return container;
}

function renderEmptyState(
    containerId,
    message
) {
    const container = clearContainer(
        containerId
    );

    if (!container) return;

    container.innerHTML = `
        <div class="alert alert-info mb-0">
            ${escapeHtml(message)}
        </div>
    `;
}