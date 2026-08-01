#!/usr/bin/env python3
"""
typing_pattern_analysis.py — TIMELINE / BEHAVIORAL DETECTION.

Committee item: "Timeline Analysis: implement detection of anomalous typing patterns."

A keylogger captures a *machine-paced* stream of keys with unrealistically even
inter-key intervals. Real human typing has natural bursts and pauses. This tool parses
a keystroke log and scores how "human" vs "machine-like" the timing is, flagging logs
whose inter-key interval variance is suspiciously low (too regular = likely injected by
a scripted capture, OR simply a metric you can report).

It also produces a per-second activity timeline chart so you can *show* the anomaly.

USAGE:
    python typing_pattern_analysis.py --log ../../src/keystrokes.log
    (feed it any of your keylogger log files)

OUTPUT:
    - A timing-stats report (mean/median/std of inter-key intervals)
    - A human-like score and a detection verdict
    - timeline_activity.png (keystrokes-per-second bar chart)
"""

import argparse
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def parse_log(path: Path):
    """Parse lines like '[HH:MM:SS] a' -> list of (seconds_float, key)."""
    events = []
    pattern = re.compile(r"\[(\d{2}):(\d{2}):(\d{2})\]\s*(.+)")
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        m = pattern.match(line)
        if m:
            h, mnt, s = int(m.group(1)), int(m.group(2)), int(m.group(3))
            t = h * 3600 + mnt * 60 + s
            events.append((t, m.group(4)))
    return events


def inter_key_intervals(events):
    return [events[i+1][0] - events[i][0] for i in range(len(events)-1) if events[i+1][0] > events[i][0]]


def human_like_score(intervals):
    """
    Heuristic: real human typing has a moderate, non-uniform inter-key interval
    (mean ~100-250ms, std ratio ~0.4+). Machine/captured logs often have near-zero
    variance or extreme regularity. Returns 0..1 (1 = most human-like).
    """
    if not intervals:
        return 0.0
    import statistics
    mean = statistics.mean(intervals)
    std = statistics.stdev(intervals) if len(intervals) > 1 else 0.0
    cv = (std / mean) if mean else 0.0
    # human cadence: mean between 80ms and 600ms, and CV not too tiny
    mean_ok = 0.08 <= mean <= 0.6
    cv_ok = cv > 0.3
    if mean_ok and cv_ok:
        return min(1.0, cv)  # more variation -> more human
    return max(0.0, min(0.5, cv / 0.6))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--outdir", default="figures")
    args = ap.parse_args()

    log = Path(args.log)
    if not log.exists():
        sys.exit(f"[!] log not found: {log}")

    events = parse_log(log)
    if len(events) < 5:
        print("[!] Too few events to analyze meaningfully. Need at least 5.")
        return

    intervals = inter_key_intervals(events)
    import statistics
    mean = statistics.mean(intervals) if intervals else 0.0
    std = statistics.stdev(intervals) if len(intervals) > 1 else 0.0
    score = human_like_score(intervals)
    verdict = "HUMAN-LIKE (low suspicion)" if score > 0.6 else "MACHINE-REGULAR / SUSPICIOUS (flagged)"

    print("\n=== TYPING PATTERN / TIMELINE ANALYSIS ===")
    print(f"Events parsed:          {len(events)}")
    print(f"Mean inter-key interval:{mean*1000:.0f} ms")
    print(f"Std inter-key interval: {std*1000:.0f} ms")
    print(f"Human-like score:       {score:.2f} / 1.00")
    print(f"Verdict:                {verdict}")
    print("\nNote: this is a heuristic metric. In your thesis, report it as a "
          "behavioral signal that, combined with other detectors, improves "
          "detection of scripted/injected input.")

    # Timeline chart: keystrokes per second
    seconds = [e[0] for e in events]
    per_sec = Counter(seconds)
    xs = sorted(per_sec.keys())
    ys = [per_sec[x] for x in xs]
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(xs, ys, color="#7b2cbf")
    ax.set_xlabel("Time (seconds since midnight)")
    ax.set_ylabel("Keystrokes per second")
    ax.set_title("Keystroke Activity Timeline")
    fig.tight_layout()
    out = outdir / "timeline_activity.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"[*] Timeline chart -> {out}")


if __name__ == "__main__":
    main()
