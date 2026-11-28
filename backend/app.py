
from flask import Flask, jsonify

from services.linux_service import get_linux_status
from services.docker_service import get_docker_status
from services.github_service import get_github_status


app = Flask(__name__)

def create_api_response(service_function, source):
    try:
        return jsonify(service_function())

    except Exception:
        app.logger.exception(
            "Fehler beim Abrufen der %s-Daten", source
        )

        return jsonify({
            "error": True,
            "message": f"Die {source}-Daten konnten nicht abgerufen werden."
        }), 503

@app.route("/api/status")
def status():
    return jsonify({
        "application": "DevOps Mission Control",
        "status": "online"
    })


@app.route("/api/linux")
def linux_status():
    return create_api_response(get_linux_status, "Linux")


@app.route("/api/docker")
def docker_status():
    return create_api_response(get_docker_status, "Docker")


@app.route("/api/github")
def github_status():
    return create_api_response(get_github_status, "GitHub")


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
