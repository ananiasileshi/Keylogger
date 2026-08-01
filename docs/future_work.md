# Future Work — Specific Recommendations

Committee item: "Future Work: specific recommendations for extending the research."

## 1. Commercial AV/EDR benchmarking (addresses a current limitation)
- Run each keylogger variant against 2–3 real products (Windows Defender, ClamAV, a
  trial EDR) in isolated VMs.
- Record detection on: (a) file drop, (b) execution, (c) memory scan.
- Produce a **vendor comparison matrix** with TPR/FPR per vendor — turns the manual
  checklist into measured data.

## 2. Machine-learning detection
- Build a classifier on behavioral telemetry (typing cadence, API-call sequences, entropy).
- Use the typing-pattern human-like score as a feature.
- Report train/test accuracy, not just TPR on known samples.

## 3. Kernel-level keylogger (ring-0) detection
- Implement (conceptually to safely) a keyboard filter driver and test which detection
  layers fail against it (all user-level detections likely fail; only EDR/memory work).
- Documents the defense-in-depth ceiling.

## 4. Larger, real-world-ish dataset
- Acquire a public malware corpus (e.g. open-source samples) to widen the sample set and
  compute confidence intervals for TPR/FPR.

## 5. Automated evasion -> detection loop
- Build a pipeline that generates an obfuscated variant, runs it through all detectors,
  and reports the bypass automatically — turning `metrics_harness.py` into a continuous
  evaluation harness.

## 6. Real-time detection / EDR integration
- Integrate the behavioral rules into a live SIEM (Wazuh/Elastic) and demo **real-time**
  alerting when the keylogger executes, rather than post-hoc analysis.

## 7. JA3/JA3S TLS fingerprinting
- Add TLS fingerprinting to the C2 detector to identify evasive HTTPS exfiltration.

## 8. Hardware keylogger detection
- Investigate physical keylogger identification (electromagnetic/USB device analysis) as
  a complementary, completely different detection class.

## 9. Expand MITRE ATT&CK coverage
- Map additional sub-techniques and add detection rules (e.g. T1014 rootkit, T1204 user
  execution) to broaden the coverage table.

## 10. Human-cadence-imitating keyloggers
- Research and detect keyloggers that deliberately emulate human typing rhythm to defeat
  the timeline/heuristic detection.
