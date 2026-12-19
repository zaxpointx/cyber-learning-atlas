# Packaging, builds and containers

Getting hundreds of libraries to build together on supercomputers.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Charliecloud: unprivileged containers for HPC](#charliecloud-unprivileged-containers-for-hpc) | intermediate | free | LANL's tiny container runtime that runs Docker images on supercomputers without root, relying on Linux user namespaces. |
| [E4S: the Extreme-scale Scientific Software Stack](#e4s-the-extreme-scale-scientific-software-stack) | intermediate | free | A curated stack of 100+ DOE HPC libraries built with Spack and shipped as containers, the integration layer of the exascale program. |
| [Spack: the HPC package manager](#spack-the-hpc-package-manager) | intermediate | free | LLNL's package manager that installs many versions and builds of the same scientific software side by side; the backbone of DOE's software stack. |

### Charliecloud: unprivileged containers for HPC

`se-charliecloud` | **Who:** Los Alamos National Laboratory | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** containers, linux-namespaces, security, hpc | **Most students don't know this one**

- **What it is:** Charliecloud runs Docker-style containers on supercomputers using Linux user namespaces, with no daemon, no root, no sudo and no setuid helpers [KNOWN]. The original LANL design aimed for under 500 lines of code [KNOWN].
- **What makes it hard:** Shared supercomputers cannot give users root, which rules out normal Docker, so Charliecloud leans entirely on the Linux kernel for security instead of keeping its own security boundary [KNOWN]. Its 'small is secure' philosophy is the opposite of most container tools [INFERRED].
- **What you learn:** You learn how containers really work underneath (namespaces, mount points) and the security reasoning behind unprivileged design [INFERRED].
- **Start here:** Read the charliecloud(7) man page, then in a Linux VM install Charliecloud from your distro and run a small Alpine image with ch-image and ch-run as a normal user.
- **Activity:** Hosted on GitLab, issues on GitHub (hpc/charliecloud); activity not checked.
- **Sources (opened 2026-12-19):** <https://www.osti.gov/biblio/1296650>, <https://manpages.ubuntu.com/manpages/resolute/man7/charliecloud.7.html>, <https://gitlab.com/charliecloud/charliecloud>

### E4S: the Extreme-scale Scientific Software Stack

`se-e4s` | **Who:** DOE Exascale Computing Project (multi-lab, led from University of Oregon and Sandia) | **Level:** intermediate | **Cost:** free | **License:** MIT (stack); each package keeps its own license | **Runs on your Mac or Linux laptop:** partly

**Topics:** software-distribution, spack, containers, hpc | **Most students don't know this one**

- **What it is:** E4S is a curated, tested bundle of the DOE's scientific HPC libraries and tools (MPI, PETSc, Trilinos, HDF5, ParaView and more), shipped as containers and from-source builds made with Spack [KNOWN]. The ECP paper describes it as more than 100 primary products plus hundreds of dependencies [KNOWN].
- **What makes it hard:** Making 100+ independently written products, each with its own release schedule and dependency choices, install together and agree on versions across CPUs and three GPU vendors is a combinatorial nightmare [INFERRED]. E4S solves it with Spack, binary caches and containers so the whole stack can be rebuilt fast [KNOWN]. It is the integration layer most software engineers never see: the part where other people's code has to work together.
- **What you learn:** You learn what a software distribution really is (curation, compatibility testing, release notes) rather than just a package list [INFERRED]. It shows why version pinning and reproducible builds matter when scientists need a result to rebuild in five years [INFERRED].
- **Start here:** Read the E4S introduction page, then open the newest release notes listed there and pick three packages you recognize; note which versions they pin and why that might matter.
- **Sources (opened 2026-12-19):** <https://e4s.readthedocs.io/en/latest/introduction.html>, <https://arxiv.org/pdf/2311.06995>, <https://jlse.anl.gov/projects/exascale-computing-projects-ecp/e4s-extreme-scale-scientific-software-stack>

### Spack: the HPC package manager

`se-spack` | **Who:** Lawrence Livermore National Laboratory and open-source community | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 or MIT (dual) | **Runs on your Mac or Linux laptop:** yes

**Topics:** package-manager, build-systems, reproducibility, dependencies

- **What it is:** Spack builds and installs many versions and configurations of the same software side by side, on Linux, macOS, Windows and supercomputers, using a 'spec' syntax for versions, compilers and options [KNOWN]. It is the build layer under E4S [KNOWN].
- **What makes it hard:** Scientific software must be built with a specific compiler, MPI, GPU toolkit and set of options, and two codes on the same machine often need conflicting versions [INFERRED]. Spack treats this as a constraint-solving problem and makes installs non-destructive so many configurations coexist [KNOWN for coexistence, INFERRED for the solver framing].
- **What you learn:** You learn dependency resolution, build reproducibility and environments far more deeply than pip or npm teach [INFERRED]. Writing a Spack package recipe is a compact lesson in how builds really work [INFERRED].
- **Start here:** Run the official tutorial container (docker run -it spack/tutorial) and do the 'Basic Installation' and 'Environments' sections of Spack 101.
- **Activity:** about 5.1k stars per GitHub page copy (Oct to Dec 2026). Push date not checked yet.
- **Sources (opened 2026-12-19):** <https://github.com/spack/spack>, <https://spack-tutorial.readthedocs.io/en/radiuss22/>, <https://e4s.readthedocs.io/en/latest/introduction.html>
