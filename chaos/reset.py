import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
shutil.copyfile(ROOT / "config" / "app.good.json", ROOT / "config" / "app.json")
subprocess.run(["docker", "compose", "up", "-d"], cwd=ROOT, check=True)
subprocess.run(["docker", "compose", "restart", "api"], cwd=ROOT, check=True)
