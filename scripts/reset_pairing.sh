#!/bin/bash
# File: scripts/reset_pairing.sh

echo "[PAIRING] Removing session.json…"
rm -f ~/.pi-edge/session.json
echo "[PAIRING] Reset complete."
