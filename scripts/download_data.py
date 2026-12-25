"""Download the raw dataset from Kaggle and verify its SHA-256 checksum."""

import hashlib
import shutil
import sys
from pathlib import Path

import kagglehub

# The version is pinned so that the checksum always matches
DATASET = "krzysztofjamroz/apartment-prices-in-poland/versions/9"
FILE_NAME = "apartments_pl_2024_06.csv"
SHA256 = "105eed95c5efd3fad4d7c4269ba3f9228aa83d8f7f01dbc870c7bf1219284847"

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "data" / "raw" / FILE_NAME


def is_valid(path: Path) -> bool:
    """Check that the file exists and matches the expected checksum."""
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == SHA256


def main() -> None:
    if is_valid(TARGET):
        print("Dataset is ready (checksum OK).")
        return

    if TARGET.exists():
        print("Dataset has changed. Downloading it again.")
    else:
        print("Dataset not found. Downloading it.")

    # force_download skips the local kagglehub cache
    downloaded = Path(
        kagglehub.dataset_download(DATASET, path=FILE_NAME, force_download=True)
    )
    if not is_valid(downloaded):
        sys.exit("The downloaded file does not match the expected checksum.")

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(downloaded, TARGET)
    print(f"Saved: {TARGET.relative_to(ROOT)} (checksum OK)")


if __name__ == "__main__":
    main()
