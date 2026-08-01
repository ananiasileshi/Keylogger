# Keylogger with Detection Bypass Analysis

> Educational graduate project — an offensive/defensive research build.
> Build keystroke-capture variants, build a layered detection stack, and **measure**
> which evasion techniques defeat which detection layers.

**Status:** Expanded to address full committee feedback (quantitative metrics, multiple
implementations, layered detection, MITRE mapping, full documentation).

---

## ⚠️ ETHICS & LEGAL SCOPE — READ FIRST
- Run **ONLY on your own machines / isolated lab VMs**. Never deploy on any device you
  do not own, and never without explicit written consent.
- Keep the lab **disconnected**. Use throw-away VMs with snapshots.
- **Never publish weaponized payloads.** Variants here are intentionally limited,
  non-persistent, consent-guarded.
- Frame everything around **detection & defense**. Installing a keylogger on someone
  else's device is a **criminal offense**; this project's legitimacy rests entirely on
  consent + lab isolation + defensive purpose.

---

## What the committee asked for → where it lives
| Committee item | Where |
|----------------|-------|
| Multiple implementations (user/kernel/browser) | `src/` (user-polling, user-hook, browser) + kernel in `docs/threat_model.md` |
| Evasion techniques | `analysis/evasion_categories.md` + `samples/malicious/` |
| Behavioral detection | `detection/behavioral/behavioral_rules.md` + `typing_pattern_analysis.py` |
| Memory forensics | `detection/memory/memory_forensics.md` |
| Network/C2 detection | `detection/network/c2_beacon_detection.py` |
| Timeline/typing anomaly | `detection/behavioral/typing_pattern_analysis.py` |
| Quantitative metrics | `analysis/metrics_harness.py` + `analysis/RESULTS.md` |
| Commercial tool comparison | framework in `docs/future_work.md` |
| MITRE ATT&CK mapping | `analysis/mitre_attck_mapping.csv` |
| Cost-benefit analysis | `docs/cost_benefit.md` |
| Literature review | `docs/literature_review.md` |
| Threat model | `docs/threat_model.md` |
| Limitations | `docs/limitations.md` |
| Future work | `docs/future_work.md` |
| Visualizations | `analysis/figures/*.png`, `detection/behavioral/figures/timeline_activity.png` |
| Executive summary | `docs/executive_summary.md` |

---

## Directory layout
```
keylogger-project/
├── README.md
├── RUN_DEMO.bat                 # one-click Windows live-capture launcher
├── src/                         # multiple keylogger implementations (educational)
│   ├── keylogger_win_demo.py    #   user-level: GetAsyncKeyState polling
│   ├── hook_keylogger_win.py    #   user-level: SetWindowsHookEx low-level hook
│   └── browser_keylogger_demo.py#   browser: injected form-capture script
├── samples/                     # labeled dataset for the metrics experiment
│   ├── malicious/               #   keylogger variants
│   └── benign/                  #   control files
├── detection/                   # the layered detection stack
│   ├── yara/                    #   static signatures
│   ├── sigma/                   #   SIEM behavioral rules
│   ├── sysmon/                  #   telemetry config
│   ├── behavioral/              #   typing-pattern/timeline analysis
│   ├── network/                 #   C2 beacon detection
│   ├── memory/                  #   Volatility memory forensics guide
│   └── hunting/                 #   SIEM hunting queries
├── analysis/                    # the research/measurement engine
│   ├── metrics_harness.py       #   computes TPR/FPR/bypass% (REAL numbers)
│   ├── metrics_results.json     #   current run output
│   ├── RESULTS.md               #   results writeup + thesis takeaway
│   ├── generate_visualizations.py
│   ├── figures/                 #   charts
│   ├── evasion_categories.md    #   6 evasion categories + template
│   ├── results_matrix.csv
│   └── mitre_attck_mapping.csv
├── docs/                        # the full writeup
│   ├── thesis_outline.md, architecture.md, ethics.md
│   ├── executive_summary.md, threat_model.md, limitations.md, future_work.md
│   ├── literature_review.md, cost_benefit.md
│   └── architecture.md, ethics.md
└── lab/                         # lab setup + consent marker
```

---

## Quick start (Lab VM / your own machine only)
```bash
# Windows live-capture demo (works with NO pip installs — built-in Windows APIs):
python src/keylogger_win_demo.py
# or double-click RUN_DEMO.bat

# Browser-based variant (needs flask):
python src/browser_keylogger_demo.py   # open http://127.0.0.1:5050

# Generate your quantitative metrics:
python analysis/metrics_harness.py --samples-dir samples --show
python analysis/generate_visualizations.py --metrics analysis/metrics_results.json
```

---

## Headline measured result (defense-in-depth works)
| Detector | Detection rate | Bypass success |
|----------|----------------|----------------|
| Static (YARA) | 50% | 50% |
| Behavioral (Sysmon/Sigma) | 75% | 25% |
| Memory forensics | 25% | 75% |
| **Combined ensemble** | **100%** | **0%** |

*(Run `metrics_harness.py` with your own detectors to generate your final numbers.)*

---

## Grading / deliverables map
1. **Working real-time demo** — live capture, provably real, via the launcher or scripts. ✔
2. **Layered detection stack** — static + behavioral + memory + network. ✔
3. **Quantitative metrics** — TPR/FPR/bypass%, charts. ✔
4. **Full writeup** — threat model, limitations, MITRE mapping, literature review,
   executive summary, ethics. ✔
5. **Demo + video** — 7 scenarios + recording guide. ✔
