// ==================================================
// METADATA RENDERER
// ==================================================

function renderMetadataForm(metadataItems) {
    const container = clearContainer(
        "metadata-container"
    );

    if (!container) return;

    if (!metadataItems || !metadataItems.length) {
        container.innerHTML = `
            <div class="alert alert-info">
                No se requiere metadata adicional.
            </div>

            <div class="d-flex justify-content-end">
                <button
                    type="button"
                    class="btn btn-primary"
                    onclick="submitMetadataForm()"
                >
                    Continuar aplicación
                </button>
            </div>
        `;

        return;
    }

    container.innerHTML = `
        <div class="ia-section-card">
            <h5 class="mb-3">
                Definición de metadata
            </h5>

            <p class="text-muted small">
                Completa los datos transversales requeridos para aplicar
                la configuración del sistema.
            </p>

            <form id="metadata-form">
                ${(metadataItems || []).map((item, index) => `
                    ${renderMetadataField(item, index)}
                `).join("")}

                <div class="d-flex justify-content-end mt-4">
                    <button
                        type="button"
                        class="btn btn-primary"
                        onclick="submitMetadataForm()"
                    >
                        Guardar metadata y aplicar sistema
                    </button>
                </div>
            </form>
        </div>
    `;
}

function renderMetadataField(item, index) {
    const config = item.configuracion_ui || {};

    const tipoHtml = config.tipo_html || "texto";

    const label = config.label || item.variable || item._id;

    const helpText = config.help_text || "";

    const requiredAttr = "required";

    const name = escapeHtml(
        item.variable || item._id || `metadata_${index}`
    );

    if (tipoHtml === "textarea") {
        return `
            <div class="form-group">
                <label>${escapeHtml(label)}</label>
                <textarea
                    class="form-control metadata-input"
                    data-index="${index}"
                    name="${name}"
                    rows="3"
                    ${requiredAttr}
                ></textarea>
                <small class="form-text text-muted">
                    ${escapeHtml(helpText)}
                </small>
            </div>
        `;
    }

    if (tipoHtml === "select") {
        const options = (
            config.validaciones?.options || []
        );

        return `
            <div class="form-group">
                <label>${escapeHtml(label)}</label>
                <select
                    class="form-control metadata-input"
                    data-index="${index}"
                    name="${name}"
                    ${requiredAttr}
                >
                    <option value="">Seleccione...</option>
                    ${options.map((option) => `
                        <option value="${escapeHtml(option)}">
                            ${escapeHtml(option)}
                        </option>
                    `).join("")}
                </select>
                <small class="form-text text-muted">
                    ${escapeHtml(helpText)}
                </small>
            </div>
        `;
    }

    const inputType = mapMetadataInputType(
        tipoHtml
    );

    return `
        <div class="form-group">
            <label>${escapeHtml(label)}</label>
            <input
                type="${inputType}"
                class="form-control metadata-input"
                data-index="${index}"
                name="${name}"
                ${requiredAttr}
            >
            <small class="form-text text-muted">
                ${escapeHtml(helpText)}
            </small>
        </div>
    `;
}

function mapMetadataInputType(tipoHtml) {
    const map = {
        texto: "text",
        email: "email",
        numero: "number",
        decimal: "number",
        fecha: "date",
        imagen: "file",
        p12: "file",
    };

    return map[tipoHtml] || "text";
}

async function submitMetadataForm() {
    const form = document.getElementById(
        "metadata-form"
    );

    const metadata = (
        window.GENERAR_IA_STATE.proposed_metadata || []
    ).map((item) => ({
        ...item,
        valor: "",
    }));

    if (form) {
        const inputs = form.querySelectorAll(
            ".metadata-input"
        );

        for (const input of inputs) {
            const index = Number(
                input.dataset.index
            );

            if (!metadata[index]) {
                continue;
            }

            if (input.type === "file") {
                metadata[index].valor = (
                    input.files?.[0]?.name || ""
                );
            } else {
                metadata[index].valor = input.value;
            }
        }

        if (!form.checkValidity()) {
            form.reportValidity();
            return;
        }
    }

    renderUserMessage(
        "Metadata completada. Aplicar configuración."
    );

    showApplicationLoading();

    const response = await sendMetadataToBackend(
        metadata
    );

    handleBackendResponse(
        response
    );
}