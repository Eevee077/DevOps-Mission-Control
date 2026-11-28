
import platform
import os

def get_linux_status():
    return {
        "hostname": os.environ.get("HOST_HOSTNAME", platform.node()),
        "system": platform.system(),
        "release": platform.release(),
        "architecture": platform.machine(),
    }