#!/usr/bin/env python3
"""
run.py — one command to reproduce the whole analysis.

    python run.py            # fetch (if no cache) then analyze
    python run.py --refresh  # force a fresh pull from the PhagesDB API

Outputs land in out/ (REPORT.md, CSVs, figure). Network is only touched by the
fetch step; if data/phages_raw.csv already exists it is reused unless --refresh.
"""
import os
import sys
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "data", "phages_raw.csv")


def sh(script):
    print(f"\n=== {script} ===")
    rc = subprocess.call([sys.executable, os.path.join(HERE, script)])
    if rc != 0:
        sys.exit(rc)


def main():
    refresh = "--refresh" in sys.argv
    if refresh or not os.path.exists(RAW):
        sh("fetch.py")
    else:
        print(f"Using cached {RAW} (pass --refresh to re-pull)")
    sh("analyze.py")
    print("\nDone. See out/REPORT.md")


if __name__ == "__main__":
    main()
