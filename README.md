# Smart File Organizer

A lightweight, zero-dependency Python CLI tool that automatically organizes messy directories (like `Downloads`) into categorized subfolders based on file extensions.

## Features
- Zero external dependencies (uses only Python standard library)
- Safe `--dry-run` mode to preview changes before moving files
- Automatically handles filename collisions (appends `_1`, `_2`, etc.)
- Skips hidden files, subfolders, and the script itself

## Usage

Preview changes without moving any files:
```bash
python organizer.py ~/Downloads --dry-run
```

Organize the folder:
```bash
python organizer.py ~/Downloads
```

## Categories
- `Documents`: `.pdf`, `.docx`, `.doc`, `.txt`, `.xlsx`, `.pptx`, `.csv`, `.md`
- `Images`: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg`, `.bmp`
- `Videos`: `.mp4`, `.mkv`, `.avi`, `.mov`, `.webm`
- `Audio`: `.mp3`, `.wav`, `.flac`, `.ogg`, `.m4a`
- `Archives`: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
- `Code`: `.py`, `.js`, `.ts`, `.html`, `.css`, `.json`, `.cpp`, `.c`, `.java`
- `Installers`: `.exe`, `.msi`, `.apk`, `.iso`, `.deb`
- `Others`: everything else

## License
MIT
