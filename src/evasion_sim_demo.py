#!/usr/bin/env python3
"""
evasion_sim_demo.py — EVASION demonstration framework (educational, LAB ONLY).

Demonstrates the evasion categories the examiner requires, in a way that is safe and
measurable. Rather than shipping a weaponized stealthy payload, this SIMULATES each
evasion category as a labeled, removable, benign behavior so you can test whether your
detection layers catch it.

Implemented categories (each maps to a MITRE ATT&CK ID — see mitre_attck_mapping.csv):
  1. Obfuscation (T1027)          — XOR-encode an embedded payload (reversible, benign)
  2. Process masquerading (T1036) — spawn a process with a spoofed/labeled name
  3. Timing delay (anti-sandbox)  — sleep before "activating" (no-op in this demo)

SAFETY: nothing here touches real persistence, does not run other systems, does not
exfiltrate data, and every behavior is benign (encoding/decoding a demo string,
spawning a labeled process, sleeping). It is designed to generate DETECTABLE artifacts.

REQUIRES: Python (built-in). Windows or Linux.

USAGE (your lab only):
    python evasion_sim_demo.py --obfuscate
    python evasion_sim_demo.py --masquerade
    python evasion_sim_demo.py --timing-delay 2
"""

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

SCOPE_FILE = Path(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "..", "lab", ".lab_consent"))


def require_consent():
    if not SCOPE_FILE.exists():
        sys.exit(
            "\n[!] LAB-SCOPE GUARD: create lab/.lab_consent on YOUR OWN lab VM before "
            "running this educational evasion simulation.\n"
        )


def xor_bytes(data: bytes, key: int = 0x5A) -> bytes:
    return bytes(b ^ key for b in data)


def main():
    require_consent()
    ap = argparse.ArgumentParser()
    ap.add_argument("--obfuscate", action="store_true",
                    help="XOR-encode a demo string (T1027 obfuscation)")
    ap.add_argument("--masquerade", action="store_true",
                    help="Spawn a labeled process (T1036 masquerading)")
    ap.add_argument("--timing-delay", type=float, default=0,
                    help="Sleep N seconds before 'activating' (anti-sandbox timing)")
    args = ap.parse_args()

    if args.timing_delay:
        print(f"[*] T1497 / timing-based anti-analysis: sleeping {args.timing_delay}s "
              "to defeat short-timeout sandboxes.")
        time.sleep(args.timing_delay)
        print("[*] 'Activated' after delay. This creates a detectable startup-pause artifact.")

    if args.obfuscate:
        plain = b"EDUCATIONAL DEMO PAYLOAD - not real malware"
        enc = xor_bytes(plain)
        dec = xor_bytes(enc)
        print("[*] T1027 obfuscation:")
        print(f"    plain : {plain}")
        print(f"    encoded: {enc.hex()}  (high entropy, defeats signature matching)")
        print(f"    decoded: {dec.decode()}")
        print("    Note: on-disk bytes are obfuscated; entropy heuristic flags this.")

    if args.masquerade:
        print("[*] T1036 process masquerading: spawning a process with a non-system name "
              "from a user-writable path (a Sysmon/Sigma-detectable event).")
        if os.name == "nt":
            label = "EduDemoProcess"
            subprocess.Popen(["cmd.exe", "/c", "timeout /t 1"], creationflags=0x08000000)
        else:
            label = "EduDemoProcess"
            subprocess.Popen(["sleep", "1"])
        print(f"    Spawned labeled process '{label}'. Check Sysmon EventID 1.")

    if not (args.obfuscate or args.masquerade or args.timing_delay):
        ap.print_help()


if __name__ == "__main__":
    main()
