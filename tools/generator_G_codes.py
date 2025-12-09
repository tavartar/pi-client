# File: ~/mtv/pi-client/tools/generate_G_codes.py

from pathlib import Path

DOCS = Path.home() / "mtv" / "pi-client" / "docs"

def generate():
    DOCS.mkdir(parents=True, exist_ok=True)

    content = r"""
# 🛠 Raspberry Pi Client — Setup Manual

## 📦 What's in the Kit

- Raspberry Pi 5 (4GB recommended)
- USB-C Power Supply (5V 3A)
- 32GB Class 10 microSD Card (pre-flashed)
- HDMI Cable
- Plastic Case (with fan)
- Optional: USB DAC
- Optional: WiFi Dongle

---

## 🧰 Assembly & Cabling

 +--------------------+
 |      Pi Client     |
 | [  USB DAC out  ]  |
 | [ HDMI out      ]  |----> TV or Monitor
 | [ USB WiFi opt. ]  |
 +--------+-----------+
          |
     +----+----+
     | Power   |----> USB-C Power Adapter
     +---------+

- Insert SD card before powering on
- HDMI must be connected **before boot**
- USB DAC recommended for audio quality

---

## 🚀 First Boot

1. Power on the Pi  
2. Wait ~15s — TV will show pairing QR or local menu  
3. On your phone, scan the QR:


https://app.com/pair?edge_id=<PI_ID>

4. Backend will auto-bind session  
5. Pi will auto-switch to assigned YouTube + overlay  

If QR fails:
- Use **keyboard/mouse** to select “Join Session”
- Or backend can auto-assign via MAC/IP

---

## 🔄 Resetting Pairing

To reset Pi and re-pair:

sudo bash ~/pi-client/scripts/reset_pairing.sh


Or manually:

sudo rm -f /etc/pi-edge/session.json
sudo reboot


---

## 💡 LED Indicators (Optional)

| State            | HDMI | Overlay | LED Blink |
|------------------|------|---------|-----------|
| Booting          | off  | off     | slow      |
| Waiting to pair  | on   | QR/menu | pulse     |
| Paired           | on   | live    | solid     |
| Error            | on   | red box | fast blink|

---

## 🛠 Troubleshooting

| Symptom                   | Fix                                           |
|---------------------------|-----------------------------------------------|
| No HDMI output            | Check power, swap HDMI port                   |
| Audio lag                 | Use USB DAC instead of HDMI audio             |
| Not pairing               | Reboot and reset pairing file                 |
| YouTube not playing       | Ensure Pi is online and Chromium is running   |

---

## 🧪 Testing Checkpoints

- QR appears within 20 seconds  
- Audio and video sync correctly  
- `/pair-status` endpoint returns valid state  
- Player reacts to backend commands:
  - `load_video`
  - `play` / `pause`
  - `seek`  
- Overlay renders over YouTube canvas

---

## ✅ Done

This Pi is now a live rendering terminal.  
To update, re-run the image build scripts or pull latest `pi-client`.
""".strip()

    output_path = DOCS / "setup_manual.md"
    output_path.write_text(content)

    print(f"[OK] Setup manual generated at: {output_path}")

if __name__ == "__main__":
    generate()

