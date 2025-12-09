# Pi Client Code Generators — A–H

This `tools/` directory contains standalone Python scripts that generate
all production-ready scaffolding and assets for the Raspberry Pi client
in the karaoke + game entertainment system.

Each script corresponds to a modular phase in the Pi's architecture —
from directory layout to state machines and manuals.

---

## 🔁 How to Use

To generate **all code** in one shot:

    python tools/generate_all_codes.py

Or run modules individually:

    python tools/generator_A_codes.py
    python tools/generator_B_codes.py
    ...
    python tools/generator_H_codes.py

---

## 🧱 Generators Reference

| File                      | Description                                          |
|---------------------------|------------------------------------------------------|
| generator_A_codes.py      | Generates full directory structure for `pi-client/`  |
| generator_B_codes.py      | Creates image build scripts for Pi OS setup          |
| generator_C_codes.py      | Defines WebSocket protocol schemas + examples        |
| generator_D_codes.py      | Builds overlay rendering engine skeleton (Canvas)    |
| generator_E_codes.py      | Creates Chromium kiosk + YouTube controller code     |
| generator_F_codes.py      | Outputs manufacturing-grade hardware BOM             |
| generator_G_codes.py      | Generates Markdown setup manual for testers          |
| generator_H_codes.py      | Generates boot-to-render state machine doc/diagram   |
| generator_all_codes.py    | Runs all A–H in order with summary logging           |

---

## 🧼 Notes

- Each generator writes directly into appropriate subdirectories.
- Files will not be overwritten unless manually deleted.
- Safe to re-run as needed — idempotent generation.
- All code is PR-ready and includes path comments on first line.

---

## 🛠 Troubleshooting

If you see:
> `FileNotFoundError: .../.keep`

It means a parent folder is missing — ensure the generator uses:
    file_path.parent.mkdir(parents=True, exist_ok=True)

---

## ✅ Convention

- All files and folders are relative to: `~/mtv/pi-client/`
- Markdown docs go into: `docs/`
- Scripts go into: `scripts/`
- Static assets: `assets/`, `public/`, etc.

---


