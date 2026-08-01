#!/usr/bin/env python3
"""
generate_visualizations.py — produce the charts for your presentation/thesis.

Reads metrics_results.json (from metrics_harness.py) and produces:
  1. bar_chart_detection.png  — Detection Rate (TPR) vs False-Positive Rate (FPR)
     per detector, showing the signature-only vs. behavioral gap.
  2. bypass_rates.png         — Bypass Success Rate per detector.

These charts directly answer the committee's "Visualizations" improvement item.

USAGE:
    python generate_visualizations.py --metrics analysis/metrics_results.json \
                                      --outdir analysis/figures
"""

import argparse
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--outdir", default="figures")
    args = ap.parse_args()

    metrics = json.loads(Path(args.metrics).read_text())
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    dets = list(metrics["detectors"].keys())
    tpr = [metrics["detectors"][d]["detection_rate_TPR"] for d in dets]
    fpr = [metrics["detectors"][d]["false_positive_rate_FPR"] for d in dets]
    bypass = [metrics["detectors"][d]["bypass_success_rate"] for d in dets]

    # ---- Chart 1: Detection vs False-Positive rate grouped bars ----
    x = np.arange(len(dets))
    w = 0.38
    fig, ax = plt.subplots(figsize=(9, 5))
    b1 = ax.bar(x - w/2, tpr, w, label="Detection Rate (TPR)", color="#2e86ab")
    b2 = ax.bar(x + w/2, fpr, w, label="False-Positive Rate (FPR)", color="#f18f01")
    ax.set_xticks(x); ax.set_xticklabels(dets, rotation=18, ha="right")
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Rate")
    ax.set_title("Detection Effectiveness Across Detectors")
    ax.legend()
    for b in list(b1)+list(b2):
        ax.annotate(f"{b.get_height():.2f}", (b.get_x()+b.get_width()/2, b.get_height()+0.02),
                    ha="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(outdir / "bar_chart_detection.png", dpi=150)
    plt.close(fig)

    # ---- Chart 2: Bypass success rate ----
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#c0392b" if b > 0.4 else "#27ae60" for b in bypass]
    bars = ax.bar(dets, bypass, color=colors)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Bypass Success Rate")
    ax.set_title("How Often Each Detector Is Bypassed (lower is better)")
    ax.set_xticks(x)
    ax.set_xticklabels(dets, rotation=18, ha="right")
    for b, v in zip(bars, bypass):
        ax.annotate(f"{v:.0%}", (b.get_x()+b.get_width()/2, v+0.02), ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(outdir / "bypass_rates.png", dpi=150)
    plt.close(fig)

    print(f"[*] Charts written to {outdir}/")
    for f in sorted(os.listdir(outdir)):
        print("    -", f)


if __name__ == "__main__":
    main()
