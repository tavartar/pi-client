# File: ~/mtv/pi-client/tools/generate_all_codes.py

import subprocess
from pathlib import Path

TOOLS_DIR = Path.home() / "mtv" / "pi-client" / "tools"

GENERATORS = [
    "generate_A_codes.py",
    "generate_B_codes.py",
    "generate_C_codes.py",
    "generate_D_codes.py",
    "generate_E_codes.py",
    "generate_F_codes.py",
    "generate_G_codes.py",
    "generate_H_codes.py",  # This is now the renamed H module
]

def run_generator(script_name):
    script_path = TOOLS_DIR / script_name
    if not script_path.exists():
        print(f"[WARN] Skipping missing: {script_path.name}")
        return False
    try:
        print(f"[RUN] {script_path.name}")
        subprocess.run(["python", str(script_path)], check=True)
        print(f"[OK]  Completed: {script_path.name}\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERR] Failed: {script_path.name} — {e}")
        return False

def main():
    print("=== Pi Client Code Generator (A–H) ===\n")
    success_count = 0

    for gen in GENERATORS:
        if run_generator(gen):
            success_count += 1

    print(f"\n=== Generation Summary ===")
    print(f"{success_count}/{len(GENERATORS)} generators completed successfully.")

    if success_count == len(GENERATORS):
        print("[ALL ✅] All generator modules executed.")
    else:
        print("[PARTIAL ⚠️] Some generators failed or are missing.")

if __name__ == "__main__":
    main()

