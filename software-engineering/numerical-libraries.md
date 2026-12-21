# Numerical libraries

Math libraries that thousands of science codes build on.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [MFEM: high-order finite elements from laptop to GPU supercomputer](#mfem-high-order-finite-elements-from-laptop-to-gpu-supercomputer) | advanced | free | LLNL's finite element library that runs from laptops to GPU supercomputers, taught through excellent numbered examples. |
| [PETSc: Portable, Extensible Toolkit for Scientific Computation](#petsc-portable-extensible-toolkit-for-scientific-computation) | advanced | free | Argonne's decades-old parallel solver toolkit, a model of stable, run-time configurable library design. |
| [Trilinos: a 35+ package scientific library federation](#trilinos-a-35-package-scientific-library-federation) | advanced | free | Sandia's federation of 35+ solver and discretization packages, a case study in governing a huge multi-team codebase. |

### MFEM: high-order finite elements from laptop to GPU supercomputer

`se-mfem` | **Who:** Lawrence Livermore National Laboratory | **Level:** advanced | **Cost:** free | **License:** BSD-3-Clause | **Runs on your Mac or Linux laptop:** yes

**Topics:** finite-elements, gpu, c++, examples | **Most students don't know this one**

- **What it is:** MFEM is a modular parallel C++ library for finite element methods, with GPU support through CUDA, HIP, OCCA, RAJA and OpenMP since version 4.0 [KNOWN]. It is part of the ECP CEED effort and is used by projects such as BLAST and VisIt [KNOWN].
- **What makes it hard:** It had to add GPU backends to an existing CPU library without breaking users, offering several backends at once [KNOWN for backends, INFERRED for the challenge]. High-order methods trade simple loops for dense math that suits GPUs, which forces careful kernel design [INFERRED].
- **What you learn:** Its numbered example programs (ex1, ex2...) are a model of teaching a library through runnable, growing examples [INFERRED]. You also see one way to retrofit GPU support into mature code [INFERRED].
- **Start here:** Open the ex1 Jupyter notebook linked from mfem.org (Poisson problem), then build ex1 locally and view the output in GLVis.
- **Activity:** Not checked yet. Run the GitHub API check in AGENTS.md section 5.
- **Sources (opened 2026-12-19):** <https://github.com/mfem/mfem>, <https://mfem.org>

### PETSc: Portable, Extensible Toolkit for Scientific Computation

`se-petsc` | **Who:** Argonne National Laboratory and the PETSc team | **Level:** advanced | **Cost:** free | **License:** BSD-2-Clause | **Runs on your Mac or Linux laptop:** yes

**Topics:** solvers, c, api-design, mpi

- **What it is:** PETSc provides parallel linear, nonlinear, time-stepping and optimization solvers for problems described by partial differential equations, with C, Python and Fortran interfaces, using MPI [KNOWN]. Its copyright notice goes back to 1991 [KNOWN].
- **What makes it hard:** It has kept a stable, composable API for over three decades while hardware went from single CPUs to GPU supercomputers [INFERRED from the 1991 copyright and current releases]. Its design lets users swap solvers and preconditioners at run time from the command line, which is unusual extensibility for numerical code [INFERRED]. Its core team won the 2015 SIAM/ACM Prize in Computational Science and Engineering [KNOWN].
- **What you learn:** You learn plugin-style object design in plain C and how to make a library whose behavior is configured rather than recompiled [INFERRED].
- **Start here:** Work through the PETSc tutorial 'linear elliptic PDE on a 2D grid' from the tutorials page and rerun it with two different solver options to see run-time configuration.
- **Activity:** Hosted on GitLab, not GitHub; activity not checked.
- **Sources (opened 2026-12-19):** <https://petsc.org/release/tutorials/>, <https://en.wikipedia.org/wiki/Portable,_Extensible_Toolkit_for_Scientific_Computation>, <https://gitlab.com/petsc/petsc>

### Trilinos: a 35+ package scientific library federation

`se-trilinos` | **Who:** Sandia National Laboratories | **Level:** advanced | **Cost:** free | **License:** Per package; mostly BSD, some (L)GPL | **Runs on your Mac or Linux laptop:** yes

**Topics:** solvers, monorepo, governance, cmake

- **What it is:** Trilinos is a collection of more than 35 packages for linear and nonlinear solvers, discretization and analysis, organized into five product areas, used to solve large engineering and science problems on supercomputers [KNOWN].
- **What makes it hard:** It started as three packages and grew into a federation, so its hardest problem is governance: each package has a point of contact, defined dependencies and CI, and changes must pass tests and review [KNOWN]. It built its own CMake-based system, TriBITS, to manage package-by-package builds and test reporting, and it is retiring its older Epetra stack in favor of Kokkos-based Tpetra [KNOWN].
- **What you learn:** You see how a giant monorepo of semi-independent libraries stays buildable, and what a large deprecation and migration looks like in practice [INFERRED].
- **Start here:** Read sections 1 and 2 of the 2025 Trilinos overview paper on arXiv, then sketch its five product areas and the dependency arrow from Tpetra to Kokkos.
- **Activity:** 1.5k stars; last push 2026-12-19 (GitHub API for trilinos/Trilinos, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://arxiv.org/html/2503.08126v2>, <https://github.com/trilinos/Trilinos>
