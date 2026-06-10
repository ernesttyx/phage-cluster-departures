# Verification of the heterogeneous clusters

For each cluster the paper's 'departures' could be (a) **intermixed** — minority-host phages share subclusters with the majority (strong: gene content really crosses the host boundary), or (b) **segregated** — the minority host sits in its own subcluster (weak/expected).

**Summary: 5 STRONG (intermixed) — A, AA, D, F, M | 13 weak (segregated) — AB, AR, AZ, B, C, CR, DO, E, EB, EE, EM, GB, GC**

## Cluster A — STRONG (named subcluster mixes hosts: A1, A13, A19)

- size 1164, hosts: Mycobacterium:1129, Gordonia:30, Arthrobacter:3, Microbacterium:2

```
host_genus   Arthrobacter  Gordonia  Microbacterium  Mycobacterium
psubcluster                                                       
(none)                  2         1               1             93
A1                      1         0               0            300
A10                     0         0               0             25
A11                     0         0               0             29
A12                     0         0               0              5
A13                     0         0               1              1
A14                     0         0               0              6
A15                     0        28               0              0
A16                     0         0               0              3
A17                     0         0               0              1
A18                     0         0               0              1
A19                     0         1               0              1
A2                      0         0               0            165
A20                     0         0               0              2
A21                     0         0               0              1
A22                     0         0               0              1
A3                      0         0               0            151
A4                      0         0               0            162
A5                      0         0               0             49
A6                      0         0               0             54
A7                      0         0               0              6
A8                      0         0               0             18
A9                      0         0               0             55
```

## Cluster AA — STRONG (named subcluster mixes hosts: A1)

- size 7, hosts: Mycobacterium:6, Gordonia:1

```
host_genus   Gordonia  Mycobacterium
psubcluster                         
(none)              0              3
A1                  1              2
EK2                 0              1
```

## Cluster AB — weak (minority host only in (none) or its own subcluster)

- size 9, hosts: Mycobacterium:8, Arthrobacter:1

```
host_genus   Arthrobacter  Mycobacterium
psubcluster                             
(none)                  0              8
A15                     1              0
```

## Cluster AR — weak (minority host only in (none) or its own subcluster)

- size 23, hosts: Arthrobacter:22, Microbacterium:1

```
host_genus   Arthrobacter  Microbacterium
psubcluster                              
(none)                 22               1
```

## Cluster AZ — weak (minority host only in (none) or its own subcluster)

- size 99, hosts: Arthrobacter:83, Curtobacterium:16

```
host_genus   Arthrobacter  Curtobacterium
psubcluster                              
(none)                  6               0
AZ1                    57               0
AZ2                     4               0
AZ3                     2               0
AZ4                    11               0
AZ5                     0              16
AZ6                     2               0
AZ7                     1               0
```

## Cluster B — weak (minority host only in (none) or its own subcluster)

- size 623, hosts: Mycobacterium:622, Streptomyces:1

```
host_genus   Mycobacterium  Streptomyces
psubcluster                             
(none)                  26             1
B1                     392             0
B10                      1             0
B11                      1             0
B12                      1             0
B13                      4             0
B2                      40             0
B3                      64             0
B4                      58             0
B5                      19             0
B6                       6             0
B7                       3             0
B8                       1             0
B9                       6             0
```

## Cluster C — weak (minority host only in (none) or its own subcluster)

- size 269, hosts: Mycobacterium:267, Gordonia:1, Microbacterium:1

```
host_genus   Gordonia  Microbacterium  Mycobacterium
psubcluster                                         
(none)              1               1             23
A1                  0               0              1
A3                  0               0              1
C1                  0               0            235
C2                  0               0              7
```

## Cluster CR — weak (minority host only in (none) or its own subcluster)

- size 55, hosts: Gordonia:48, Rhodococcus:7

```
host_genus   Gordonia  Rhodococcus
psubcluster                       
CR1                 5            0
CR2                23            0
CR3                 6            0
CR4                10            0
CR5                 4            0
CR6                 0            6
CR7                 0            1
```

## Cluster D — STRONG (named subcluster mixes hosts: D1)

- size 37, hosts: Mycobacterium:36, Gordonia:1

```
host_genus   Gordonia  Mycobacterium
psubcluster                         
(none)              0             11
D1                  1             23
D2                  0              2
```

## Cluster DO — weak (minority host only in (none) or its own subcluster)

- size 5, hosts: Gordonia:4, Mycobacterium:1

```
host_genus   Gordonia  Mycobacterium
psubcluster                         
(none)              4              0
A5                  0              1
```

## Cluster E — weak (minority host only in (none) or its own subcluster)

- size 170, hosts: Mycobacterium:167, Microbacterium:3

```
host_genus   Microbacterium  Mycobacterium
psubcluster                               
(none)                    2            165
A1                        0              1
A6                        0              1
ED1                       1              0
```

## Cluster EB — weak (minority host only in (none) or its own subcluster)

- size 94, hosts: Microbacterium:87, Curtobacterium:7

```
host_genus   Curtobacterium  Microbacterium
psubcluster                                
(none)                    7              87
```

## Cluster EE — weak (minority host only in (none) or its own subcluster)

- size 271, hosts: Microbacterium:270, Mycobacterium:1

```
host_genus   Microbacterium  Mycobacterium
psubcluster                               
(none)                  270              1
```

## Cluster EM — weak (minority host only in (none) or its own subcluster)

- size 10, hosts: Microbacterium:8, Arthrobacter:2

```
host_genus   Arthrobacter  Microbacterium
psubcluster                              
EM1                     0               8
EM2                     2               0
```

## Cluster F — STRONG (named subcluster mixes hosts: F1)

- size 344, hosts: Mycobacterium:343, Microbacterium:1

```
host_genus   Microbacterium  Mycobacterium
psubcluster                               
(none)                    0             10
F1                        1            316
F2                        0              8
F3                        0              1
F4                        0              4
F5                        0              1
F6                        0              1
F7                        0              1
F8                        0              1
```

## Cluster GB — weak (minority host only in (none) or its own subcluster)

- size 6, hosts: Microbacterium:5, Arthrobacter:1

```
host_genus   Arthrobacter  Microbacterium
psubcluster                              
(none)                  0               5
A13                     1               0
```

## Cluster GC — weak (minority host only in (none) or its own subcluster)

- size 5, hosts: Microbacterium:4, Arthrobacter:1

```
host_genus   Arthrobacter  Microbacterium
psubcluster                              
(none)                  1               4
```

## Cluster M — STRONG (named subcluster mixes hosts: M1)

- size 27, hosts: Mycobacterium:26, Streptomyces:1

```
host_genus   Mycobacterium  Streptomyces
psubcluster                             
(none)                   1             0
M1                      18             1
M2                       6             0
M3                       1             0
```
