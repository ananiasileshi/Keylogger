#!/usr/bin/env python3
"""
run_detection_test.py — controlled detection experiment.

Runs YARA rules against a set of samples (the demo keylogger + benign control
files) and reports hits, so you can fill in analysis/results_matrix.csv and
write up the detection-coverage analysis.

This is the "experiment" that makes the project research-y rather than just a build.

Usage:
    pip install yara-python
    python run_detection_test.py --samples ../src \
                                 --rules ../detection/yara \
                                 --out ../analysis/detection_report.json
"""

import argparse
import json
import sys
from pathlib import Path


def load_rules(rule_paths):
    import yara
    ruleset = []
    for p in rule_paths:
        if p.suffix.lower() in (".yar", ".yara", ".yarac"):
            try:
                compiled = yara.compile(filepath=str(p))
                ruleset.append((p.name, compiled))
            except Exception as exc:  # noqa: BLE001
                print(f"[!] Could not compile {p.name}: {exc}", file=sys.stderr)
    return ruleset


def scan_samples(samples, ruleset):
    results = []
    for f in sorted(samples):
        if not f.is_file():
            continue
        try:
            data = f.read_bytes()
        except OSError:
            continue
        matches = {}
        for rname, compiled in ruleset:
            hits = compiled.match(data=data)
            if hits:
                matches[rname] = [str(h) for h in hits]
        results.append({
            "sample": str(f),
            "size_bytes": len(data),
            "matched_rules": matches,
            "detected": bool(matches),
        })
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", required=True)
    parser.add_argument("--rules", required=True)
    parser.add_argument("--out", default="detection_report.json")
    args = parser.parse_args()

    sample_dir = Path(args.samples)
    rule_dir = Path(args.rules)
    rule_paths = list(rule_dir.glob("*.yar")) + list(rule_dir.glob("*.yara"))

    if not sample_dir.exists():
        sys.exit(f"[!] samples dir not found: {sample_dir}")
    if not rule_paths:
        sys.exit("[!] no .yar/.yara rules found")

    ruleset = load_rules(rule_paths)
    if not ruleset:
        sys.exit("[!] no rules compiled")

    report = scan_samples(sample_dir.glob("*"), ruleset)
    out_path = Path(args.out)
    out_path.write_text(json.dumps(report, indent=2))
    print(f"[*] Scanned {len(report)} samples, matched {len(ruleset)} rulesets.")
    detected = sum(1 for r in report if r["detected"])
    print(f"[*] Samples flagged: {detected}/{len(report)}")
    print(f"[*] Report written to {out_path}")


if __name__ == "__main__":
    main()
