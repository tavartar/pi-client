# File: ~/mtv/pi-client/tools/generate_F_codes.py

from pathlib import Path

DOCS = Path.home() / "mtv" / "pi-client" / "docs"

BOM = [
    {
        "item": "Raspberry Pi 5 (4GB)",
        "qty": 1,
        "unit_cost": 80,
        "notes": "Primary compute unit"
    },
    {
        "item": "Official Pi USB-C Power Supply (5V 3A)",
        "qty": 1,
        "unit_cost": 12,
        "notes": "Stable power required"
    },
    {
        "item": "32GB Class 10 microSD Card",
        "qty": 1,
        "unit_cost": 8,
        "notes": "System image + cache"
    },
    {
        "item": "HDMI Cable (1.5m)",
        "qty": 1,
        "unit_cost": 3,
        "notes": "Video out to TV"
    },
    {
        "item": "Plastic Case (with fan)",
        "qty": 1,
        "unit_cost": 10,
        "notes": "Enclosure + thermal"
    },
    {
        "item": "USB DAC (Basic, stereo out)",
        "qty": 1,
        "unit_cost": 15,
        "notes": "Better audio quality than HDMI"
    },
    {
        "item": "WiFi 6 USB Dongle (Optional)",
        "qty": 1,
        "unit_cost": 20,
        "notes": "For crowded WiFi environments"
    },
]

def total_cost(units: int):
    return sum(part["unit_cost"] * part["qty"] * units for part in BOM)

def generate():
    DOCS.mkdir(parents=True, exist_ok=True)
    lines = ["# 📦 Raspberry Pi Client — Hardware Bill of Materials\n"]
    lines.append("| Item | Qty | Unit Cost (USD) | Notes |")
    lines.append("|------|-----|------------------|-------|")
    for part in BOM:
        lines.append(f"| {part['item']} | {part['qty']} | ${part['unit_cost']} | {part['notes']} |")

    lines.append("\n## 💰 Estimated Total Cost by Scale")
    lines.append("| Units | Estimated Total |")
    lines.append("|--------|------------------|")
    for scale in [1, 10, 100, 1000]:
        cost = total_cost(scale)
        lines.append(f"| {scale} | ${cost:,} |")

    lines.append("\n## ✅ Notes")
    lines.append("- Costs are approximate (as of 2025 Q4)")
    lines.append("- USB DAC is highly recommended for stable audio in bar setups")
    lines.append("- WiFi dongle optional for crowded RF environments")
    lines.append("- HDMI audio usable for basic installs")

    bom_path = DOCS / "hardware_bom.md"
    bom_path.write_text("\n".join(lines))
    print(f"[OK] Hardware BOM generated at: {bom_path}")

if __name__ == "__main__":
    generate()

