# Science at scale

Software behind climate models, the LHC and gravitational waves.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [CERN ROOT: the LHC's data analysis framework](#cern-root-the-lhcs-data-analysis-framework) | intermediate | free | CERN's 30-year-old C++ analysis framework for LHC data, now migrating to a new columnar format for the High-Luminosity LHC. |
| [PyCBC: gravitational-wave search software](#pycbc-gravitational-wave-search-software) | intermediate | free | The open-source Python code that helped find the first gravitational waves, with browser tutorials on real LIGO data. |
| [E3SM and SCREAM: DOE's exascale climate model](#e3sm-and-scream-does-exascale-climate-model) | advanced | free | DOE's climate model whose atmosphere was rewritten in C++ and Kokkos to simulate a year of global weather per day on Frontier. |

### CERN ROOT: the LHC's data analysis framework

`se-cern-root` | **Who:** CERN | **Level:** intermediate | **Cost:** free | **License:** LGPL-2.1+ | **Runs on your Mac or Linux laptop:** yes

**Topics:** data-analysis, columnar-storage, schema-evolution, physics

- **What it is:** ROOT is a C++ framework for petabyte data storage, statistics and visualization started in 1995, which grew into the officially supported LHC analysis toolkit [KNOWN]. It stores class descriptions with the data so old files can be read by newer code (schema evolution) [KNOWN].
- **What makes it hard:** It has carried physics data across about 30 years, and its TTree format, designed about 25 years ago, is now being replaced by RNTuple for the High-Luminosity LHC, which will produce 90% of all LHC data [KNOWN]. RNTuple is deliberately not compatible with TTree, a hard migration for a whole field [KNOWN].
- **What you learn:** You learn columnar storage, schema evolution and how a field plans a format migration years ahead [INFERRED]. ROOT also includes an interactive C++ interpreter, which is unusual [KNOWN for CINT in the paper].
- **Start here:** Install ROOT (conda or the root.cern install page), open the interactive prompt and follow the first 'Getting started' guide on root.cern/learn to fill and draw a histogram.
- **Activity:** 3.4k stars; last push 2026-12-19 (GitHub API for root-project/root, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://ar5iv.labs.arxiv.org/html/1508.07749>, <https://root.cern.ch/blog/rntuple-update/>, <https://github.com/root-project/root>

### PyCBC: gravitational-wave search software

`se-pycbc` | **Who:** PyCBC community (LIGO/Virgo researchers) | **Level:** intermediate | **Cost:** free | **License:** GPL-3.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** signal-processing, python, reproducibility, astronomy | **Most students don't know this one**

- **What it is:** PyCBC is a Python toolkit for finding merging black holes and neutron stars in gravitational-wave data and estimating their parameters; it was used in the first direct detection, GW150914 [KNOWN].
- **What makes it hard:** Signals are far weaker than detector noise, so the search must compare data against huge banks of template waveforms and tell real events from glitches with known false-alarm rates [INFERRED]. Because claims of discovery rest on it, the software must be reproducible and statistically rigorous [INFERRED].
- **What you learn:** You learn signal processing, matched filtering and how scientific Python codes stay reproducible for major results [INFERRED]. The tutorials use real public LIGO data [INFERRED].
- **Start here:** Open the PyCBC-Tutorials repository linked from the PyCBC home page and run the first notebook in your browser to load real detector data.
- **Activity:** 396 stars; last push 2026-12-18 (GitHub API for gwastro/pycbc, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://pycbc.org/pycbc/latest/html/index.html>, <https://github.com/gwastro/pycbc>

### E3SM and SCREAM: DOE's exascale climate model

`se-e3sm-scream` | **Who:** DOE E3SM project (Sandia, LLNL, Argonne, ORNL, PNNL, LANL, LBNL and others) | **Level:** advanced | **Cost:** free | **License:** BSD-3-Clause | **Runs on your Mac or Linux laptop:** partly

**Topics:** climate, rewrite, gpu, frontier | **Most students don't know this one**

- **What it is:** E3SM is DOE's fully coupled Earth system model; its new SCREAM atmosphere was rebuilt from scratch in C++ with Kokkos and ran on nearly all of Frontier at about one simulated year per day at 3.25 km resolution [KNOWN].
- **What makes it hard:** Climate models are huge legacy Fortran codes, and SCREAM's team chose to rewrite a major component so it could run on both AMD and NVIDIA GPUs, the first climate model of its kind to do so, winning the first Gordon Bell Prize for Climate Modelling [KNOWN]. The repo warns its master branch is not validated and tells users to use maintenance branches, a sign of how heavy model validation is [KNOWN].
- **What you learn:** You learn the costs and payoffs of a full rewrite versus porting, and how a coupled model splits into components [INFERRED].
- **Start here:** Read the Kokkos blog post on the SCREAM Gordon Bell win, then browse the E3SM repo's components folder and list which component models it couples.
- **Activity:** 455 stars; last push 2026-12-19 (GitHub API for E3SM-Project/E3SM, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://kokkos.org/blog/gordon-bell-prize-2023/>, <https://github.com/E3SM-Project/E3SM>, <https://newsreleases.sandia.gov/cloud_models/>
