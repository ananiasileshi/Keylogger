# Architecture Overview

```
                        ┌──────────────────────────────┐
   ATTACK SIDE (lab VM) │   Demo Keylogger (src/)       │
                        │   - keystroke_capture.py      │
                        │   - keystroke_capture_linux.py│
                        │   - non-persistent, no stealth│
                        └──────────────┬───────────────┘
                                       │ writes keystrokes.log
                                       │ (local only, no network)
                                       ▼
                        ┌──────────────────────────────┐
   DEFENSE SIDE (host)  │   Detection Stack (detection/)│
                        │   - YARA rules  (signature)    │
                        │   - Sigma rules + SIEM (event) │
                        │   - Sysmon config (telemetry)  │
                        │   - Hunting queries (behavior) │
                        └──────────────┬───────────────┘
                                       │ scan / correlate
                                       ▼
                        ┌──────────────────────────────┐
   ANALYSIS (both)      │   Experiment & Writeup         │
                        │   - run_detection_test.py      │
                        │   - results_matrix.csv         │
                        │   - evasion_categories.md      │
                        │   - thesis_outline.md          │
                        └──────────────────────────────┘
```

## Data flow
1. On the lab VM, the demo captures keystrokes to a local log (baseline artifact).
2. On the host, the YARA engine scans the artifact for signature hits.
3. Sysmon/SIEM continuously capture process, registry, and network telemetry on the host.
4. Sigma rules and hunting queries turn that telemetry into detections.
5. The test harness aggregates hits; the matrix records which detection layers fire.

## Layered detection model (the core argument of the project)
A single layer is insufficient. The project demonstrates a **defense-in-depth** story:

| Layer | Tool | Catches | Weakness |
|-------|------|---------|----------|
| Signature | YARA | Known byte patterns, our demo | Defeated by obfuscation |
| Event/behavior | Sigma + Sysmon | Masquerading, Run-key persistence, unusual spawns | Needs good config + logging |
| Hunting | SIEM queries | Beaconing, out-of-place processes | Analyst effort required |

## Technology choices
- **Python (pynput)** for the demo — readable, portable, clearly educational.
- **YARA** for signatures — industry standard, easy to test.
- **Sigma + Sysmon** — the de-facto open detection standard, maps to MITRE ATT&CK.
- **SQL hunting queries** — tool-agnostic, runnable in any SIEM.
