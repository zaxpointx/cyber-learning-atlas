# Data and I/O at scale

Moving and storing petabytes to exabytes of science data.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [ADIOS2: the Adaptable I/O System](#adios2-the-adaptable-io-system) | intermediate | free | ORNL's I/O framework that lets simulations write petabytes or stream data live to analysis code through one swappable API. |
| [HDF5: a data format built to last decades](#hdf5-a-data-format-built-to-last-decades) | intermediate | free | The 1998 scientific data format that must still read every file it ever wrote, a lesson in long-term compatibility. |
| [Rucio and the Worldwide LHC Computing Grid](#rucio-and-the-worldwide-lhc-computing-grid) | advanced | free | The system that keeps exabytes of LHC data copied across 120+ sites worldwide using declarative replication rules. |

### ADIOS2: the Adaptable I/O System

`se-adios2` | **Who:** Oak Ridge National Laboratory with Kitware, LBNL, Georgia Tech and Rutgers | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** io, streaming, in-situ, ornl | **Most students don't know this one**

- **What it is:** ADIOS2 is an ORNL-led I/O framework for writing and streaming self-describing data, used by supercomputer codes that write and read up to several petabytes in one run [KNOWN]. It has a C++ core with Python, C, Fortran and Matlab bindings and releases about every six months [KNOWN].
- **What makes it hard:** At exascale, disks are far slower than compute, so ADIOS2 uses one API with swappable 'engines': write to files, or stream data over TCP, RDMA or MPI straight into analysis code running at the same time [KNOWN]. Keeping one API while the transport changes underneath is a strong abstraction design lesson [INFERRED].
- **What you learn:** You learn the step-based streaming model and why I/O, not math, often limits big simulations [INFERRED]. It is ORNL software you can install with pip or conda [INFERRED].
- **Start here:** Read the ADIOS2 introduction page, then follow its Python 'hello world' write and read example and switch the engine from file to another engine listed in the Supported Engines page.
- **Activity:** 335 stars; last push 2026-12-19 (GitHub API for ornladios/ADIOS2, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://adios2.readthedocs.io/en/latest/introduction/introduction.html>, <https://github.com/ornladios/ADIOS2>

### HDF5: a data format built to last decades

`se-hdf5` | **Who:** The HDF Group (spun out of NCSA) | **Level:** intermediate | **Cost:** free | **License:** BSD-style | **Runs on your Mac or Linux laptop:** yes

**Topics:** file-formats, compatibility, scientific-data, long-term-maintenance

- **What it is:** HDF5 is a self-describing file format and library for large scientific data [INFERRED]. The HDF project began at NCSA (University of Illinois) in 1987, and The HDF Group's own timeline marks 1998 as the start of its next era, when HDF5 appeared [KNOWN for 1987 and NCSA, INFERRED for HDF5 in 1998].
- **What makes it hard:** Science data has to stay readable for decades, so newer HDF5 libraries are built to read files written by older ones [INFERRED]. That means code changed today must still open data from the 1990s, while choosing file-format defaults that older readers can still handle [INFERRED].
- **What you learn:** You learn what long-term compatibility costs in a file format, a lesson that applies to any API or database schema [INFERRED]. ECP's PSIP pilot also used HDF5 to improve its process [KNOWN, see the IDEAS-ECP entry].
- **Start here:** Read the HDF5 backward/forward compatibility FAQ, then use h5py in Python to write a dataset with attributes and inspect it with h5dump.
- **Activity:** 1.0k stars; last push 2026-12-19 (GitHub API for HDFGroup/hdf5, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.hdfgroup.org/about-us/>, <https://github.com/HDFGroup/hdf5>

### Rucio and the Worldwide LHC Computing Grid

`se-rucio-wlcg` | **Who:** CERN, ATLAS collaboration and partners | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** distributed-data, declarative-systems, grid-computing, physics | **Most students don't know this one**

- **What it is:** Rucio is the distributed data management system built for ATLAS; ATLAS and CMS now each manage more than an exabyte with it, across over 120 sites for ATLAS, with tens of petabytes moved daily [KNOWN]. It runs on the WLCG, which links more than 170 computing sites in over 40 countries [KNOWN].
- **What makes it hard:** Users write declarative 'replication rules' (how many copies, where, for how long) and daemons make reality match, retrying through constant failures of disks and networks worldwide [KNOWN for rules and daemons, INFERRED for failure handling]. In 2018 its catalog already held about 960 million files [KNOWN].
- **What you learn:** You learn declarative, self-healing system design (like Kubernetes, but for data) and how a catalog stays consistent at billion-file scale [INFERRED]. DUNE, Belle II, LIGO/Virgo and SKA also use it [KNOWN].
- **Start here:** Read sections 2 and 3 of the Rucio paper (concepts and architecture), then draw the client, server, daemon and database layers and label where a replication rule is enforced.
- **Activity:** 328 stars; last push 2026-12-14 (GitHub API for rucio/rucio, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://ar5iv.labs.arxiv.org/html/1902.09857>, <https://ep-news-wp.web.cern.ch/?p=6782>, <https://wlcg-public.web.cern.ch/>, <https://github.com/rucio/rucio>
