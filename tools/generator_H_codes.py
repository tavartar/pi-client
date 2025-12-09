# File: ~/mtv/pi-client/tools/generate_H_codes.py

from pathlib import Path

DOCS = Path.home() / "mtv" / "pi-client" / "docs"

def generate():
    DOCS.mkdir(parents=True, exist_ok=True)

    content = (
        "# ⏱ Raspberry Pi Boot-to-Render Lifecycle\n\n"
        "This document outlines the state machine for a Pi-based entertainment client.\n\n"
        "---\n\n"
        "## ✅ State Transitions (Mermaid)\n\n"
        "```mermaid\n"
        "stateDiagram-v2\n"
        "    [*] --> BOOTING\n"
        "    BOOTING --> PAIRING : session.json not found\n"
        "    BOOTING --> AUTO_JOIN : session.json found\n"
        "    PAIRING --> QR_WAIT\n"
        "    QR_WAIT --> ASSIGNED : paired via QR or backend\n"
        "    AUTO_JOIN --> ASSIGNED\n"
        "    ASSIGNED --> RENDERING : receives start command\n"
        "    RENDERING --> COMPLETE : session complete\n"
        "    ASSIGNED --> RESET : manual reset\n"
        "    RENDERING --> ERROR : media load fail\n"
        "    ERROR --> REBOOT : watchdog or manual\n"
        "    RESET --> PAIRING\n"
        "```\n\n"
        "---\n\n"
        "## 🔁 State Descriptions\n\n"
        "| State       | Description                                     |\n"
        "|-------------|-------------------------------------------------|\n"
        "| BOOTING     | Pi powers on, systemd units initialize          |\n"
        "| PAIRING     | No session found, enters pairing flow           |\n"
        "| QR_WAIT     | QR code displayed on-screen                     |\n"
        "| AUTO_JOIN   | Pre-bound Pi joins session via local config     |\n"
        "| ASSIGNED    | Backend has bound this Pi to a session          |\n"
        "| RENDERING   | Overlay + YouTube active                        |\n"
        "| COMPLETE    | Session done, awaiting new session              |\n"
        "| ERROR       | Failed video, WS disconnect, etc.               |\n"
        "| RESET       | Operator manually resets pairing                |\n"
        "| REBOOT      | System restart (watchdog, operator)             |\n\n"
        "---\n\n"
        "## 🔄 Restart & Recovery Behavior\n\n"
        "| Event                      | Recovery Action               |\n"
        "|---------------------------|-------------------------------|\n"
        "| WebSocket disconnect      | Exponential backoff reconnect |\n"
        "| Video load failure        | Retry, then reboot            |\n"
        "| Backend timeout           | Show 'session expired' screen |\n"
        "| Operator resets Pi        | Clears pairing, back to QR    |\n\n"
        "---\n\n"
        "## 🧪 Testing This State Machine\n\n"
        "- Simulate power-on and see `QR_WAIT` in < 20s\n"
        "- Pair via QR and transition to `ASSIGNED → RENDERING`\n"
        "- Disconnect network mid-session, Pi retries WS\n"
        "- Trigger manual reset → Pi re-enters pairing\n\n"
        "---\n\n"
        "## 🔧 systemd Entry Points\n\n"
        "| Service                  | Target State |\n"
        "|--------------------------|---------------|\n"
        "| pi-kiosk.service         | BOOTING       |\n"
        "| pi-session.service       | ASSIGNED      |\n"
        "| overlay-render.service   | RENDERING     |\n"
        "| watchdog.service         | ERROR         |\n"
    )

    output_file = DOCS / "state_machine.md"
    output_file.write_text(content)
    print(f"[OK] Boot-to-render state machine generated at: {output_file}")

if __name__ == "__main__":
    generate()

