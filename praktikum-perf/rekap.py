#!/usr/bin/env python
"""Rekap statistics.json dari laporan HTML JMeter. Usage: python rekap.py hasil/load hasil/stress-60 ..."""
import json, sys, os

HDR = ["Sampler", "#Sampel", "Err%", "Avg", "Median", "p90", "p95", "p99", "Thr/s"]
for folder in sys.argv[1:]:
    path = os.path.join(folder, "statistics.json")
    if not os.path.exists(path):
        print(f"== {folder}: NO statistics.json"); continue
    data = json.load(open(path))
    rows = data.values() if isinstance(data, dict) else data
    print(f"== {folder}")
    print(" | ".join(HDR))
    for row in rows:
        if row["transaction"] == "Total":
            continue
        print(" | ".join([row["transaction"], str(row["sampleCount"]), f"{row['errorPct']:.2f}",
                          f"{row['meanResTime']:.1f}", f"{row['medianResTime']:.0f}",
                          f"{row['pct1ResTime']:.1f}", f"{row['pct2ResTime']:.1f}",
                          f"{row['pct3ResTime']:.1f}", f"{row['throughput']:.2f}"]))
    t = data["Total"] if isinstance(data, dict) else [r for r in data if r["transaction"] == "Total"][0]
    print(f"TOTAL | {t['sampleCount']} | {t['errorPct']:.2f}% | avg {t['meanResTime']:.1f} | "
          f"p95 {t['pct2ResTime']:.1f} | {t['throughput']:.2f} tps | errors {t['errorCount']}")
    print()
