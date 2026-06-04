// ==================================================
// MODULOS / MODELOS RENDERER
// Render compacto dentro del chat
// ==================================================

function renderModulosModelosData(data) {
    hideModulosModelosContainer();

    if (data.proposed_modules) {
        renderModulesChatList(
            data.proposed_modules
        );
        return;
    }

    if (data.proposed_models) {
        renderModelsChatList(
            data.proposed_models
        );
        return;
    }

    if (
        data.approved_modules ||
        data.approved_models
    ) {
        renderApprovedModulesModelsChat(
            data
        );
    }
}

function hideModulosModelosContainer() {
    const container = document.getElementById(
        "modulos-modelos-container"
    );

    if (!container) return;

    container.innerHTML = "";
    container.classList.add("d-none");
}

function renderModulesChatList(modules) {
    const safeModules = Array.isArray(modules)
        ? modules
        : [];

    if (!safeModules.length) {
        renderIAHtmlMessage(`
            <div class="text-muted small">
                No se recibieron módulos propuestos.
            </div>
        `);

        return;
    }

    const html = `
        <div class="ia-chat-summary">
            <div class="font-weight-bold mb-2">
                Módulos propuestos
            </div>

            <ol class="mb-2 pl-3">
                ${safeModules.map((item) => `
                    <li class="mb-1">
                        ${escapeHtml(getModuleTitle(item))}
                    </li>
                `).join("")}
            </ol>

            <div class="text-muted small">
                Responde si apruebas estos módulos o qué cambios deseas realizar.
            </div>
        </div>
    `;

    renderIAHtmlMessage(html);
}

function renderModelsChatList(models) {
    const safeModels = Array.isArray(models)
        ? models
        : [];

    if (!safeModels.length) {
        renderIAHtmlMessage(`
            <div class="text-muted small">
                No se recibieron modelos propuestos.
            </div>
        `);

        return;
    }

    const html = `
        <div class="ia-chat-summary">
            <div class="font-weight-bold mb-2">
                Modelos y campos propuestos
            </div>

            ${safeModels.map((model, index) => `
                <div class="mb-3 pb-2 border-bottom">
                    <div class="font-weight-bold">
                        ${index + 1}. ${escapeHtml(getModelTitle(model))}
                    </div>

                    <div class="text-muted small mb-1">
                        Módulo: ${escapeHtml(getModelModule(model))}
                        · Rol: ${escapeHtml(getModelRole(model))}
                    </div>

                    ${renderModelFieldsCompact(model)}
                </div>
            `).join("")}

            <div class="text-muted small">
                Responde si apruebas estos modelos y campos o qué cambios deseas realizar.
            </div>
        </div>
    `;

    renderIAHtmlMessage(html);
}

function renderApprovedModulesModelsChat(data) {
    renderIAHtmlMessage(`
        <div class="alert alert-success mb-0 py-2">
            Módulos y modelos aprobados correctamente.
        </div>
    `);
}

function getModuleTitle(item) {
    if (typeof item === "string") {
        return item;
    }

    return (
        item?.nombre ||
        item?.name ||
        item?._id ||
        "Módulo propuesto"
    );
}

function getModelTitle(model) {
    if (typeof model === "string") {
        return model;
    }

    return (
        model?.nombre ||
        model?.display ||
        model?._id ||
        model?.tabla ||
        "Modelo propuesto"
    );
}

function getModelModule(model) {
    if (!model || typeof model === "string") {
        return "—";
    }

    return (
        model.modulo ||
        model.module ||
        "—"
    );
}

function getModelRole(model) {
    if (!model || typeof model === "string") {
        return "—";
    }

    return (
        model.rol ||
        model.role ||
        "—"
    );
}

function renderModelFieldsCompact(model) {
    if (!model || typeof model === "string") {
        return "";
    }

    const fields = Array.isArray(model.campos)
        ? model.campos
        : [];

    if (!fields.length) {
        return `
            <div class="small text-muted">
                Sin campos visibles en la propuesta.
            </div>
        `;
    }

    return `
        <div class="small">
            <strong>Campos:</strong>
            ${fields.map((field) => `
                <span class="badge badge-light border mr-1 mb-1">
                    ${escapeHtml(getFieldTitle(field))}
                </span>
            `).join("")}
        </div>
    `;
}

function getFieldTitle(field) {
    if (typeof field === "string") {
        return field;
    }

    return (
        field?.etiqueta ||
        field?.nombre ||
        field?.campo ||
        field?._id ||
        "Campo"
    );
}