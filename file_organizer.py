import argparse
from pathlib import Path
import shutil

def get_destination_folder(file):
    extension = file.suffix.lower()
    if extension in [".jpg", ".jpeg", ".png"]:
        return "images"
    if extension:
        return extension.lstrip(".")
    return "no extension"

def organize_files(directory, dry_run=False):
    directory = Path(directory).resolve()
    if not directory.is_dir():
        print(f"Error: the directory does not exist: {directory}")
        return
    
    moved = 0
    skipped = 0
    folders_created = 0
    planned_moves = 0
    planned_folders = set()

    for file in sorted(directory.glob("*")):
        if not file.is_file():
            continue
        folder_name = get_destination_folder(file)
        destination_folder = directory/folder_name

        if file.parent == destination_folder:
            print(f"Skipping (already organized): {file.name}")
            skipped += 1
            continue

        destination = destination_folder / file.name

        if destination.exists():
            print(f"Skipping (file already exists): {destination}")
            skipped += 1
            continue
        if dry_run:
            print(f"{file} -> {destination}")
            planned_moves += 1

            if not destination_folder.exists():
                planned_folders.add(destination_folder)
            continue

        folder_existed = destination_folder.exists()
        destination_folder.mkdir(
            parents=True,
            exist_ok=True
        )
        if not folder_existed:
            folders_created += 1

        shutil.move(str(file), str(destination))
        moved += 1
    print("\n****** SUMMARY ******")
    print(f"Files moved: {moved}")
    print(f"Files skipped: {skipped}")
    print(f"Folders created: {folders_created}")

    if dry_run:
        print(f"Files that would be moved: {planned_moves}")
        print(f"Folders that would be created: {len(planned_folders)}")
        print("Dry run was complete. No files were changed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organize files into folders based on file extensions."
    )
    parser.add_argument(
        "directory",
        help="Directory containing the files to organize"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file movements without changing anything"
    )
    args = parser.parse_args()

    organize_files(
        args.directory,
        dry_run=args.dry_run
    )