#!/bin/bash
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
