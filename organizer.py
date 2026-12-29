import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Belgeler": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv", ".md"},
    "Gorseller": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Videolar": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Sesler": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Arsivler": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Kodlar": {".py", ".js", ".ts", ".html", ".css", ".json", ".cpp", ".c", ".java"},
    "Kurulumlar": {".exe", ".msi", ".apk", ".iso", ".deb"},
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Diger"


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
        print(f"Hata: '{target_dir}' geçerli bir klasör değil.")
        return

    script_path = Path(__file__).resolve()
    moved_count = 0

    for item in target_dir.iterdir():
        # Alt klasörleri, gizli dosyaları ve bu script'in kendisini atla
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
            print(f"Taşındı: {item.name} -> {category}/{dest_path.name}")

        moved_count += 1

    action = "taşınacak" if dry_run else "taşındı"
    print(f"\nToplam {moved_count} dosya {action}.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Belirtilen klasördeki dosyaları uzantılarına göre kategorilere ayırır."
    )
    parser.add_argument(
        "path",
        type=str,
        help="Düzenlenecek klasörün yolu (ör: ~/Downloads)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Dosyaları taşımadan önce nelerin nereye gideceğini önizler.",
    )
    args = parser.parse_args()

    organize_folder(Path(args.path).expanduser().resolve(), dry_run=args.dry_run)


if __name__ == "__main__":
    main()
