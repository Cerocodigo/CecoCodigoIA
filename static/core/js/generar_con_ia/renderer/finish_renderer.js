// ==================================================
// FINISH RENDERER
// ==================================================

function renderFinishContainer() {
    const container = clearContainer(
        "finish-container"
    );

    if (!container) return;

    container.classList.remove("d-none");

    container.innerHTML = `
        <div class="text-center py-5">
            <i class="fas fa-check-circle fa-4x text-success mb-3"></i>

            <h4>Sistema generado correctamente</h4>

            <p class="text-muted">
                La configuración fue aplicada y el sistema está listo para utilizarse.
            </p>

            <a href="/dashboard/" class="btn btn-primary">
                Ir al dashboard
            </a>
        </div>
    `;
}