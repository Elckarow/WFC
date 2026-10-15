from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT_FILE = ROOT / "asset_folders.txt"

ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp",
    ".ogg", ".mp3", ".wav", ".flac",
    ".ttf", ".otf",
    ".json", ".tmx", ".tsx",
    ".mp4", ".webm",
    ".atlas", ".plist",
}

IGNORED_DIRS = {"__pycache__", ".git", ".venv", "venv", "node_modules", "build", "dist"}

def scan_for_asset_folders():
    asset_folders = set()

    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue

        if any(map(IGNORED_DIRS.__contains__, path.relative_to(ROOT).parts)):
            continue

        if path.suffix.lower() in ASSET_EXTENSIONS:
            asset_folders.add(path.parent)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for folder in sorted(asset_folders):
            relative_path = folder.relative_to(ROOT)
            file.write(f"{relative_path.as_posix()}/\n")

    print(f"Found {len(asset_folders)} asset folder(s).")
    print(f"Saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    scan_for_asset_folders()