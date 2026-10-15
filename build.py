#!/usr/bin/env python3

from pathlib import Path
import os
import PyInstaller.__main__

ROOT = Path(__file__).resolve().parent
ASSET_LIST = ROOT / "asset_folders.txt"

if not ASSET_LIST.exists():
    raise Exception(f"Missing asset list: {ASSET_LIST}")

args = [ str(ROOT / "main.py"), "--name=WFC", "--onefile", "--windowed", "--noconfirm", "--noconsole", "--clean" ]

for line in ASSET_LIST.read_text(encoding="utf-8").splitlines():
    if not (folder := line.strip().rstrip("/")):
        continue

    source = ROOT / folder

    if not source.is_dir():
        raise Exception(f"Asset folder not found: {source}")

    separator = ";" if os.name == "nt" else ":"
    args.append(f"--add-data={source}{separator}{folder}")

PyInstaller.__main__.run(args)