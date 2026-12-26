"""Run the whole project: prepare the environment, then run every step."""

import subprocess
import sys
from pathlib import Path

from scripts import setup_env

ROOT = Path(__file__).resolve().parent

# Scripts to run, in order
STEPS = [
    "download_data.py",
    "build_dataset.py",
]


def run_step(script: str) -> None:
    """Run a script inside .venv and stop if it fails."""
    print(f"\n==> {script}", flush=True)
    command = [str(setup_env.VENV_PYTHON), str(ROOT / "scripts" / script)]
    if subprocess.run(command, cwd=ROOT).returncode != 0:
        sys.exit(f"\nStopped: {script} failed.")


def main() -> None:
    print("==> setup_env.py", flush=True)
    setup_env.main()

    for script in STEPS:
        run_step(script)

    print("\nAll steps completed.")


if __name__ == "__main__":
    main()
