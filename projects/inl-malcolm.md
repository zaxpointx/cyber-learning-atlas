# Malcolm: a full network traffic analysis stack (INL, published by CISA)

**What it is:** a ready-made bundle that takes packet captures (or live traffic), runs them through Zeek and Suricata, enriches and stores the results in OpenSearch, and gives you dashboards plus Arkime for session search. Built with ICS visibility in mind. [KNOWN: Malcolm README]
**Repo:** https://github.com/cisagov/Malcolm, pinned at `8383fc77549fdb2308dda21eab1ebe55d4e18da3` (2026-11-03). 2,618 stars on 2026-11-24. (A second copy lives at https://github.com/idaholab/Malcolm.)
**License:** Apache-2.0, copyright Battelle Energy Alliance (INL). [KNOWN: README]
**Level:** intermediate. **Mac fit:** partial. ARM64 container images exist for Apple Silicon, but Malcolm wants at least 8 CPU cores and 24 GB of RAM. [KNOWN: docs/host-config-macos.md, docs/system-requirements.md] **Lanes:** cyber, infrastructure.

## Why it's special

It's what you get when you take Labs 5 to 7 in this repo and build them into one professional product. Reading how it wires the parts together teaches more than any single tool. [INFERRED]

## How it works (the mechanism)

Malcolm is a cluster of containers, each with one job. The repo's top folders map to the pipeline: [KNOWN: repo tree]

```mermaid
flowchart LR
  P[pcap upload or live capture] --> Z[zeek + ICSNPP parsers]
  P --> S[suricata]
  P --> A[arkime: index sessions]
  Z --> F[filebeat] --> L[logstash: normalize, enrich]
  S --> F
  L --> O[opensearch] --> D[dashboards]
  X[strelka + filescan: extracted files] --> O
  N[netbox: asset inventory] --> L
```

- **Logstash** is the biggest piece by file count (191 files): it normalizes every source into one schema and enriches it. [KNOWN: our tree count]
- **NetBox** holds your asset inventory so logs can say "this is the PLC in building 2", not just an IP. [INFERRED from folder and docs]
- **Hedgehog** is a lightweight sensor build (there's even a Raspberry Pi variant) that captures traffic and forwards it to a central Malcolm. [KNOWN: hedgehog-raspi folder and docs]

## What you learn

Data normalization, enrichment and asset context: the parts of a SOC that make alerts useful.

## Try it

- **If your Mac can't spare 24 GB:** don't run Malcolm. Read `docs/` for its architecture, and keep using your Lab 5 Zeek and Suricata setup. Then copy one idea: add an asset list (IP to name and role) and enrich your Zeek logs with it.
- **If you get access to a bigger Linux box later:** follow the quickstart and load the ICSNPP sample pcaps.

## Watch out

- Undersized hosts get a warning but the install continues; it won't be a supported setup. [KNOWN: system-requirements.md]
- Malcolm can capture live traffic. Only point it at your own lab network.

## Sources

- https://github.com/cisagov/Malcolm
- https://github.com/cisagov/Malcolm/blob/main/docs/system-requirements.md
- https://github.com/cisagov/Malcolm/blob/main/docs/host-config-macos.md
