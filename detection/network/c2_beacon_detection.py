#!/usr/bin/env python3
"""
c2_beacon_detection.py — NETWORK / C2 DETECTION for local keyloggers.

Committee item: "Network Detection: add C2 communication detection even for local keyloggers."

Even a "local-only" keylogger eventually needs to send captured data somewhere (its
controller). That communication is the C2 link. This tool:
  1. Simulates/reads a network connection log (each row = a connection event with a
     timestamp).
  2. Detects **beaconing**: periodic, evenly-spaced outbound connections to a fixed
     destination — the classic C2 fingerprint (also used by your browser keylogger's
     /capture POSTs and any DNS-tunneled exfiltration).

It outputs which destinations look like C2 beacons and why.

USAGE:
    python c2_beacon_detection.py --connlog network_connections.csv
    (CSV columns: timestamp,src_ip,dst_ip,dst_port)

EXAMPLE network_connections.csv you can generate in your lab with Sysmon EventID 3
or a packet capture. Run with the bundled sample below.
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path


def parse_ts(s):
    """Parse a timestamp into seconds-since-midnight. Accepts HH:MM:SS or a float."""
    s = s.strip()
    try:
        return float(s)
    except ValueError:
        pass
    parts = s.split(":")
    if len(parts) == 3:
        try:
            h, m, sec = (int(x) for x in parts)
            return h * 3600 + m * 60 + sec
        except ValueError:
            return None
    return None


def detect_beacons(rows):
    """Group connections by destination; flag those with regular, periodic timing."""
    by_dst = defaultdict(list)
    for ts, src, dst, port in rows:
        by_dst[(dst, port)].append(ts)

    beacons = []
    for (dst, port), times in by_dst.items():
        times = sorted(times)
        if len(times) < 3:
            continue
        intervals = [times[i+1] - times[i] for i in range(len(times)-1)]
        avg = sum(intervals) / len(intervals)
        # beacon = low variance in inter-arrival times (regular heartbeat)
        spread = max(intervals) - min(intervals)
        regularity = avg and (spread / avg) < 0.5  # <50% jitter
        if regularity:
            beacons.append({
                "dst": dst, "port": port, "count": len(times),
                "avg_interval_s": round(avg, 2), "jitter": round(spread, 2),
            })
    return beacons


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--connlog", required=True)
    args = ap.parse_args()

    p = Path(args.connlog)
    if not p.exists():
        sys.exit(f"[!] {p} not found")
    rows = []
    for line in p.read_text().splitlines()[1:]:  # skip header
        parts = [x.strip() for x in line.split(",")]
        if len(parts) >= 4:
            ts = parse_ts(parts[0])
            if ts is not None:
                rows.append((ts, parts[1], parts[2], parts[3]))

    print("\n=== C2 / BEACON DETECTION ===")
    print(f"Parsed {len(rows)} connection events.\n")
    if not rows:
        print("[!] No connection events to analyze. Generate them in your lab via "
              "Sysmon EventID 3 or a packet capture, or use the bundled sample.")
        return
    beacons = detect_beacons(rows)
    if beacons:
        print("Potential C2 beacons detected:")
        for b in beacons:
            print(f"  -> {b['dst']}:{b['port']}  ({b['count']} conns, "
                  f"every ~{b['avg_interval_s']}s, jitter {b['jitter']}s)")
        print("\nVerdict: regular, low-jitter timing to a fixed endpoint = beaconing "
              "pattern consistent with C2 exfiltration.")
    else:
        print("No regular beaconing pattern detected in this log (or not enough events).")


if __name__ == "__main__":
    main()
