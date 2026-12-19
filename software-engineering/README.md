# Software engineering atlas

The hardest, most instructive software projects on the planet, and the best guides for learning from them. National labs, NASA, CERN, the exascale program, big open-source systems and the best free courses, each explained in plain words: what it is, what makes it hard, what you learn, and one concrete first step.

> Independent learning project. Not affiliated with, sponsored by or endorsed by any lab, agency or company listed here. Public sources only. First full check: 2026-12-19.

**Key takeaway:** the hardest software is not hard because of clever code. It is hard because it must stay correct under failure (FoundationDB, SQLite, TigerBeetle), run fast on machines that change every few years (Kokkos, E4S, Frontier), or never be patched once it leaves the ground (F Prime, cFS). The teams that win all invest more in testing and tooling than in features. [INFERRED]

## How to use it

- **Agents:** search the index with `python3 scripts/search.py <words> --topic software-engineering`. Every entry has an `id` like `se-kokkos`, and its row in `index/entries.csv` points to the page that holds it.
- **People:** pick a category below, read the one-line table at the top of the page, then open the entry. Each one ends with **Start here**, a first step you can do on your Mac or a Linux laptop.
- **Tags:** **[KNOWN]** is stated in the linked source, **[INFERRED]** is our reasoning, **[UNKNOWN]** was looked for and not found.

## Categories (56 entries)

### How software is proven correct and kept running

| Category | Entries | What it covers |
|---|---|---|
| [Verification and testing](verification-and-testing.md) | 3 | How the best teams prove software works: coverage, fault injection, simulation, model checking. |
| [Distributed systems](distributed-systems.md) | 3 | Many machines that must agree, survive failures and stay correct. |
| [Databases and storage](databases-and-storage.md) | 1 | Software that must never lose or corrupt data. |
| [Operating systems and kernels](operating-systems.md) | 2 | The layer everything else trusts. |
| [Compilers and languages](compilers-and-languages.md) | 2 | Programs that turn programs into programs, where one bug breaks everyone. |
| [Security architecture](security-architecture.md) | 1 | Designs that limit the damage when code is wrong. |
| [Reliability and operations](reliability-and-operations.md) | 4 | Running systems in production and learning from outages. |

### National labs, supercomputers and big science

| Category | Entries | What it covers |
|---|---|---|
| [HPC and performance portability](hpc-performance-portability.md) | 3 | One code base that runs fast on CPUs and on GPUs from different vendors. |
| [Numerical libraries](numerical-libraries.md) | 3 | Math libraries that thousands of science codes build on. |
| [Packaging, builds and containers](package-and-build.md) | 3 | Getting hundreds of libraries to build together on supercomputers. |
| [Scheduling and workflows](scheduling-and-workflows.md) | 1 | Deciding which job runs where on the biggest machines. |
| [Data and I/O at scale](data-and-io.md) | 3 | Moving and storing petabytes to exabytes of science data. |
| [Simulation frameworks](simulation-frameworks.md) | 5 | Codes that model reactors, particles, grids and physics. |
| [Science at scale](science-at-scale.md) | 3 | Software behind climate models, the LHC and gravitational waves. |
| [Flight and safety-critical software](flight-and-safety-critical.md) | 2 | Code that flies spacecraft and cannot be patched by walking over to it. |
| [Control systems](control-systems.md) | 1 | Software that runs particle accelerators and big physical machines in real time. |

### Learning paths

| Category | Entries | What it covers |
|---|---|---|
| [Classic code to read](classic-code-reading.md) | 3 | Small, famous code bases that teach by example. |
| [Engineering practice guides](engineering-practice-guides.md) | 5 | How labs and NASA say software should be built. |
| [Courses and books](courses-and-books.md) | 6 | The best free (and a few paid) ways to learn this material. |
| [Practice and challenges](practice-and-challenges.md) | 2 | Build-it-yourself exercises with real feedback. |

## Ten picks most students have never heard of

1. [How SQLite is tested](verification-and-testing.md#how-sqlite-is-tested-590x-more-test-code-than-product-code): about 590 times more test code than library code, 100% MC/DC coverage (the avionics bar), and simulated power loss. [KNOWN]
2. [FoundationDB deterministic simulation](verification-and-testing.md#foundationdb-deterministic-simulation-testing): a whole cluster run inside one repeatable process, with about a trillion CPU-hours of simulation so far. [KNOWN]
3. [TigerBeetle's TIGER_STYLE](databases-and-storage.md#tigerbeetle-tiger_style-and-the-vopr-simulator): NASA-style coding rules, assertions left on in production, and a seed-replayable fault simulator. [KNOWN]
4. [TLA+ at AWS](verification-and-testing.md#tla-and-how-aws-used-formal-methods): a DynamoDB bug that needed 35 steps to show up was found by a model checker, not by tests. [KNOWN]
5. [EPICS](control-systems.md#epics-control-system-software-for-accelerators-and-telescopes): the control system behind ORNL's Spallation Neutron Source, with free ORNL training slides. [KNOWN]
6. [Rucio and the LHC grid](data-and-io.md#rucio-and-the-worldwide-lhc-computing-grid): exabytes of physics data kept in the right places by rules, not scripts. [KNOWN]
7. [E3SM and SCREAM](science-at-scale.md#e3sm-and-scream-does-exascale-climate-model): a climate model's atmosphere rewritten from scratch in C++ and Kokkos to run on Frontier. [KNOWN]
8. [MOOSE at Idaho National Laboratory](simulation-frameworks.md#moose-multiphysics-framework-at-idaho-national-laboratory): about 10 million tests a week, and nuclear quality assurance audits. [KNOWN]
9. [Flux](scheduling-and-workflows.md#flux-next-generation-hpc-resource-manager): the scheduler for one of the world's largest supercomputers, which also starts on a laptop. [KNOWN]
10. [TeX's bug reward](classic-code-reading.md#tex-and-its-doubling-bug-bounty): $327.68 per bug, decades in, a lesson in finishing software. [KNOWN]

## Where ORNL fits

Several entries are ORNL work or run at ORNL: [ADIOS2](data-and-io.md#adios2-the-adaptable-io-system), [EPICS at SNS](control-systems.md#epics-control-system-software-for-accelerators-and-telescopes), the [Frontier user documentation](hpc-performance-portability.md) and [E3SM on Frontier](science-at-scale.md). For how ORNL's own public code is built, see the ORNL research repo's [engineering patterns guide](https://github.com/zaxpointx/ornl-public-tech-research/blob/main/lessons/engineering-patterns.md). [KNOWN]

## A path through it

1. **Foundations (free):** [Operating Systems: Three Easy Pieces](courses-and-books.md), then [Crafting Interpreters](compilers-and-languages.md).
2. **Testing like the best:** the [SQLite testing page](verification-and-testing.md), the [JPL Power of Ten rules](engineering-practice-guides.md), then [TIGER_STYLE](databases-and-storage.md).
3. **Distributed systems:** [Raft](distributed-systems.md), [Gossip Glomers](practice-and-challenges.md), then [MIT 6.5840](courses-and-books.md) labs.
4. **Lab-scale science software:** [Spack](package-and-build.md), [Kokkos](hpc-performance-portability.md), then one simulation framework that matches your interest.
5. **Safety-critical:** [F Prime](flight-and-safety-critical.md) and the [NASA software handbook](engineering-practice-guides.md).

Each step: read, build the smallest working thing, and write a short note on what surprised you. [INFERRED]
