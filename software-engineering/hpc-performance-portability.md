# HPC and performance portability

One code base that runs fast on CPUs and on GPUs from different vendors.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [OLCF Frontier User Guide and programming environment](#olcf-frontier-user-guide-and-programming-environment) | intermediate | free | ORNL's public guide to programming and running jobs on Frontier, the exascale supercomputer in Oak Ridge. |
| [Kokkos: performance portability in C++](#kokkos-performance-portability-in-c) | advanced | free | Sandia's C++ library that lets one codebase run fast on CPUs and NVIDIA, AMD and Intel GPUs; it powered a Gordon Bell winning climate model. |
| [Legion: data-centric task-based parallel runtime](#legion-data-centric-task-based-parallel-runtime) | advanced | free | A task-based runtime from Stanford and LANL that infers parallelism from how tasks use data, separating correctness from performance tuning. |

### OLCF Frontier User Guide and programming environment

`se-olcf-frontier-docs` | **Who:** Oak Ridge Leadership Computing Facility (ORNL) | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** supercomputing, gpu, ornl, job-scheduling

- **What it is:** The public user guide for Frontier, ORNL's exascale machine, covering its environment modules (Lmod), compilers, MPI, AMD GPU programming with HIP, profiling and Slurm job launch [KNOWN]. Training slides from 2024 count 9,408 compute nodes, each with one AMD EPYC CPU and four MI250X GPUs that the system shows as eight GPUs [KNOWN].
- **What makes it hard:** Because each MI250X shows up as two GPUs, correctly binding CPU cores, GPUs and network cards per process is a real engineering task that the guide spends a lot of effort on [KNOWN for 8 visible GPUs, INFERRED for the binding effort]. Programs must choose among Cray, AMD ROCm and GCC compiler stacks [KNOWN].
- **What you learn:** You learn how real users interact with a top supercomputer: modules, compilers, job scripts and GPU mapping [INFERRED]. It is local to East Tennessee and matches what ORNL interns use [INFERRED].
- **Start here:** Read the Frontier User Guide sections 'System Overview' and 'Programming Environment', then write (but do not run) a small Slurm batch script that asks for one node and eight GPUs.
- **Sources (opened 2026-12-19):** <https://docs.olcf.ornl.gov/systems/frontier_user_guide.html>, <https://extremecomputingtraining.anl.gov/wp-content/uploads/sites/96/2024/08/ATPESC-2024-Track-2-Talk-2-Holmen-Frontier-Exascale-Architecture-AMD-MI250x-and-HPE-Slingshot.pdf>

### Kokkos: performance portability in C++

`se-kokkos` | **Who:** Sandia National Laboratories and partners (now a Linux Foundation project series) | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 with LLVM exception | **Runs on your Mac or Linux laptop:** yes

**Topics:** gpu, c++, performance-portability, templates

- **What it is:** Kokkos is a C++ programming model that lets one source code run fast on CPUs and on NVIDIA, AMD and Intel GPUs through backends such as CUDA, HIP, SYCL, OpenMP and C++ threads [KNOWN]. It was born inside Trilinos and became standalone in 2015 [KNOWN].
- **What makes it hard:** GPU vendors each push their own language, and memory layouts that are fast on a CPU are slow on a GPU, so Kokkos abstracts both where code runs (execution spaces) and where data lives (memory spaces) [KNOWN for spaces, INFERRED for the layout point]. The proof it works: the SCREAM climate model was rewritten in C++ on Kokkos, ran on nearly all of Frontier and won the first Gordon Bell Prize for Climate Modelling [KNOWN].
- **What you learn:** You learn the core idea behind every portable GPU framework: separate the algorithm from the hardware mapping [INFERRED]. LLNL's RAJA takes a similar approach, so learning Kokkos transfers [INFERRED].
- **Start here:** Watch Kokkos lecture 1 (Introduction) from the lecture series, then build the hello-world exercise from the kokkos-tutorials repo with the Serial or OpenMP backend on your laptop.
- **Activity:** about 2.7k stars per GitHub page copy (Oct to Dec 2026). Push date not checked yet.
- **Sources (opened 2026-12-19):** <https://github.com/kokkos/kokkos>, <https://kokkos.org/projects/kokkos-tutorials/>, <https://github.com/kokkos/kokkos-tutorials/wiki/Kokkos-Lecture-Series>, <https://kokkos.org/blog/gordon-bell-prize-2023/>

### Legion: data-centric task-based parallel runtime

`se-legion` | **Who:** Stanford University with Los Alamos National Laboratory, SLAC and NVIDIA | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** task-parallelism, runtime-systems, distributed, data-model | **Most students don't know this one**

- **What it is:** Legion is a programming model and runtime where programs are trees of tasks that declare which 'logical regions' of data they read or write, and the runtime infers parallelism and data movement [KNOWN].
- **What makes it hard:** Unlike MPI, where the programmer moves data by hand, Legion separates correctness from performance: separate 'mapper' code decides which processor runs a task and which memory holds data, and changing the mapper cannot change results [KNOWN]. Building a runtime that tracks data dependencies dynamically across thousands of nodes is a deep systems problem [INFERRED].
- **What you learn:** You learn a genuinely different mental model of parallel programming (declare data use, let the runtime schedule), which also underlies NVIDIA's Legate [INFERRED].
- **Start here:** Read the Legion overview page, then the Hello World and Tasks and Futures tutorials, and compare in a few sentences how you would write the same thing in MPI.
- **Activity:** about 780 stars per GitHub page copy (Oct to Dec 2026). Push date not checked yet.
- **Sources (opened 2026-12-19):** <https://legion.stanford.edu/overview>, <https://legion.stanford.edu/tutorial/hello_world.html>, <https://github.com/StanfordLegion/legion>
