
from flask import Flask, jsonify, render_template
from services.linux_service import get_linux_status
from services.docker_service import get_docker_status
from services.github_service import get_github_status

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="../frontend",
    static_url_path="/static"
)


@app.route("/")
def index():
    return render_template("index.html")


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
def github_staus():
    return jsonify(get_github_status())

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
