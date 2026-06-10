#!/usr/bin/env python3
"""
fetch.py — Pull the full phage table from the PhagesDB public API and cache it.

Source: https://phagesdb.org/api/phages/  (open API, no key required)

For each phage we keep the two signals the Hatfull paper says diverge:
  - pcluster / psubcluster : the GENE-CONTENT clustering signal (PhamClust-style)
  - host_genus / host_species / isolation_host : the TAXONOMY / host signal
plus a few descriptors (genome_length, gcpercent, accessions) for outlier context.

Output: data/phages_raw.csv  (one row per phage record returned by the API)
This step is the only one that needs the network; analyze.py runs fully offline.
"""
import os
import sys
import time
import json
import csv
import requests

API = "https://phagesdb.org/api/phages/"
PAGE_SIZE = 1000
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")
OUT_CSV = os.path.join(DATA_DIR, "phages_raw.csv")

# Output columns. Several API fields are nested objects (pcluster, host_genus,
# ...) so we FLATTEN them to scalars here -> analyze.py sees plain strings.
KEEP = [
    "phage_name", "pcluster", "psubcluster", "temperate",
    "host_genus", "host_species", "isolation_host",
    "genome_length", "gcpercent", "num_ORFs",
    "is_annotated", "is_phamerated", "seq_finished",
    "genbank_accession", "refseq_accession", "morphotype",
]


def _get(d, *keys):
    """Safely pull a nested scalar; returns None if any level is missing/null."""
    cur = d
    for k in keys:
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
    return cur


def flatten(rec):
    """Turn one raw API record into a flat dict over KEEP columns."""
    return {
        "phage_name": rec.get("phage_name"),
        "pcluster": _get(rec, "pcluster", "cluster"),          # e.g. "A", "AZ", "Singleton"
        "psubcluster": _get(rec, "psubcluster", "subcluster"),  # e.g. "A2"
        "temperate": _get(rec, "pcluster", "temperate"),
        "host_genus": _get(rec, "host_genus", "genus_name"),    # e.g. "Mycobacterium"
        "host_species": _get(rec, "host_species", "species_name"),
        "isolation_host": rec.get("isolation_host"),
        "genome_length": rec.get("genome_length"),
        "gcpercent": rec.get("gcpercent"),
        "num_ORFs": rec.get("num_ORFs"),
        "is_annotated": rec.get("is_annotated"),
        "is_phamerated": rec.get("is_phamerated"),
        "seq_finished": rec.get("seq_finished"),
        "genbank_accession": rec.get("genbank_accession"),
        "refseq_accession": rec.get("refseq_accession"),
        "morphotype": rec.get("morphotype"),
    }


def fetch_all():
    os.makedirs(DATA_DIR, exist_ok=True)
    session = requests.Session()
    rows = []
    url = f"{API}?page_size={PAGE_SIZE}"
    page = 0
    while url:
        page += 1
        for attempt in range(4):
            try:
                r = session.get(url, timeout=60)
                r.raise_for_status()
                break
            except requests.RequestException as e:
                wait = 2 ** attempt
                print(f"  page {page}: retry {attempt+1} after {wait}s ({e})", file=sys.stderr)
                time.sleep(wait)
        else:
            print(f"FATAL: page {page} failed repeatedly", file=sys.stderr)
            sys.exit(1)

        payload = r.json()
        results = payload.get("results", [])
        for rec in results:
            rows.append(flatten(rec))
        total = payload.get("count")
        print(f"  page {page}: +{len(results)} (running {len(rows)}/{total})")
        url = payload.get("next")
        time.sleep(0.3)  # be polite to the public API

    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=KEEP)
        w.writeheader()
        w.writerows(rows)
    print(f"\nWrote {len(rows)} rows -> {OUT_CSV}")
    return len(rows)


if __name__ == "__main__":
    fetch_all()
