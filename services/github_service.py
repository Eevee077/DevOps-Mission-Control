import os
import json
import urllib.request

GITHUB_OWNER = "Eevee077"
GITHUB_REPO = "DevOps-Mission-Control"

def get_github_status():
    token = os.environ.get("GITHUB_TOKEN")

    if not token:
        raise RuntimeError("GitHub-Token wurde nicht gefunden.")

    url = (
        f"https://api.github.com/repos/"
        f"{GITHUB_OWNER}/{GITHUB_REPO}/actions/runs?per_page=10"

    )

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28"
        }
    )

    with urllib.request.urlopen(request) as response:
        data = json.loads(response.read().decode("utf-8"))

    workflow_runs = []

    for run in data["workflow_runs"]:
        workflow_runs.append({
            "name": run["name"],
            "status": run["status"],
            "conclusion": run["conclusion"],
            "branch": run["head_branch"],
            "created_at": run["created_at"],
            "url": run["html_url"]
        })

    return workflow_runs

if __name__ == "__main__":
    print(get_github_status())