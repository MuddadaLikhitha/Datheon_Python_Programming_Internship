import os
import shutil
from pathlib import Path
EXTENSION_MAP = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".svg": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",

    # Code
    ".py": "Code",
    ".java": "Code",
    ".c": "Code",
    ".cpp": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code"
}
def organize_directory(directory):
    folder = Path(directory)

    if not folder.exists():
        print("Error: The specified folder does not exist.")
        return

    if not folder.is_dir():
        print("Error: The specified path is not a directory.")
        return

    print(f"\nOrganizing folder: {folder}")
    total_files = 0
    moved_files = 0
    skipped_files = 0
    errors = 0

    with os.scandir(folder) as entries:
        for entry in entries:
            if entry.is_file(follow_symlinks=False):
                total_files += 1
                print(f"Found file: {entry.name}")
                file_extension = Path(entry.name).suffix.lower()

                category = EXTENSION_MAP.get(file_extension)

                if category is None:
                    skipped_files += 1
                    print(f"Skipped: {entry.name} (Unknown file type)")
                    continue

                destination_folder = folder / category
                destination_folder.mkdir(exist_ok=True)
                destination_path = destination_folder / entry.name

                counter = 1

                while destination_path.exists():
                    new_name = (
                        f"{Path(entry.name).stem}_{counter}"
                        f"{Path(entry.name).suffix}"
                    )
                    destination_path = destination_folder / new_name
                    counter += 1
                try:
                    shutil.move(str(entry.path), str(destination_path))
                    moved_files += 1
                    print(f"Moved: {entry.name} -> {category}/{destination_path.name}")

                except FileExistsError:
                    errors += 1
                    print(f"Error: File already exists - {entry.name}")

                except PermissionError:
                    errors += 1
                    print(f"Permission denied: {entry.name}")

                except OSError as error:
                    errors += 1
                    print(f"Could not move {entry.name}: {error}")
    print("\n" + "=" * 45)
    print("       FILE ORGANIZATION SUMMARY")
    print("=" * 45)

    print(f"Total files found   : {total_files}")
    print(f"Files moved         : {moved_files}")
    print(f"Files skipped       : {skipped_files}")
    print(f"Errors encountered  : {errors}")

    print("=" * 45)
    print("Organization completed!")
if __name__ == "__main__":
    target_directory = input(
        "\nEnter the folder path to organize: "
    ).strip().strip('"')

    organize_directory(target_directory)