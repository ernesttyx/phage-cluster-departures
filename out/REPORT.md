# Departures between gene-content clustering and host taxonomy

> Reproducible analysis on PhagesDB public data, extending the "notable departures" sentence in Hatfull & Gauthier (Viruses 2024, PMC11359507). Signal A = `pcluster` (gene-content clustering); signal B = `host_genus` (taxonomy/host).

## Dataset

- Phage records pulled from PhagesDB API: **31,351**
- With a gene-content cluster assigned: **7,102**
- With BOTH a cluster and a host genus (usable): **7,101**
- Clusters evaluated (size >= 5): **132**

## Headline result

- **114 of 132** clusters are host-pure (every member infects one host genus).
- **18 of 132 (13.6%)** clusters are **host-heterogeneous** — these are the concrete "notable departures."
- Mean cluster host-purity: **0.988**.
- Named minority/"intruder" phages inside heterogeneous clusters: **83** (see `intruder_phages.csv`).

## Least-pure clusters (the strongest departures)

| cluster | size | host genera | majority host | purity | breakdown |
|---|---|---|---|---|---|
| EM | 10 | 2 | Microbacterium | 0.80 | Microbacterium:8; Arthrobacter:2 |
| DO | 5 | 2 | Gordonia | 0.80 | Gordonia:4; Mycobacterium:1 |
| GC | 5 | 2 | Microbacterium | 0.80 | Microbacterium:4; Arthrobacter:1 |
| GB | 6 | 2 | Microbacterium | 0.83 | Microbacterium:5; Arthrobacter:1 |
| AZ | 99 | 2 | Arthrobacter | 0.84 | Arthrobacter:83; Curtobacterium:16 |
| AA | 7 | 2 | Mycobacterium | 0.86 | Mycobacterium:6; Gordonia:1 |
| CR | 55 | 2 | Gordonia | 0.87 | Gordonia:48; Rhodococcus:7 |
| AB | 9 | 2 | Mycobacterium | 0.89 | Mycobacterium:8; Arthrobacter:1 |
| EB | 94 | 2 | Microbacterium | 0.93 | Microbacterium:87; Curtobacterium:7 |
| AR | 23 | 2 | Arthrobacter | 0.96 | Arthrobacter:22; Microbacterium:1 |
| M | 27 | 2 | Mycobacterium | 0.96 | Mycobacterium:26; Streptomyces:1 |
| A | 1164 | 4 | Mycobacterium | 0.97 | Mycobacterium:1129; Gordonia:30; Arthrobacter:3; Microbacterium:2 |

## Example named intruder phages (top 15 by cluster impurity)

| phage | cluster | cluster majority host | this phage's host | accession |
|---|---|---|---|---|
| BolognaSand | DO | Gordonia | Mycobacterium | nan |
| Kikiko | EM | Microbacterium | Arthrobacter | nan |
| MissAmericana | EM | Microbacterium | Arthrobacter | nan |
| MamaLlama | GC | Microbacterium | Arthrobacter | nan |
| Illaria | GB | Microbacterium | Arthrobacter | nan |
| Ashes | AZ | Arthrobacter | Curtobacterium | nan |
| Beaupre | AZ | Arthrobacter | Curtobacterium | nan |
| Cappuccino | AZ | Arthrobacter | Curtobacterium | nan |
| Donkey | AZ | Arthrobacter | Curtobacterium | nan |
| Gambol | AZ | Arthrobacter | Curtobacterium | nan |
| Giorgio | AZ | Arthrobacter | Curtobacterium | nan |
| Gumpizza | AZ | Arthrobacter | Curtobacterium | nan |
| Halsey | AZ | Arthrobacter | Curtobacterium | nan |
| Kalimba | AZ | Arthrobacter | Curtobacterium | nan |
| Moss | AZ | Arthrobacter | Curtobacterium | nan |

## Files

- `cluster_summary.csv` — every evaluated cluster, ranked by purity
- `intruder_phages.csv` — the named outlier phages to examine
- `host_dispersion.csv` — the reverse view: host genera split across clusters
- `figure_purity.png` — distribution of cluster host-purity

## Honest caveats

- `pcluster` is PhagesDB's published gene-content clustering, a proxy for the paper's PhamClust/PEQ grouping — not recomputed here. The named departures are real and checkable; the exact PEQ values are not reproduced.
- `host_genus` is the isolation host, not full ICTV taxonomy; a heterogeneous cluster is a *candidate* departure worth manual review, not a proven taxonomic error.
- Clusters with <5 members are excluded to avoid singleton noise.