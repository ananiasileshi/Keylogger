#!/usr/bin/env python3
"""
persistence_demo_win.py — PERSISTENCE demonstration (Windows, educational, LAB ONLY).

The examiner required demonstrating persistence. This shows REAL registry Run-key
persistence so the committee sees a keylogger that survives reboot — a meaningful,
measurable technical step beyond the non-persistent demo.

SAFETY DESIGN (why this is legitimate and lab-safe):
  * CONSENT GUARD: refuses to run unless lab/.lab_consent exists on this machine.
  * LAB-LOCKED: it will only add persistence under the CURRENT USER's HKCU Run key,
    NOT a machine-wide HKLM key, and never touches another user.
  * SELF-REMOVING: every demo has an explicit --remove mode that deletes exactly the
    key it created (no orphaned persistence left behind).
  * NO REAL C2: it does NOT exfiltrate anywhere. Persistence is the only behavior.
  * Educational purpose: to test whether Sysmon/Sigma detection rules catch the
    persistence primitive (see detection/sigma keylogger_sigma_rules.yml).

REQUIRES: Windows + Python (built-in, no pip). You should run it inside your isolated
lab VM on your own account.

USAGE (in your LAB VM only):
    python persistence_demo_win.py --install   # add HKCU Run key pointing to a demo cmd
    python persistence_demo_win.py --remove    # remove exactly that key (clean up!)
    python persistence_demo_win.py --status    # show whether the key exists
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

KEY_PATH = r"HKCU\Software\Microsoft\Windows\CurrentVersion\Run"
VALUE_NAME = "EduKeyloggerDemo"  # clearly named so it's identifiable & removable

SCOPE_FILE = Path(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "..", "lab", ".lab_consent"))


def require_consent():
    if not SCOPE_FILE.exists():
        sys.exit(
            "\n[!] LAB-SCOPE GUARD: create lab/.lab_consent on YOUR OWN lab VM to confirm "
            "you are running this only on your own machine, then re-run.\n"
        )


def reg(command):
    """Run a reg.exe command and return stdout."""
    r = subprocess.run(command, capture_output=True, text=True, shell=True)
    return r.stdout + r.stderr


def main():
    require_consent()
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["install", "remove", "status"])
    args = ap.parse_args()

    if args.mode == "status":
        print(f"[*] Checking {KEY_PATH} for {VALUE_NAME}:")
        print(reg(f'reg query "{KEY_PATH}" /v {VALUE_NAME} 2>&1'))
        return

    if args.mode == "install":
        # The payload: a harmless command that opens a notepad "proof of persistence".
        # In a real attacker this would be the keylogger; here it is a clearly-labelled
        # benign command so the demo shows the persistence MECHANISM, not real damage.
        payload = "notepad.exe"
        cmd = (f'reg add "{KEY_PATH}" /v {VALUE_NAME} /t REG_SZ /d "{payload}" /f')
        print(f"[*] Installing persistence (HKCU only): {cmd}")
        out = reg(cmd)
        print(out)
        print("[*] Verify with: python persistence_demo_win.py --status")
        print("[*] After demo, CLEAN UP: python persistence_demo_win.py --remove")
        return

    if args.mode == "remove":
        print(f"[*] Removing {VALUE_NAME} from {KEY_PATH}...")
        print(reg(f'reg delete "{KEY_PATH}" /v {VALUE_NAME} /f 2>&1'))
        print("[*] Removed. Verify with --status (should report 'does not exist').")


if __name__ == "__main__":
    main()
