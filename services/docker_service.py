import subprocess
import json

def get_docker_status():
    result = subprocess.run(
        [
            "docker",
            "ps",
            "-a",
            "--format",
            "{{json .}}"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    containers = []

    for line in result.stdout.splitlines():
        containers.append(json.loads(line))

    return containers

if __name__ == "__main__":
    print(get_docker_status())