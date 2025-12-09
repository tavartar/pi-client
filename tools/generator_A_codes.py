# File: ~/mtv/pi-client/tools/generate_A_codes.py

import os
from pathlib import Path

BASE_DIR = Path.home() / "mtv" / "pi-client"
STRUCTURE = {
    "overlay-engine": [
        "__init__.py",
        "scenes.py",
        "renderer.py",
        "README.txt"
    ],
    "yt-kiosk": [
        "index.html",
        "player_bridge.js",
        "README.txt"
    ],
    "pairing": [
        "pairing_state.py",
        "qr_generator.py",
        "tv_menu.py",
        "README.txt"
    ],
    "services": [
        "mini_server.py",
        "health_routes.py",
        "pair_status.py",
        "README.txt"
    ],
    "assets": [
        "fonts/.keep",
        "images/.keep",
        "README.txt"
    ],
    "systemd": [
        "pi-render.service",
        "pi-mini-server.service",
        "README.txt"
    ],
    "scripts": [
        "build_image.sh",
        "reset_pairing.sh",
        "install_deps.sh",
        "README.txt"
    ],
    ".": [
        ".gitignore",
        "README.txt"
    ]
}


def make_structure():
    BASE_DIR = Path(__file__).resolve().parent.parent

    folders = [
        'assets/images',
        'assets/fonts',
        'data/raw',
        'data/processed'
    ]

    for folder in folders:
        folder_path = BASE_DIR / folder
        folder_path.mkdir(parents=True, exist_ok=True)

    # Create .keep files if needed
    keep_files = [
        BASE_DIR / 'assets/fonts/.keep',
        BASE_DIR / 'data/raw/.keep',
        BASE_DIR / 'data/processed/.keep'
    ]

    for file_path in keep_files:
        file_path.parent.mkdir(parents=True, exist_ok=True)  # Ensure folder exists
        file_path.touch()  # Create empty file


if __name__ == "__main__":
    print(f"Generating directory structure at: {BASE_DIR}")
    make_structure()
    print("Structure generated.")

