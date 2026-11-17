"""
Download the two public datasets into data/raw/.

Run from the repo root:
    python scripts/download_data.py

What it does:
    1. Clones the myBPmyLife repository (primary dataset) into data/raw/MRT_myBPmyLife
    2. Unzips Data_MRT.zip into data/raw/myBPmyLife/
    3. Clones the HeartSteps V1 repository (backup dataset) into data/raw/HeartStepsV1

The data is NOT committed to our repo (see .gitignore). Anyone can re-create it
by running this script.
"""

# pathlib.Path is an object that represents a file or folder path.
# It lets us join paths with "/" instead of gluing strings together.
from pathlib import Path

# subprocess lets Python run a command-line program (here: git).
import subprocess

# zipfile reads .zip archives.
import zipfile


# Path(__file__) is this script's own location. .resolve() makes it absolute.
# .parent goes up one folder (scripts/), .parent again goes to the repo root.
REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "raw"

MYBPMYLIFE_URL = "https://github.com/WIRED-L-um/MRT_myBPmyLife.git"
HEARTSTEPS_URL = "https://github.com/klasnja/HeartStepsV1.git"


def clone_repository(url, destination):
    """Clone a GitHub repository into `destination`, unless it is already there."""
    if destination.exists():
        print(f"Already downloaded: {destination}")
        return

    print(f"Cloning {url} ...")
    # --depth 1 downloads only the latest version (faster, smaller).
    subprocess.run(
        args=["git", "clone", "--depth", "1", url, str(destination)],
        check=True,  # raise an error if git fails, instead of silently continuing
    )


def unzip_mybpmylife(source_folder, output_folder):
    """Extract the two CSV files from Data_MRT.zip into `output_folder`."""
    zip_path = source_folder / "Data_MRT.zip"
    output_folder.mkdir(parents=True, exist_ok=True)

    # "with" opens the zip and closes it automatically when the block ends.
    with zipfile.ZipFile(file=zip_path, mode="r") as archive:
        for member_name in archive.namelist():
            # Skip macOS junk files and folders that came along in the zip.
            is_mac_junk = member_name.startswith("__MACOSX") or member_name.endswith(".DS_Store")
            is_csv = member_name.endswith(".csv")
            if is_mac_junk or not is_csv:
                continue

            # Path(...).name keeps only the file name, e.g. "MRT Data.csv"
            file_name = Path(member_name).name
            target_path = output_folder / file_name
            target_path.write_bytes(archive.read(name=member_name))
            print(f"Extracted {file_name}")


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    mybp_repo = RAW_DIR / "MRT_myBPmyLife"
    clone_repository(url=MYBPMYLIFE_URL, destination=mybp_repo)
    unzip_mybpmylife(source_folder=mybp_repo, output_folder=RAW_DIR / "myBPmyLife")

    clone_repository(url=HEARTSTEPS_URL, destination=RAW_DIR / "HeartStepsV1")

    print("Done. Data is in data/raw/")


# This block only runs when you call the file directly (python scripts/download_data.py),
# not when another file imports it.
if __name__ == "__main__":
    main()
