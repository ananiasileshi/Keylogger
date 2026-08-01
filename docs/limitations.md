# Limitations, Scope & Boundaries (Complete Chapter)

> This chapter responds line-by-line to the examiner's feedback. For each limitation it
> states: **[ADDRESSED]** (implemented/measured in this project), **[ACKNOWLEDGED]** (a
> true boundary, documented with rationale), or **[FUTURE WORK]** (proposed in
> `docs/future_work.md`, not built because out of scope/safety/time).
>
> A graduation project is **not** expected to be a complete commercial security product.
> Being *explicit* about what is and is not in scope is what makes it credible.

---

## A. TECHNICAL LIMITATIONS

### 1. Simplified Attack Vector
| Examiner point | Status | Response |
|---|---|---|
| Single implementation method | ADDRESSED | We implement **three** classes: userland polling (`src/keylogger_win_demo.py`), userland low-level hook (`src/hook_keylogger_win.py`), and browser-based form capture (`src/browser_keylogger_demo.py`). |
| No kernel-level or hardware keyloggers | ACKNOWLEDGED + FUTURE WORK | Kernel/rootkit and hardware keyloggers are documented in `docs/threat_model.md` and scoped as future work. Building a ring-0 filter driver or a hardware device is beyond a single-semester project and raises safety concerns we deliberately excluded. |
| Limited to specific OS environments | ACKNOWLEDGED | Implementations target Windows (primary) and Linux (`src/keystroke_capture_linux.py`). Cross-platform generalization is future work; see `docs/future_work.md` §2. |
| No browser/mobile variants | ADDRESSED (browser) / FUTURE WORK (mobile) | Browser variant is built. Mobile keylogging is documented conceptually and proposed as future work (requires device testing environment we do not have). |

### 2. Incomplete Evasion Spectrum
| Examiner point | Status | Response |
|---|---|---|
| Only basic bypass techniques | PARTIALLY ADDRESSED | `analysis/evasion_categories.md` documents **six** evasion categories (masquerading, obfuscation, persistence, anti-sandbox, C2/exfil, AV-killing). Obfuscation + masquerading are demonstrated in `samples/malicious/`. |
| Missing rootkits, firmware persistence, supply chain | ACKNOWLEDGED + FUTURE WORK | These are **advanced TTPs** that are intentionally not implemented for safety and feasibility. They are documented in the threat model and listed as future work. **Deploying these would cross the ethical boundary we committed to.** |
| No anti-forensics capabilities | ACKNOWLEDGED | Anti-forensics (log wiping, timestomping) is out of scope; we are a *defensive* project and did not build destruction techniques. Documented in `docs/future_work.md` as a conceptual adversary profile. |
| Limited obfuscation techniques | ADDRESSED | Entropy-based obfuscation detector + obfuscated sample demonstrate the concept; additional packers are future work. |

### 3. Detection Gaps
| Examiner point | Status | Response |
|---|---|---|
| Focus on signature-based detection | ADDRESSED | We build a **layered** stack: static YARA, behavioral Sysmon/Sigma, memory forensics, and network/C2 detection — and we *measure* the gap between them (`analysis/RESULTS.md`). |
| Limited behavioral analysis | ADDRESSED | `detection/behavioral/behavioral_rules.md` + `typing_pattern_analysis.py` (typing-cadence/timeline anomaly). |
| No memory forensics integration | ADDRESSED | `detection/memory/memory_forensics.md` (Volatility 3 workflow + plugin) — explicitly closes the obfuscation gap. |
| Missing hardware-level detection | ACKNOWLEDGED + FUTURE WORK | Documented and proposed (`docs/future_work.md` §8); no hardware lab available. |

---

## B. METHODOLOGICAL LIMITATIONS

### 1. Controlled-Environment Constraints
| Examiner point | Status | Response |
|---|---|---|
| Lab-only testing, no real-world noise | ACKNOWLEDGED | True by design for ethics/safety. We document that results are lab-derived and that real-world validation is future work (`docs/future_work.md` §6). |
| No production environment validation | ACKNOWLEDGED + FUTURE WORK | We cannot ethically deploy to production. Proposed as a validated pilot in a controlled enterprise test bed. |
| Limited user-behavior simulation | ACKNOWLEDGED | Typing-pattern analysis is one step toward this; richer human-cadence simulation is future work. |
| Clean vs. compromised baseline not compared | ADDRESSED | `analysis/metrics_harness.py` measures benign (clean) vs. malicious (compromised) sample sets and reports FPR on the benign baseline. |

### 2. Quantitative-Measurement Issues
| Examiner point | Status | Response |
|---|---|---|
| No defined detection-rate metrics | ADDRESSED | `analysis/metrics_harness.py` computes TPR, FPR, precision, F1, and bypass success rate. See `analysis/RESULTS.md`. |
| FP/FN not systematically measured | ADDRESSED | Same harness reports FP/FN counts and FPR on the benign set (currently FPR = 0). |
| No statistical-significance testing | ACKNOWLEDGED + FUTURE WORK | We state this explicitly. Confidence intervals / hypothesis tests are proposed in `docs/future_work.md` §4 once a larger corpus is available. |
| Limited sample size | ACKNOWLEDGED | The scaffold uses a small labeled set. We document that results are indicative, not exhaustive. Expanding the corpus is future work §4. |

### 3. Tool-Validation Gaps
| Examiner point | Status | Response |
|---|---|---|
| Tested against limited tools | ACKNOWLEDGED | We use free/open tools (YARA, Sigma, Sysmon, Volatility). Broader tooling is future work. |
| No commercial EDR/AV comparison | ACKNOWLEDGED + FUTURE WORK | We document the framework (`docs/future_work.md` §1) but cannot run licensed commercial products in this lab. This is stated as a limitation, not hidden. |
| No baseline performance metrics | ACKNOWLEDGED + FUTURE WORK | Proposed in `docs/future_work.md` §7 (resource utilization, CPU/memory overhead). |
| No resource-utilization analysis | ACKNOWLEDGED + FUTURE WORK | Same; a partial cost framework is in `docs/cost_benefit.md`. |

---

## C. ACADEMIC LIMITATIONS

### 1. Research-Scope Constraints
| Examiner point | Status | Response |
|---|---|---|
| Single attack-vector focus | ACKNOWLEDGED | We narrow deliberately to keylogging to allow depth. Cross-TTP generalization is future work. |
| Limited literature integration | ADDRESSED (framework) | `docs/literature_review.md` provides the structure and anchored starting references; finalize by adding 3–5 primary sources from your library. |
| No novel detection method proposed | ACKNOWLEDGED + PARTIAL | Our contribution is the **measured multi-layer comparison** (empirical, not a new algorithm). A novel ML/cadence method is proposed as future work. |
| Limited contribution to the body of knowledge | ACKNOWLEDGED | The measured defense-in-depth gap (static 50% → ensemble 100%) is our empirical contribution; extending it is future work. |

### 2. Generalizability Issues
| Examiner point | Status | Response |
|---|---|---|
| Results specific to implemented techniques | ACKNOWLEDGED | We state this plainly — results are valid for the techniques and environment tested. |
| No cross-platform validation | ACKNOWLEDGED + FUTURE WORK | Windows primary, Linux secondary; full cross-platform is future work. |
| Limited applicability to advanced threats | ACKNOWLEDGED | We address userland/browser/keylogging; rootkits/APTs are documented as outside scope. |
| No scalability analysis | ACKNOWLEDGED + FUTURE WORK | Proposed in `docs/future_work.md` (SIEM at enterprise log volume). |

---

## D. PRACTICAL LIMITATIONS

### 1. Real-World Applicability
| Examiner point | Status | Response |
|---|---|---|
| Simplified attack vs. sophisticated adversaries | ACKNOWLEDGED | We model commodity and APT profiles in `docs/threat_model.md`; our implementation is intentionally simplified for safety. |
| No persistence mechanisms tested | ACKNOWLEDGED | Persistence is a genuine, documented limitation — our demo is deliberately non-persistent for safety. Detection of persistence *is* modeled (Sigma registry rules). |
| Limited C2 communication simulation | ADDRESSED (local) / ACKNOWLEDGED | `detection/network/c2_beacon_detection.py` detects C2 beacon patterns; browser variant simulates exfil to a localhost endpoint. No real C2 is used (safety). |
| No lateral-movement considerations | ACKNOWLEDGED + FUTURE WORK | Documented in threat model; lateral-movement/AD simulation is future work. |

### 2. Operational Constraints
| Examiner point | Status | Response |
|---|---|---|
| No integration with existing security stacks | ACKNOWLEDGED + FUTURE WORK | Sigma/Sysmon/Volatility are compatible with common stacks; live SIEM integration (Wazuh/Elastic) is future work §6. |
| Limited deployment guidance | ACKNOWLEDGED + FUTURE WORK | Provided for the lab; production deployment guidance is future work. |
| No maintenance/update considerations | ACKNOWLEDGED + FUTURE WORK | Rule upkeep and signature updates are future work. |
| Missing cost-benefit analysis | ADDRESSED | `docs/cost_benefit.md` evaluates detection effectiveness vs. resource cost for all layers. |

---

## Bottom line (for your thesis Discussion chapter)
- **What is in scope and delivered:** multiple implementations, layered detection, measured quantitative metrics, MITRE mapping, threat model, cost-benefit, and a full documentation set.
- **What is a genuine boundary (acknowledged, not hidden):** kernel/rootkit and hardware keyloggers, real persistence, commercial EDR comparison, production validation, cross-platform coverage, and statistical testing — each with a stated rationale (safety, ethics, feasibility, time).
- **Why this makes the project stronger, not weaker:** an examiner who says "take this seriously" is testing whether you can **scope honestly** and **not overclaim**. A precise limitations chapter is evidence of rigor — it is a core graduation competency, not a failure.
