
async function loadData(url) {
    try {
        const response = await fetch(url);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.message || "HTTP-Fehler: " + response.status
            );
        }

        return {
            success: true,
            data: result
        };

    } catch (error) {
        console.error("Fehler beim Laden von " + url + ":", error);

        return {
            success: false,
            data: null,
            message: error.message
        };
    }
}


async function updateDashboard() {

    // Alle Monitoring-Daten parallel laden
    const [linux, docker, github] = await Promise.all([
        loadData("/api/linux"),
        loadData("/api/docker"),
        loadData("/api/github")
    ]);


    // Linux-Daten anzeigen
    const linuxContainer = document.getElementById("linux-data");

    if (!linux.success) {
        linuxContainer.innerHTML =
            `<p class="error-message">Daten konnten nicht geladen werden: ${linux.message}</p>`;
    } else {
        linuxContainer.innerHTML = `
            <p><strong>Hostname:</strong> ${linux.data.hostname}</p>
            <p><strong>Betriebssystem:</strong> ${linux.data.system}</p>
            <p><strong>Kernel:</strong> ${linux.data.release}</p>
            <p><strong>Architektur:</strong> ${linux.data.architecture}</p>
        `;
    }


    // Docker-Daten anzeigen
    const dockerContainer = document.getElementById("docker-data");

    if (!docker.success) {
        dockerContainer.innerHTML =
            `<p class="error-message">Daten konnten nicht geladen werden: ${docker.message}</p>`;
    } else if (docker.data.length === 0) {
        dockerContainer.innerHTML = "<p>Keine Container vorhanden.</p>";
    } else {
        dockerContainer.innerHTML = docker.data.map(container => `
            <div class="container-entry">
                <p><strong>Name:</strong> ${container.Names}</p>
                <p><strong>Image:</strong> ${container.Image}</p>
                <p><strong>Status:</strong> ${container.Status}</p>
            </div>
        `).join("");
    }


    // GitHub-Daten anzeigen
    const githubContainer = document.getElementById("github-data");

    if (!github.success) {
        githubContainer.innerHTML =
            `<p class="error-message">Daten konnten nicht geladen werden: ${github.message}</p>`;
    } else if (github.data.length === 0) {
        githubContainer.innerHTML =
            "<p>Keine Workflow-Ausführungen vorhanden.</p>";
    } else {
        githubContainer.innerHTML = github.data.map(run => `
            <div class="workflow-entry">
                <h3>${run.name}</h3>
                <p><strong>Branch:</strong> ${run.branch}</p>
                <p><strong>Status:</strong> ${run.status}</p>
                <p><strong>Ergebnis:</strong> ${run.conclusion || "Noch nicht abgeschlossen"}</p>
                <p><strong>Gestartet:</strong> ${new Date(run.created_at).toLocaleString("de-DE")}</p>
                <a href="${run.url}" target="_blank" rel="noopener noreferrer">
                    Workflow auf GitHub ansehen
                </a>
            </div>
        `).join("");
    }


    // Gesamtstatus des Dashboards berechnen
    const successfulSources = [
        linux.success,
        docker.success,
        github.success
    ].filter(success => success).length;

    const statusIndicator = document.getElementById("status-indicator");
    const statusText = document.getElementById("system-status-text");

    if (successfulSources === 3) {
        statusText.textContent = "Online";
        statusIndicator.className = "status-indicator online";

    } else if (successfulSources > 0) {
        statusText.textContent = "Teilweise gestört";
        statusIndicator.className = "status-indicator warning";

    } else {
        statusText.textContent = "Nicht erreichbar";
        statusIndicator.className = "status-indicator offline";
    }


    // Zeitpunkt der letzten Aktualisierung anzeigen
    document.getElementById("last-update").textContent =
        new Date().toLocaleTimeString("de-DE");
}


// Dashboard beim Laden der Seite aktualisieren
updateDashboard();

// Dashboard alle 60 Sekunden aktualisieren
setInterval(updateDashboard, 60000);
