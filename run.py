"""Run the whole project: prepare the environment, then run every step."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"
REQUIREMENTS = ROOT / "requirements.txt"
VENV_DIR = ROOT / ".venv"
VENV_PYTHON = VENV_DIR / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

# Copy of the requirements that were last installed into .venv
INSTALLED = VENV_DIR / "installed-requirements.txt"


def run(python: Path, script: str) -> None:
    """Run a script and stop the pipeline if it fails."""
    print(f"\n==> {script}", flush=True)
    result = subprocess.run([str(python), str(SCRIPTS / script)], cwd=ROOT)
    if result.returncode != 0:
        sys.exit(f"\nStopped: {script} failed.")


def environment_is_ready() -> bool:
    """Check that .venv exists and matches requirements.txt."""
    return (
        VENV_PYTHON.exists()
        and INSTALLED.exists()
        and INSTALLED.read_bytes() == REQUIREMENTS.read_bytes()
    )


def main() -> None:
    if environment_is_ready():
        print("Environment is ready.")
    else:
        run(Path(sys.executable), "setup_env.py")
        shutil.copyfile(REQUIREMENTS, INSTALLED)

    run(VENV_PYTHON, "download_data.py")

    print("\nAll steps completed.")


if __name__ == "__main__":
    main()
