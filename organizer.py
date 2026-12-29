import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv", ".md"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".cpp", ".c", ".java"},
    "Installers": {".exe", ".msi", ".apk", ".iso", ".deb"},
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def get_unique_destination(dest_dir: Path, filename: str) -> Path:
    dest = dest_dir / filename
    if not dest.exists():
        return dest

    stem = Path(filename).stem
    suffix = Path(filename).suffix
    counter = 1
    while True:
        candidate = dest_dir / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(target_dir: Path, dry_run: bool = False) -> None:
    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Error: '{target_dir}' is not a valid directory.")
        return

    script_path = Path(__file__).resolve()
    moved_count = 0

    for item in target_dir.iterdir():
        # Skip subfolders, hidden files, and this script itself
        if not item.is_file() or item.name.startswith(".") or item.resolve() == script_path:
            continue

        category = get_category(item.suffix)
        dest_dir = target_dir / category
        dest_path = get_unique_destination(dest_dir, item.name)

        if dry_run:
            print(f"[DRY-RUN] {item.name} -> {category}/{dest_path.name}")
        else:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))
            print(f"Moved: {item.name} -> {category}/{dest_path.name}")

        moved_count += 1

    action = "would be moved" if dry_run else "moved"
    print(f"\nTotal: {moved_count} files {action}.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organizes files in the specified directory into categorized subfolders based on file extensions."
    )
    parser.add_argument(
        "path",
        type=str,
        help="Path to the directory to organize (e.g., ~/Downloads)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files.",
    )
    args = parser.parse_args()

    organize_folder(Path(args.path).expanduser().resolve(), dry_run=args.dry_run)


if __name__ == "__main__":
    main()
