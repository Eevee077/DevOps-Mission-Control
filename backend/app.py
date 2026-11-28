
from flask import Flask, jsonify

from services.linux_service import get_linux_status
from services.docker_service import get_docker_status
from services.github_service import get_github_status


app = Flask(__name__)


@app.route("/api/status")
def status():
    return jsonify({
        "application": "DevOps Mission Control",
        "status": "online"
    })


@app.route("/api/linux")
def linux_status():
    return jsonify(get_linux_status())


@app.route("/api/docker")
def docker_status():
    return jsonify(get_docker_status())


@app.route("/api/github")
def github_status():
    return jsonify(get_github_status())


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
