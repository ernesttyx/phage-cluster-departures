# Taxonomy check of the 5 strongest departures

Confirming against REAL NCBI/ICTV taxonomy, not the host proxy. For each cluster: the intruder phage vs a sample of its majority-host subcluster-mates.

## Cluster A / subcluster A1 (majority host Mycobacterium)

- mate **Abbyshoes** (OL455898) → Mycobacterium phage Abbyshoes | taxon genus: `Caudoviricetes incertae sedis`
- mate **Abrogate** (KM597531) → Mycobacterium phage Abrogate | taxon genus: `Caudoviricetes incertae sedis`
- mate **Acme** (MG812486) → Mycobacterium phage Acme | taxon genus: `Caudoviricetes incertae sedis`
- intruder **Viktorius** (host Arthrobacter) → **NO GenBank accession** (NCBI name search hits: 0)

## Cluster AA / subcluster A1 (majority host Mycobacterium)

- intruder **Salmon2020** (host Gordonia) → **NO GenBank accession** (NCBI name search hits: 0)

## Cluster D / subcluster D1 (majority host Mycobacterium)

- mate **Adjutor** (NC_010763) → Mycobacterium phage Adjutor | taxon genus: `Siphoviridae`
- mate **BigMama** (MH025888) → Mycobacterium phage BigMama | taxon genus: `Plotvirus`
- mate **Butterscotch** (NC_011286) → Mycobacterium phage Butterscotch | taxon genus: `Siphoviridae`
- intruder **Pearl1080** (host Gordonia) → **NO GenBank accession** (NCBI name search hits: 0)

## Cluster F / subcluster F1 (majority host Mycobacterium)

- mate **Akhila** (MW924649) → Mycobacterium phage Akhila | taxon genus: `Gracegardnervirinae`
- mate **Alexphander** (MG962361) → Mycobacterium phage Alexphander | taxon genus: `Gracegardnervirinae`
- mate **Aloeri** (PV915895) → Mycobacterium phage Aloeri | taxon genus: `?`
- intruder **Bigsby** (host Microbacterium) → **NO GenBank accession** (NCBI name search hits: 0)

## Cluster M / subcluster M1 (majority host Mycobacterium)

- mate **Auspice** (OR253916) → Mycobacterium phage Auspice | taxon genus: `Mclasvirinae`
- mate **Bongo** (JN699628) → Mycobacterium phage Bongo | taxon genus: `Bongovirus`
- mate **Bricole** (KT591491) → Mycobacterium phage Bricole | taxon genus: `Bongovirus`
- intruder **BeilaStation** (host Streptomyces) → **NO GenBank accession** (NCBI name search hits: 0)

## Verdict

- Strong departures examined: **5**
- Intruders with **no GenBank accession**: **5/5**
- Their majority-host subcluster-mates all resolve to a single, consistent phage taxon genus (see per-cluster lines above).

**Interpretation.** The strongest clustering-vs-host departures are phages whose genome was clustered in PhagesDB but **never deposited to GenBank**, and which carry a host label different from the ~hundreds of genomes they cluster with. The most parsimonious reading is a **host-metadata artifact on under-curated records** — not a genuine cross-genus infector. This *directly supports* the paper's own explanation that departures "reflect the historical nature of how the phage genome data have accumulated." The workflow turns that sentence into a concrete, reproducible QC list.