# File: ~/mtv/pi-client/tools/generate_B_codes.py

import os
from pathlib import Path

BASE = Path.home() / "mtv" / "pi-client"

FILES = {
    "scripts/install_deps.sh": """#!/bin/bash
# File: scripts/install_deps.sh

set -e

echo "[INSTALL] Updating system…"
sudo apt-get update -y
sudo apt-get upgrade -y

echo "[INSTALL] Node.js 20…"
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

echo "[INSTALL] Chromium + codecs…"
sudo apt-get install -y chromium-browser chromium-codecs-ffmpeg

echo "[INSTALL] Fonts…"
sudo apt-get install -y fonts-noto fonts-noto-cjk fonts-freefont-ttf

echo "[INSTALL] GPU memory config…"
sudo raspi-config nonint do_memory_split 256 || true

echo "[DONE] Dependencies installed."
""",

    "scripts/build_image.sh": """#!/bin/bash
# File: scripts/build_image.sh

set -e

echo "[BUILD] Running install_deps.sh…"
bash $(dirname $0)/install_deps.sh

echo "[BUILD] Creating required dirs…"
mkdir -p ~/pi-client/logs

echo "[BUILD] Installing systemd services…"
sudo cp ~/mtv/pi-client/systemd/pi-render.service /etc/systemd/system/
sudo cp ~/mtv/pi-client/systemd/pi-mini-server.service /etc/systemd/system/

sudo systemctl daemon-reload
sudo systemctl enable pi-render.service
sudo systemctl enable pi-mini-server.service

echo "[BUILD] Enabling auto-login & kiosk shell…"
sudo raspi-config nonint do_boot_behaviour B4 || true

echo "[DONE] Pi image is now fully configured."
""",

    "scripts/reset_pairing.sh": """#!/bin/bash
# File: scripts/reset_pairing.sh

echo "[PAIRING] Removing session.json…"
rm -f ~/.pi-edge/session.json
echo "[PAIRING] Reset complete."
""",

    "systemd/pi-render.service": """# File: systemd/pi-render.service
[Unit]
Description=Pi Overlay Renderer (Chromium + Kiosk Engine)
After=network-online.target

[Service]
User=pi
Environment=DISPLAY=:0
Environment=XAUTHORITY=/home/pi/.Xauthority
WorkingDirectory=/home/pi/mtv/pi-client
ExecStart=/usr/bin/chromium-browser --noerrdialogs --kiosk file:///home/pi/mtv/pi-client/yt-kiosk/index.html --autoplay-policy=no-user-gesture-required
Restart=always
RestartSec=2

[Install]
WantedBy=graphical.target
""",

    "systemd/pi-mini-server.service": """# File: systemd/pi-mini-server.service
[Unit]
Description=Local Mini Server (Node.js Edge Services)
After=network-online.target

[Service]
User=pi
WorkingDirectory=/home/pi/mtv/pi-client/services
ExecStart=/usr/bin/node mini_server.js
Restart=always
RestartSec=2

[Install]
WantedBy=multi-user.target
"""
}


def write_files():
    for rel_path, content in FILES.items():
        full = BASE / rel_path
        full.parent.mkdir(parents=True, exist_ok=True)

        if full.exists():
            print(f"⏭️ Skipped (exists): {rel_path}")
            continue

        if full.suffix == ".sh":
            full.write_text(content.strip() + "\n")
            full.chmod(0o755)
        else:
            full.write_text(content.strip() + "\n")

        print(f"✅ Wrote: {rel_path}")


if __name__ == "__main__":
    print(f"🚀 Generating B-phase build scripts at {BASE}")
    write_files()
    print("🎉 generator_B_codes.py completed.")

