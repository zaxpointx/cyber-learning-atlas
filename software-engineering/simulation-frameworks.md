# Simulation frameworks

Codes that model reactors, particles, grids and physics.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [GridLAB-D: power distribution grid simulator](#gridlab-d-power-distribution-grid-simulator) | intermediate | free | PNNL's open-source agent-based simulator of power distribution grids, from feeders down to household appliances and markets. |
| [OpenMC: open-source Monte Carlo reactor physics](#openmc-open-source-monte-carlo-reactor-physics) | intermediate | free | An MIT and Argonne open-source Monte Carlo code for nuclear reactor physics, with a Python API you can run on a laptop. |
| [AMReX: adaptive mesh refinement framework](#amrex-adaptive-mesh-refinement-framework) | advanced | free | Berkeley Lab's framework for simulations whose grid refines itself where needed, powering exascale cosmology, combustion and accelerator codes. |
| [Geant4: simulating particles passing through matter](#geant4-simulating-particles-passing-through-matter) | advanced | free | CERN's 20-plus-year-old C++ toolkit for simulating radiation in matter, used from the LHC to satellites to cancer therapy. |
| [MOOSE: multiphysics framework at Idaho National Laboratory](#moose-multiphysics-framework-at-idaho-national-laboratory) | advanced | free | Idaho National Laboratory's open multiphysics framework for nuclear and energy simulations, running 10 million tests a week. |

### GridLAB-D: power distribution grid simulator

`se-gridlabd` | **Who:** Pacific Northwest National Laboratory (for DOE Office of Electricity) | **Level:** intermediate | **Cost:** free | **License:** LGPL-2.1 | **Runs on your Mac or Linux laptop:** partly

**Topics:** power-grid, discrete-event-simulation, agents, energy | **Most students don't know this one**

- **What it is:** GridLAB-D is PNNL's open-source, agent-based simulator of power distribution grids, modeling feeders, buildings, appliances, generators, storage and retail electricity markets; it was first open-sourced in April 2008 [KNOWN].
- **What makes it hard:** It mixes event-driven simulation (agents report when their next event is) with a fixed sub-second timestep during transients, so time itself is a design problem [KNOWN]. Simulating thousands of homes and devices interacting with a grid is a large agent-based systems problem [INFERRED].
- **What you learn:** You learn discrete-event simulation, agent design and the basics of how the electric grid works, a field with big job demand [INFERRED].
- **Start here:** Read sections 1 to 3 of the GridLAB-D arXiv paper on its agent and time model, then build GridLAB-D from the GitHub repo in a Linux VM and run one of its sample models.
- **Activity:** 225 stars; last push 2026-12-16 (GitHub API for gridlab-d/gridlab-d, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://arxiv.org/pdf/1405.3136>, <https://github.com/gridlab-d/gridlab-d>

### OpenMC: open-source Monte Carlo reactor physics

`se-openmc` | **Who:** MIT and Argonne National Laboratory, with community contributors | **Level:** intermediate | **Cost:** free | **License:** MIT/X | **Runs on your Mac or Linux laptop:** yes

**Topics:** nuclear, monte-carlo, python-api, simulation | **Most students don't know this one**

- **What it is:** OpenMC is a Monte Carlo neutron and photon transport code for reactor and fusion analysis, started at MIT in 2011, supporting CSG or CAD geometry and hybrid MPI plus OpenMP parallelism [KNOWN].
- **What makes it hard:** Reactor physics codes were historically closed, export-sensitive and Fortran-heavy; OpenMC was built from scratch with modern design and a Python API, open to anyone [KNOWN for from-scratch and modern design, INFERRED for the history]. Monte Carlo transport has irregular memory access that is hard to make fast on GPUs [INFERRED].
- **What you learn:** You learn how a modern scientific code pairs a fast C++ core with a Python front end for building models [INFERRED].
- **Start here:** Install OpenMC with conda per its Quick Install Guide, then run the 'pin cell' example from the documentation and read the k-effective result.
- **Activity:** 1.2k stars; last push 2026-12-19 (GitHub API for openmc-dev/openmc, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://docs.openmc.org/>, <https://github.com/openmc-dev/openmc>, <https://www.osti.gov/biblio/1564957>

### AMReX: adaptive mesh refinement framework

`se-amrex` | **Who:** Lawrence Berkeley National Laboratory with ECP partners | **Level:** advanced | **Cost:** free | **License:** BSD-3-Clause | **Runs on your Mac or Linux laptop:** yes

**Topics:** adaptive-mesh, load-balancing, gpu, frameworks | **Most students don't know this one**

- **What it is:** AMReX is a framework for massively parallel block-structured adaptive mesh refinement, in 1D, 2D and 3D, with hybrid MPI plus CUDA, HIP or SYCL [KNOWN]. ECP applications built on it include WarpX, Pele combustion, ExaSky and MFiX-Exa [KNOWN].
- **What makes it hard:** AMR puts fine grid cells only where the physics is interesting, so the mesh changes during the run and work must be rebalanced across thousands of GPUs over and over [INFERRED]. A single framework serving cosmology, combustion and particle accelerators must keep its abstractions general [INFERRED].
- **What you learn:** You learn load balancing, domain decomposition and how a shared framework multiplies the impact of a small core team [INFERRED].
- **Start here:** Read the AMReX Introduction page, then build and run the 'HeatEquation' tutorial from the AMReX tutorials on your laptop CPU.
- **Activity:** 840 stars; last push 2026-12-19 (GitHub API for AMReX-Codes/amrex, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://amrex-codes.github.io/amrex/docs_html/Introduction.html>, <https://github.com/AMReX-Codes/amrex>

### Geant4: simulating particles passing through matter

`se-geant4` | **Who:** Geant4 international collaboration (CERN and partners) | **Level:** advanced | **Cost:** free | **License:** Open source (Geant4 license, see repo LICENSE) | **Runs on your Mac or Linux laptop:** yes

**Topics:** monte-carlo, physics-simulation, c++, toolkits

- **What it is:** Geant4 is a C++ toolkit that simulates how particles and radiation travel through matter, used by every major LHC experiment, ESA space radiation tools and medical physics tools like GATE and TOPAS [KNOWN].
- **What makes it hard:** One codebase must carry physics models trusted for detector design, satellite radiation safety and cancer therapy planning, so validation against experiment is central [KNOWN for uses, INFERRED for validation]. Its reference paper dates to 2003, so it is a long-lived object-oriented framework with a huge user base [KNOWN for the 2003 paper].
- **What you learn:** You learn plugin-style physics lists, Monte Carlo simulation design and how a toolkit (not an app) is structured [INFERRED].
- **Start here:** Install Geant4 (conda-forge or source), build and run basic example B1 from the Geant4 examples, and change the target material in its detector construction file.
- **Activity:** 896 stars; last push 2026-12-04 (GitHub API for Geant4/geant4, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://geant4.web.cern.ch/about/>, <https://github.com/Geant4/geant4>

### MOOSE: multiphysics framework at Idaho National Laboratory

`se-moose` | **Who:** Idaho National Laboratory | **Level:** advanced | **Cost:** free | **License:** LGPL-2.1 | **Runs on your Mac or Linux laptop:** yes

**Topics:** multiphysics, nuclear, testing, frameworks | **Most students don't know this one**

- **What it is:** MOOSE is INL's open-source parallel finite element framework for building multiphysics applications (nuclear, geothermal, seismic and more), scaling past 30,000 cores [KNOWN]. It reports 200+ contributors and over 10 million tests run per week [KNOWN].
- **What makes it hard:** Nuclear codes face quality assurance audits, and MOOSE has been through multiple peer reviews and Software Quality Assurance audits while still accepting open contributions [KNOWN]. Running ten million tests a week across many downstream apps is an extreme continuous-integration operation [KNOWN for test count, INFERRED for the scale].
- **What you learn:** You learn how a framework lets scientists write physics as small plug-in objects while the framework handles parallelism, meshes and solvers [INFERRED]. It shows testing culture at a nuclear lab [INFERRED].
- **Start here:** Follow the MOOSE install guide (conda based), then do the first step of the 'Creating an Application' tutorial and run its included test suite.
- **Activity:** 2.4k stars; last push 2026-12-19 (GitHub API for idaholab/moose, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://mooseframework.inl.gov/index.html>, <https://github.com/idaholab/moose>, <https://ar5iv.arxiv.org/html/1911.04488>
