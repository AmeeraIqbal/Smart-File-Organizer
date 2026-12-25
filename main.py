
import argparse
import logging
import shutil
import sys
from pathlib import Path


# File categories and supported extensions
FILE_CATEGORIES = {
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"
    ],
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".ppt",
        ".pptx", ".csv", ".xlsx", ".xls"
    ],
    "Videos": [
        ".mp4", ".mkv", ".mov", ".avi"
    ],
    "Audio": [
        ".mp3", ".wav", ".aac", ".flac"
    ],
    "Archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz"
    ],
    "Code": [
        ".py", ".cpp", ".c", ".java",
        ".html", ".css", ".js"
    ]
}


# Configure logging
def setup_logging():

    log_path = Path(__file__).resolve().parent / "organizer.log"

    logging.basicConfig(
        filename=str(log_path),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )


logger = logging.getLogger("file_organizer")


# Identify file category
def get_category(extension):

    extension = extension.lower()

    for category, extensions in FILE_CATEGORIES.items():

        if extension in extensions:
            return category

    return "Others"


# Display supported categories
def show_categories():

    print("\nSUPPORTED FILE CATEGORIES")

    for category, extensions in FILE_CATEGORIES.items():

        print(f"\n{category}:")
        print(", ".join(extensions))

    print("\nOthers: Unsupported file types")


# Organize files
def organize_files(folder_path, dry_run=False):

    folder = Path(folder_path).expanduser()

    # Validate folder path
    if not folder.exists():

        print("Error: Folder does not exist.")
        logger.error("Folder does not exist: %s", folder)
        return 2

    if not folder.is_dir():

        print("Error: The provided path is not a folder.")
        logger.error("Path is not a directory: %s", folder)
        return 2

    moved_count = 0
    skipped_count = 0
    error_count = 0

    try:

        files = list(folder.iterdir())

        print("\nStarting file organization...\n")

        for file in files:

            # Skip directories and symbolic links
            if file.is_symlink() or not file.is_file():
                continue

            # Ignore the application's log file
            log_path = Path(__file__).resolve().parent / "organizer.log"

            try:
                if file.resolve() == log_path.resolve():
                    continue
            except OSError:
                pass

            category = get_category(file.suffix)

            destination = folder / category
            new_path = destination / file.name

            # Avoid overwriting existing files
            if new_path.exists():
                print(f"Skipped duplicate: {file.name}")
                logger.warning("Duplicate file skipped: %s", file)
                skipped_count += 1
                continue

            # Preview mode
            if dry_run:

                print(f"Preview: {file.name} -> {category}/")
                moved_count += 1
                continue

            try:

                destination.mkdir(exist_ok=True)

                shutil.move(str(file), str(new_path))

                print(f"Moved: {file.name} -> {category}/")

                logger.info(
                    "Moved %s to %s",
                    file.name,
                    destination
                )

                moved_count += 1

            except PermissionError:

                print(f"Permission denied: {file.name}")
                logger.exception("Permission denied: %s", file)
                error_count += 1

            except OSError as error:

                print(f"Could not move {file.name}: {error}")
                logger.exception("File movement failed: %s", file)
                error_count += 1

    except PermissionError:

        print("Error: Cannot access this folder.")
        logger.exception("Cannot access folder: %s", folder)
        return 1

    except OSError as error:

        print(f"Folder error: {error}")
        logger.exception("Folder operation failed: %s", folder)
        return 1

    # Display summary
    print("\n========== SUMMARY ==========")

    if dry_run:
        print(f"Files ready to move: {moved_count}")
        print("Preview only. No files were moved.")

    else:
        print(f"Files moved: {moved_count}")

    print(f"Files skipped: {skipped_count}")
    print(f"Errors: {error_count}")

    print("=============================")

    logger.info(
        "Completed: moved/previewed=%d, skipped=%d, errors=%d",
        moved_count,
        skipped_count,
        error_count
    )

    return 1 if error_count > 0 else 0


# Main program
def main():

    parser = argparse.ArgumentParser(
        description=(
            "Smart File Organizer: "
            "Automatically organize files by extension."
        )
    )

    parser.add_argument(
        "folder",
        nargs="?",
        type=Path,
        help="Path of the folder you want to organize"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file movements without moving files"
    )

    parser.add_argument(
        "--categories",
        action="store_true",
        help="Display supported file categories"
    )

    args = parser.parse_args()

    setup_logging()

    # Display categories
    if args.categories:

        show_categories()
        return 0

    # Require folder path
    if args.folder is None:

        parser.error("Please provide a folder path.")

    return organize_files(
        args.folder,
        dry_run=args.dry_run
    )


if __name__ == "__main__":

    try:

        sys.exit(main())

    except KeyboardInterrupt:

        print("\nProgram cancelled by user.")
        logger.warning("Program interrupted by user.")
        sys.exit(130)
