#!/usr/bin/env python3
"""
analyze.py — Characterise the "notable departures" between gene-content
clustering and host taxonomy on the PhagesDB phage set.

Context (Hatfull & Gauthier, Viruses 2024, PMC11359507):
  The paper builds a clustering signal (PhamClust / PEQ) over phage genomes and
  compares it to taxonomy, noting "there are some notable departures, which
  fundamentally reflect the historical nature of how the phage genome data have
  accumulated" -- but never says WHICH phages/clusters break the agreement.

This script makes that concrete and reproducible on their own public data:
  signal A = pcluster  (gene-content clustering, the PhamClust-style grouping)
  signal B = host_genus (the taxonomic / host grouping)

A clean cluster should infect one host genus. We flag the DEPARTURES:
  1. Host-heterogeneous clusters: a single gene-content cluster spanning >1 host
     genus  -> clustering lumps biologically distinct phages.
  2. Cluster-split host genera: one host genus scattered across many clusters
     (reported as context, not an error -- expected for big hosts).
  3. Minority "intruder" phages: the individual phages inside a heterogeneous
     cluster whose host differs from their cluster's majority host -> the
     specific named outliers a follow-up study would examine.

Inputs : data/phages_raw.csv   (from fetch.py)
Outputs: out/cluster_summary.csv      -- per-cluster homogeneity
         out/intruder_phages.csv      -- the named minority/outlier phages
         out/host_dispersion.csv      -- per-host-genus cluster spread
         out/figure_purity.png        -- distribution of cluster host-purity
         out/REPORT.md                -- human-readable findings
"""
import os
import math
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "data", "phages_raw.csv")
OUT = os.path.join(HERE, "out")

# A cluster is "real" only if it has at least this many sequenced members.
MIN_CLUSTER_SIZE = 5
UNCLUSTERED = {None, "", "Singleton", "Unclustered", "nan"}


def shannon_entropy(counts):
    n = sum(counts)
    if n == 0:
        return 0.0
    h = 0.0
    for c in counts:
        if c > 0:
            p = c / n
            h -= p * math.log2(p)
    return h


def norm_host(v):
    if v is None:
        return None
    s = str(v).strip()
    if s == "" or s.lower() == "nan" or s.lower() == "none" or s.lower() == "unknown":
        return None
    return s


def main():
    df = pd.read_csv(RAW, dtype=str)
    n_total = len(df)

    # Keep phages that are usable for this analysis: have a real cluster AND a host genus.
    df["pcluster"] = df["pcluster"].apply(lambda v: None if str(v) in UNCLUSTERED or pd.isna(v) else str(v).strip())
    df["host_genus"] = df["host_genus"].apply(norm_host)

    clustered = df[df["pcluster"].notna()].copy()
    n_clustered = len(clustered)
    usable = clustered[clustered["host_genus"].notna()].copy()
    n_usable = len(usable)

    os.makedirs(OUT, exist_ok=True)

    # ---- Per-cluster host composition -------------------------------------
    rows = []
    intruders = []
    for cl, g in usable.groupby("pcluster"):
        size = len(g)
        if size < MIN_CLUSTER_SIZE:
            continue
        host_counts = g["host_genus"].value_counts()
        majority_host = host_counts.index[0]
        majority_n = int(host_counts.iloc[0])
        purity = majority_n / size
        n_host_genera = int(host_counts.shape[0])
        entropy = shannon_entropy(list(host_counts.values))
        rows.append({
            "cluster": cl,
            "size": size,
            "n_host_genera": n_host_genera,
            "majority_host": majority_host,
            "majority_frac": round(purity, 4),
            "host_entropy_bits": round(entropy, 4),
            "host_breakdown": "; ".join(f"{h}:{int(c)}" for h, c in host_counts.items()),
        })
        # Minority "intruder" phages inside a heterogeneous cluster.
        if n_host_genera > 1:
            for _, r in g[g["host_genus"] != majority_host].iterrows():
                intruders.append({
                    "phage_name": r["phage_name"],
                    "cluster": cl,
                    "cluster_majority_host": majority_host,
                    "this_host_genus": r["host_genus"],
                    "host_species": r.get("host_species"),
                    "cluster_size": size,
                    "cluster_majority_frac": round(purity, 4),
                    "genbank_accession": r.get("genbank_accession"),
                    "refseq_accession": r.get("refseq_accession"),
                })

    summary = pd.DataFrame(rows).sort_values(["majority_frac", "size"], ascending=[True, False])
    summary.to_csv(os.path.join(OUT, "cluster_summary.csv"), index=False)

    intr = pd.DataFrame(intruders).sort_values(["cluster_majority_frac", "cluster"], ascending=[True, True]) \
        if intruders else pd.DataFrame(columns=["phage_name"])
    intr.to_csv(os.path.join(OUT, "intruder_phages.csv"), index=False)

    # ---- Per-host-genus dispersion (the other direction) ------------------
    disp_rows = []
    for host, g in usable.groupby("host_genus"):
        cl_counts = g["pcluster"].value_counts()
        if len(g) < MIN_CLUSTER_SIZE:
            continue
        disp_rows.append({
            "host_genus": host,
            "n_phages": len(g),
            "n_clusters": int(cl_counts.shape[0]),
            "top_clusters": "; ".join(f"{c}:{int(n)}" for c, n in cl_counts.head(5).items()),
        })
    disp = pd.DataFrame(disp_rows).sort_values("n_clusters", ascending=False)
    disp.to_csv(os.path.join(OUT, "host_dispersion.csv"), index=False)

    # ---- Figure: distribution of cluster host-purity ----------------------
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 4.2))
        ax.hist(summary["majority_frac"], bins=20, color="#3b6ea5", edgecolor="white")
        ax.set_xlabel("Cluster host-purity (fraction of members sharing the majority host genus)")
        ax.set_ylabel("Number of clusters")
        ax.set_title(f"Gene-content clusters vs host taxonomy\n"
                     f"{len(summary)} clusters (size>={MIN_CLUSTER_SIZE}), PhagesDB")
        impure = (summary["majority_frac"] < 1.0).sum()
        ax.axvline(1.0, color="#aa3333", ls="--", lw=1)
        ax.text(0.02, 0.95, f"{impure} clusters are host-heterogeneous\n(the 'notable departures')",
                transform=ax.transAxes, va="top", fontsize=9,
                bbox=dict(boxstyle="round", fc="#fff3cd", ec="#cc9"))
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, "figure_purity.png"), dpi=130)
        plt.close(fig)
        fig_made = True
    except Exception as e:
        fig_made = False
        print("  (figure skipped:", e, ")")

    # ---- Headline numbers --------------------------------------------------
    n_clusters_eval = len(summary)
    n_impure = int((summary["majority_frac"] < 1.0).sum())
    n_pure = n_clusters_eval - n_impure
    pct_impure = 100 * n_impure / n_clusters_eval if n_clusters_eval else 0
    mean_purity = summary["majority_frac"].mean() if n_clusters_eval else float("nan")
    n_intruders = len(intr)

    # ---- REPORT.md ---------------------------------------------------------
    worst = summary.head(12)
    md = []
    md.append("# Departures between gene-content clustering and host taxonomy\n")
    md.append("> Reproducible analysis on PhagesDB public data, extending the "
              "\"notable departures\" sentence in Hatfull & Gauthier (Viruses 2024, "
              "PMC11359507). Signal A = `pcluster` (gene-content clustering); "
              "signal B = `host_genus` (taxonomy/host).\n")
    md.append("## Dataset\n")
    md.append(f"- Phage records pulled from PhagesDB API: **{n_total:,}**")
    md.append(f"- With a gene-content cluster assigned: **{n_clustered:,}**")
    md.append(f"- With BOTH a cluster and a host genus (usable): **{n_usable:,}**")
    md.append(f"- Clusters evaluated (size >= {MIN_CLUSTER_SIZE}): **{n_clusters_eval}**\n")
    md.append("## Headline result\n")
    md.append(f"- **{n_pure} of {n_clusters_eval}** clusters are host-pure "
              f"(every member infects one host genus).")
    md.append(f"- **{n_impure} of {n_clusters_eval} ({pct_impure:.1f}%)** clusters are "
              f"**host-heterogeneous** — these are the concrete \"notable departures.\"")
    md.append(f"- Mean cluster host-purity: **{mean_purity:.3f}**.")
    md.append(f"- Named minority/\"intruder\" phages inside heterogeneous clusters: "
              f"**{n_intruders}** (see `intruder_phages.csv`).\n")
    md.append("## Least-pure clusters (the strongest departures)\n")
    md.append("| cluster | size | host genera | majority host | purity | breakdown |")
    md.append("|---|---|---|---|---|---|")
    for _, r in worst.iterrows():
        md.append(f"| {r['cluster']} | {r['size']} | {r['n_host_genera']} | "
                  f"{r['majority_host']} | {r['majority_frac']:.2f} | {r['host_breakdown']} |")
    md.append("")
    if n_intruders:
        md.append("## Example named intruder phages (top 15 by cluster impurity)\n")
        md.append("| phage | cluster | cluster majority host | this phage's host | accession |")
        md.append("|---|---|---|---|---|")
        for _, r in intr.head(15).iterrows():
            acc = r.get("refseq_accession") or r.get("genbank_accession") or ""
            md.append(f"| {r['phage_name']} | {r['cluster']} | {r['cluster_majority_host']} | "
                      f"{r['this_host_genus']} | {acc} |")
        md.append("")
    md.append("## Files\n")
    md.append("- `cluster_summary.csv` — every evaluated cluster, ranked by purity")
    md.append("- `intruder_phages.csv` — the named outlier phages to examine")
    md.append("- `host_dispersion.csv` — the reverse view: host genera split across clusters")
    if fig_made:
        md.append("- `figure_purity.png` — distribution of cluster host-purity")
    md.append("\n## Honest caveats\n")
    md.append("- `pcluster` is PhagesDB's published gene-content clustering, a proxy for the "
              "paper's PhamClust/PEQ grouping — not recomputed here. The named departures are "
              "real and checkable; the exact PEQ values are not reproduced.")
    md.append("- `host_genus` is the isolation host, not full ICTV taxonomy; a heterogeneous "
              "cluster is a *candidate* departure worth manual review, not a proven taxonomic error.")
    md.append("- Clusters with <%d members are excluded to avoid singleton noise." % MIN_CLUSTER_SIZE)
    with open(os.path.join(OUT, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # ---- Console summary ---------------------------------------------------
    print(f"Total records           : {n_total:,}")
    print(f"Clustered               : {n_clustered:,}")
    print(f"Usable (cluster+host)   : {n_usable:,}")
    print(f"Clusters evaluated      : {n_clusters_eval}")
    print(f"Host-pure clusters      : {n_pure}")
    print(f"Host-heterogeneous      : {n_impure} ({pct_impure:.1f}%)  <- the departures")
    print(f"Mean host-purity        : {mean_purity:.3f}")
    print(f"Intruder phages named   : {n_intruders}")
    print(f"\nOutputs in: {OUT}")


if __name__ == "__main__":
    main()
