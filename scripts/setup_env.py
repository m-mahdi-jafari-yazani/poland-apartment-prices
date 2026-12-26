"""Create the virtual environment and install the Python dependencies."""

import os
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV_DIR = ROOT / ".venv"
REQUIREMENTS = ROOT / "requirements.txt"
MIN_PYTHON = (3, 11)

if os.name == "nt":
    VENV_PYTHON = VENV_DIR / "Scripts" / "python.exe"
    ACTIVATE = r".venv\Scripts\activate"
else:
    VENV_PYTHON = VENV_DIR / "bin" / "python"
    ACTIVATE = "source .venv/bin/activate"


def main() -> None:
    if VENV_PYTHON.exists():
        print("Virtual environment already exists: .venv")
    else:
        if sys.version_info < MIN_PYTHON:
            sys.exit(
                f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer is required, "
                f"but this is Python {sys.version_info[0]}.{sys.version_info[1]}."
            )
        print("Creating virtual environment: .venv")
        venv.create(VENV_DIR, with_pip=True)

    result = subprocess.run(
        [str(VENV_PYTHON), "-m", "pip", "install", "-r", str(REQUIREMENTS)]
    )
    if result.returncode != 0:
        sys.exit("Failed to install dependencies.")

    print(f"\nSetup complete. Activate the environment with:\n  {ACTIVATE}")


if __name__ == "__main__":
    main()
