"""Create the virtual environment and install the Python dependencies."""

import os
import shutil
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIREMENTS = ROOT / "requirements.txt"
MIN_PYTHON = (3, 11)

VENV_DIR = ROOT / ".venv"
VENV_PYTHON = VENV_DIR / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

# Copy of the requirements that were last installed into .venv
INSTALLED = VENV_DIR / "installed-requirements.txt"


def is_ready() -> bool:
    """Check that .venv exists and matches requirements.txt."""
    return (
        VENV_PYTHON.exists()
        and INSTALLED.exists()
        and INSTALLED.read_bytes() == REQUIREMENTS.read_bytes()
    )


def create_venv() -> None:
    """Create .venv, or stop if the current Python is too old."""
    if sys.version_info < MIN_PYTHON:
        sys.exit(
            f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer is required, "
            f"but this is Python {sys.version_info[0]}.{sys.version_info[1]}."
        )
    print("Creating virtual environment: .venv", flush=True)
    venv.create(VENV_DIR, with_pip=True)


def install_requirements() -> None:
    """Install requirements.txt into .venv and record what was installed."""
    print("Installing dependencies.", flush=True)
    result = subprocess.run(
        [str(VENV_PYTHON), "-m", "pip", "install", "-r", str(REQUIREMENTS)]
    )
    if result.returncode != 0:
        sys.exit("Failed to install dependencies.")
    shutil.copyfile(REQUIREMENTS, INSTALLED)


def main() -> None:
    if is_ready():
        print("Environment is ready.")
        return

    if not VENV_PYTHON.exists():
        create_venv()
    install_requirements()
    print("Environment is ready.")


if __name__ == "__main__":
    main()
