# Scheduling and workflows

Deciding which job runs where on the biggest machines.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Flux: next-generation HPC resource manager](#flux-next-generation-hpc-resource-manager) | advanced | free | LLNL's graph-based, hierarchical job scheduler that runs El Capitan and also fits on a laptop. |

### Flux: next-generation HPC resource manager

`se-flux` | **Who:** Lawrence Livermore National Laboratory | **Level:** advanced | **Cost:** free | **License:** LGPL-3.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** scheduling, resource-management, workflows, distributed-systems | **Most students don't know this one**

- **What it is:** Flux is LLNL's open-source resource management and scheduling framework, running on the exascale El Capitan system as well as clouds and laptops [KNOWN]. It won a 2021 R&D 100 Award and joined the High Performance Software Foundation in 2026 [KNOWN].
- **What makes it hard:** Traditional schedulers think in whole nodes; Flux models resources as a graph (including things like I/O bandwidth) and allows nested Flux instances, each its own scheduler, to handle huge workflows of many small jobs [KNOWN]. Replacing the scheduler of a top supercomputer is like changing a plane's engine in flight [INFERRED].
- **What you learn:** You learn scheduling, hierarchical design and graph resource models, all relevant to cloud orchestrators like Kubernetes [INFERRED].
- **Start here:** Pull the fluxrm/flux-core Docker image and run 'flux start --test-size=8' to launch an eight-broker instance on your laptop, then submit a few jobs.
- **Activity:** 221 stars; last push 2026-12-19 (GitHub API for flux-framework/flux-core, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://computing.llnl.gov/projects/flux>, <https://github.com/flux-framework/flux-core>
