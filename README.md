# Clustering-vs-taxonomy departures — Hatfull phage ecosystem (artifact #2)

Reproducible mini-analysis that turns one vague sentence in **Hatfull & Gauthier,
*Viruses* 2024 (PMC11359507)** —

> "there are some notable departures, which fundamentally reflect the historical
> nature of how the phage genome data have accumulated"

— into a concrete, named list of *which* phage clusters actually break the
agreement between gene-content clustering and host taxonomy.

## Idea

- **Signal A** = `pcluster` — PhagesDB's gene-content clustering (a published
  proxy for the paper's PhamClust/PEQ grouping).
- **Signal B** = `host_genus` — the bacterial host (taxonomy side).

A "clean" cluster infects exactly one host genus. The **departures** are the
clusters that don't — and the individual minority ("intruder") phages inside them.

## Run it

```
python run.py            # uses cached data if present
python run.py --refresh  # re-pull all 31k records from the PhagesDB API
```

Only `fetch.py` needs the network; `analyze.py` is fully offline.
Deps: `pandas`, `matplotlib`, `requests` (all already in the env).

## Files

| File | What |
|---|---|
| `fetch.py` | Pull + flatten the full PhagesDB phage table → `data/phages_raw.csv` |
| `analyze.py` | Compute per-cluster host-purity, flag departures + intruders |
| `run.py` | One-command driver |
| `out/REPORT.md` | Human-readable findings (start here) |
| `out/cluster_summary.csv` | Every cluster ranked by host-purity |
| `out/intruder_phages.csv` | The named outlier phages to examine |
| `out/host_dispersion.csv` | Reverse view: host genera split across clusters |
| `out/figure_purity.png` | Distribution of cluster host-purity |

## Headline (current run)

- 31,351 records → 7,102 clustered → **132 clusters** evaluated (size ≥ 5).
- **18 / 132 (13.6%)** clusters are host-heterogeneous — the concrete departures.
- After `verify.py`, only **5 clusters (A, AA, D, F, M)** have a *named* subcluster
  mixing host genera — the genuinely strong departures.
- `taxonomy_check.py` confirms all **5/5** intruders are **undeposited in NCBI**
  (no GenBank accession, no records) → most likely host-metadata artifacts on
  under-curated records, supporting the paper's "historical accumulation" line.
- Mean cluster host-purity **0.988** (clustering and host mostly agree, as the
  paper implies — the value is in naming the exceptions).

## Honest caveats

- `pcluster` is PhagesDB's published clustering, **not** PhamClust/PEQ recomputed
  from scratch — the named departures are real and checkable, the exact PEQ
  numbers are not reproduced here.
- `host_genus` is the isolation host, not full ICTV taxonomy. A heterogeneous
  cluster is a *candidate* departure for review, not a proven taxonomic error.
- This is a screening tool to point at the interesting phages, not a final claim.
