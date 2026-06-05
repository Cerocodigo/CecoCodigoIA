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
            data.proposed_models,
            data.current_model_module,
            data.model_module_index,
            data.total_model_modules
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

function renderModelsChatList(
    models,
    currentModule = null,
    moduleIndex = null,
    totalModules = null
) {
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

    const grouped = groupModelsByModule(
        safeModels,
        currentModule
    );

    const html = `
        <div class="ia-chat-summary">
            <div class="font-weight-bold mb-2">
                Modelos y campos propuestos
            </div>

            ${renderModelModuleProgress(
                moduleIndex,
                totalModules
            )}

            ${grouped.map((group) => `
                <div class="mb-3 pb-2 border-bottom">
                    <div class="font-weight-bold mb-2">
                        Módulo: ${escapeHtml(group.moduleTitle)}
                    </div>

                    ${renderHeaderModels(group.models)}
                    ${renderDetailModels(group.models)}
                </div>
            `).join("")}

            <div class="text-muted small">
                Responde si apruebas los modelos y campos de este módulo o qué cambios deseas realizar.
            </div>
        </div>
    `;

    renderIAHtmlMessage(html);
}

function renderModelModuleProgress(
    moduleIndex,
    totalModules
) {
    const indexNumber = Number(moduleIndex);
    const totalNumber = Number(totalModules);

    if (
        !Number.isInteger(indexNumber) ||
        !Number.isInteger(totalNumber) ||
        totalNumber <= 0
    ) {
        return "";
    }

    return `
        <div class="text-muted small mb-2">
            Módulo ${indexNumber + 1} de ${totalNumber}
        </div>
    `;
}

function groupModelsByModule(
    models,
    currentModule
) {
    const moduleId = getModuleId(currentModule);
    const moduleTitle = getModuleTitle(currentModule);

    if (moduleId || moduleTitle !== "Módulo propuesto") {
        return [
            {
                moduleId: moduleId || getModelModule(models[0]),
                moduleTitle: moduleTitle || getModelModule(models[0]),
                models: models,
            }
        ];
    }

    const map = new Map();

    models.forEach((model) => {
        const key = getModelModule(model);

        if (!map.has(key)) {
            map.set(key, {
                moduleId: key,
                moduleTitle: key,
                models: [],
            });
        }

        map.get(key).models.push(model);
    });

    return Array.from(map.values());
}

function renderHeaderModels(models) {
    const headers = models.filter((model) => {
        return getModelRole(model).toLowerCase() === "cabecera";
    });

    if (!headers.length) {
        return `
            <div class="small text-muted mb-2">
                No se recibió modelo cabecera.
            </div>
        `;
    }

    return headers.map((model) => `
        <div class="mb-2">
            <div class="small font-weight-bold">
                Cabecera: ${escapeHtml(getModelTitle(model))}
            </div>

            ${renderModelFieldsAsList(model)}
        </div>
    `).join("");
}

function renderDetailModels(models) {
    const details = models.filter((model) => {
        return getModelRole(model).toLowerCase() === "detalle";
    });

    if (!details.length) {
        return "";
    }

    return details.map((model) => `
        <div class="mb-2">
            <div class="small font-weight-bold">
                Detalle: ${escapeHtml(getModelTitle(model))}
            </div>

            ${renderModelFieldsAsList(model)}
        </div>
    `).join("");
}

function renderApprovedModulesModelsChat(data) {
    renderIAHtmlMessage(`
        <div class="alert alert-success mb-0 py-2">
            Módulos y modelos aprobados correctamente.
        </div>
    `);
}

function getModuleId(item) {
    if (!item || typeof item === "string") {
        return "";
    }

    return String(
        item?._id ||
        item?.id ||
        item?.modulo ||
        ""
    );
}

function getModuleTitle(item) {
    if (typeof item === "string") {
        return item;
    }

    return (
        item?.nombre ||
        item?.name ||
        item?.display ||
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

function renderModelFieldsAsList(model) {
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
        <ul class="small mb-2 pl-3">
            ${fields.map((field) => `
                <li>
                    ${escapeHtml(getFieldTitle(field))}
                </li>
            `).join("")}
        </ul>
    `;
}

function renderModelFieldsCompact(model) {
    return renderModelFieldsAsList(model);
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