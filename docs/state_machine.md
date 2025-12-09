# ⏱ Raspberry Pi Boot-to-Render Lifecycle

This document outlines the state machine for a Pi-based entertainment client.

---

## ✅ State Transitions (Mermaid)

```mermaid
stateDiagram-v2
    [*] --> BOOTING
    BOOTING --> PAIRING : session.json not found
    BOOTING --> AUTO_JOIN : session.json found
    PAIRING --> QR_WAIT
    QR_WAIT --> ASSIGNED : paired via QR or backend
    AUTO_JOIN --> ASSIGNED
    ASSIGNED --> RENDERING : receives start command
    RENDERING --> COMPLETE : session complete
    ASSIGNED --> RESET : manual reset
    RENDERING --> ERROR : media load fail
    ERROR --> REBOOT : watchdog or manual
    RESET --> PAIRING
```

---

## 🔁 State Descriptions

| State       | Description                                     |
|-------------|-------------------------------------------------|
| BOOTING     | Pi powers on, systemd units initialize          |
| PAIRING     | No session found, enters pairing flow           |
| QR_WAIT     | QR code displayed on-screen                     |
| AUTO_JOIN   | Pre-bound Pi joins session via local config     |
| ASSIGNED    | Backend has bound this Pi to a session          |
| RENDERING   | Overlay + YouTube active                        |
| COMPLETE    | Session done, awaiting new session              |
| ERROR       | Failed video, WS disconnect, etc.               |
| RESET       | Operator manually resets pairing                |
| REBOOT      | System restart (watchdog, operator)             |

---

## 🔄 Restart & Recovery Behavior

| Event                      | Recovery Action               |
|---------------------------|-------------------------------|
| WebSocket disconnect      | Exponential backoff reconnect |
| Video load failure        | Retry, then reboot            |
| Backend timeout           | Show 'session expired' screen |
| Operator resets Pi        | Clears pairing, back to QR    |

---

## 🧪 Testing This State Machine

- Simulate power-on and see `QR_WAIT` in < 20s
- Pair via QR and transition to `ASSIGNED → RENDERING`
- Disconnect network mid-session, Pi retries WS
- Trigger manual reset → Pi re-enters pairing

---

## 🔧 systemd Entry Points

| Service                  | Target State |
|--------------------------|---------------|
| pi-kiosk.service         | BOOTING       |
| pi-session.service       | ASSIGNED      |
| overlay-render.service   | RENDERING     |
| watchdog.service         | ERROR         |
