"""Create a local Python 3.12 environment and verify this checkpoint."""
from pathlib import Path
import os
import json
import subprocess
import sys
import venv

ROOT = Path(__file__).resolve().parent


def main():
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Use Python 3.12 (Windows: py -3.12 prepare.py; Ubuntu: python3.12 prepare.py).")
    spec = json.loads((ROOT / "expected.json").read_text(encoding="utf-8"))
    if spec["checkpoint"] == 0:
        # No SDK, virtual environment or network for the ordinary-Python mission.
        subprocess.run([sys.executable, "-S", str(ROOT / "probe.py")], cwd=ROOT, check=True)
        return
    environment = ROOT / ".venv"
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        venv.EnvBuilder(with_pip=True).create(environment)
    lock = ROOT / "locks" / ("windows-py312.txt" if os.name == "nt" else "ubuntu-py312.txt")
    subprocess.run([str(python), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt"), "-c", str(lock)], cwd=ROOT, check=True)
    subprocess.run([str(python), "-m", "pip", "check"], cwd=ROOT, check=True)
    subprocess.run([str(python), str(ROOT / "probe.py")], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
