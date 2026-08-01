# Literature Review — Template & Starting References

Committee item: "Literature Review: include comprehensive review of existing keylogger detection research."

> Fill this out from the anchors below plus your library's database. Search terms:
> "keylogger detection", "input capture malware detection", "keyboard hook detection",
> "memory forensics malware", "YARA vs obfuscation", "behavioral malware detection".

## 1. Foundational / standards
- **MITRE ATT&CK** — `Input Capture: Keylogging (T1056.001)`, `Masquerading (T1036)`,
  `Obfuscated Files or Information (T1027)`, `Registry Run Keys (T1547.001)`.
  https://attack.mitre.org/
- **MITRE** on Detection Engineering — ATT&CK-based detection rules, the framework behind
  Sigma and behavioral rules.
- **SigmaHQ/sigma** — the open SIEM detection rule format used in this project.

## 2. Academic keylogger detection papers (anchor searches)
- *Detection of keystroke-logging malware* — search IEEE/ACM/Springer.
- *Behavioral analysis of input-capture malware* — Windows hook / GetAsyncKeyState detection.
- *Keystroke dynamics for anomaly detection* — using typing rhythm as a behavioral signal
  (supports the typing-pattern analysis component).
- *Machine learning for keylogger classification* — feature-based detection.

## 3. Evasion research
- *Obfuscation and packing to evade AV* — explains why static signatures fail; justifies
  the memory-forensics layer.
- *Process injection / process hollowing* (MITRE T1055) — the evasion category the
  committee listed; document conceptually.
- *Living off the land (LOLBins)* (MITRE T1218) — abusing legit tools (powershell, mshta)
  to hide activity.

## 4. Memory forensics
- **Volatility 3 documentation** — for the memory analysis layer.
- *Memory forensics for malware detection* — foundational method papers (e.g. by the
  Volatility/DFRWS community).

## 5. Defensive frameworks
- **Sysinternals Sysmon** configuration guidance.
- **Elastic/Wazuh SIEM** — free SIEMs for the behavioral/rules demo.
- **YARA documentation** (Virustotal).

## 6. Metrics / evaluation
- Malware-detection evaluation methodology (TPR, FPR, ROC) — cite a standard source so
  your quantitative metrics are grounded.

## How to structure the review (recommended)
1. **Introduction** — why keylogging matters, types (hardware/software, user/kernel/browser).
2. **Detection techniques** — signature, behavioral, memory, network, ML. Compare.
3. **Evasion techniques** — what defenders are up against.
4. **Related tools** — YARA, Sigma, Sysmon, Volatility, SIEMs.
5. **Research gap** — "few studies quantify how well each detection LAYER performs
   against the same keylogger VARIANTS; we address this with a measured comparison."

## Citation style
Use IEEE or APA consistently (check your university requirement). Keep a references list
in `docs/references.md` and update it as you add sources.
