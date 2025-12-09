#!/bin/bash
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
