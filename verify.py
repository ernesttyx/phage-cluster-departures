#!/usr/bin/env python3
"""
verify.py — deeper look at the heterogeneous clusters to test whether each
departure is a STRONG one (minority-host phages intermixed with the majority,
i.e. sharing subclusters) or a WEAK one (minority host segregated into its own
subcluster, which is far less surprising).

Uses the cached data/phages_raw.csv (no network). For every heterogeneous
cluster it prints the subcluster x host_genus table and labels the departure.
Writes out/verification.md.
"""
import os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "data", "phages_raw.csv")
OUT = os.path.join(HERE, "out")
UNCLUSTERED = {"", "Singleton", "Unclustered", "nan", "None"}


def main():
    df = pd.read_csv(RAW, dtype=str)
    df = df[df["pcluster"].notna() & ~df["pcluster"].isin(UNCLUSTERED)]
    df = df[df["host_genus"].notna()]

    md = ["# Verification of the heterogeneous clusters\n",
          "For each cluster the paper's 'departures' could be (a) **intermixed** "
          "— minority-host phages share subclusters with the majority (strong: "
          "gene content really crosses the host boundary), or (b) **segregated** "
          "— the minority host sits in its own subcluster (weak/expected).\n"]

    strong, weak = [], []
    for cl, g in df.groupby("pcluster"):
        if len(g) < 5:
            continue
        hosts = g["host_genus"].value_counts()
        if hosts.shape[0] < 2:
            continue
        majority = hosts.index[0]
        minority_hosts = list(hosts.index[1:])
        # subcluster x host crosstab (subcluster may be missing -> "(none)")
        gg = g.copy()
        gg["psubcluster"] = gg["psubcluster"].fillna("(none)")
        ct = pd.crosstab(gg["psubcluster"], gg["host_genus"])

        # Is any NAMED subcluster mixed (both majority and a minority host)?
        # "(none)" = no subcluster assigned, so co-presence there is NOT evidence
        # of intermixing -- exclude it. A shared *named* subcluster is the real,
        # surprising signal: gene content fine enough to subcluster, yet hosts differ.
        intermixed_subs = []
        for sub, row in ct.iterrows():
            if sub == "(none)":
                continue
            present = [h for h in row.index if row[h] > 0]
            if majority in present and any(h in present for h in minority_hosts):
                intermixed_subs.append(sub)
        intermixed = bool(intermixed_subs)
        label = (f"STRONG (named subcluster mixes hosts: {', '.join(intermixed_subs)})"
                 if intermixed else "weak (minority host only in (none) or its own subcluster)")
        (strong if intermixed else weak).append(cl)

        md.append(f"## Cluster {cl} — {label}\n")
        md.append(f"- size {len(g)}, hosts: " + ", ".join(f"{h}:{int(c)}" for h, c in hosts.items()))
        md.append("\n```")
        md.append(ct.to_string())
        md.append("```\n")

    md.insert(2, f"**Summary: {len(strong)} STRONG (intermixed) — {', '.join(strong)} | "
                 f"{len(weak)} weak (segregated) — {', '.join(weak)}**\n")

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "verification.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"STRONG (intermixed): {len(strong)} -> {strong}")
    print(f"weak  (segregated): {len(weak)} -> {weak}")
    print(f"\nWrote {os.path.join(OUT, 'verification.md')}")


if __name__ == "__main__":
    main()
