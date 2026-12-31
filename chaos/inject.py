"""Usage: python chaos/inject.py redis_down | app_crash | bad_host"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def dc(*args):
    subprocess.run(["docker", "compose", *args], cwd=ROOT, check=True)


def bad_host():
    path = ROOT / "config" / "app.json"
    cfg = json.loads(path.read_text())
    cfg["redis_host"] = "redis-wrong"
    path.write_text(json.dumps(cfg))
    dc("restart", "api")


FAULTS = {
    "redis_down": lambda: dc("stop", "redis"),
    "app_crash": lambda: dc("kill", "api"),
    "bad_host": bad_host,
}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in FAULTS:
        sys.exit(__doc__)
    FAULTS[sys.argv[1]]()
