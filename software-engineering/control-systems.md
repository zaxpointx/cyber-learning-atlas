# Control systems

Software that runs particle accelerators and big physical machines in real time.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [EPICS: control system software for accelerators and telescopes](#epics-control-system-software-for-accelerators-and-telescopes) | intermediate | free | The open-source control system that runs particle accelerators like ORNL's Spallation Neutron Source, with free ORNL training slides. |

### EPICS: control system software for accelerators and telescopes

`se-epics` | **Who:** EPICS collaboration (Argonne, ORNL SNS and many facilities) | **Level:** intermediate | **Cost:** free | **License:** EPICS Open License (BSD-like) | **Runs on your Mac or Linux laptop:** yes

**Topics:** control-systems, accelerators, real-time, ornl | **Most students don't know this one**

- **What it is:** EPICS is an open-source toolkit for distributed control systems that run particle accelerators, large experiments and telescopes; at Argonne's Advanced Photon Source about 800 Input/Output Controllers (IOCs) run almost every part of the machine [KNOWN].
- **What makes it hard:** Hundreds of networked computers must read and drive real hardware (magnets, vacuum, beam diagnostics) with soft real-time protocols, Channel Access and pvAccess, and stay up for years [KNOWN for protocols, INFERRED for uptime]. One SNS machine-protection IOC at ORNL runs about 60,000 records on 8 cores at about 2% load [KNOWN].
- **What you learn:** You learn process-variable based control, publish/subscribe over a network, and how labs keep decades-old control software running safely [INFERRED]. ORNL's SNS controls group publishes free training slides [KNOWN].
- **Start here:** Read the ORNL SNS 'EPICS Overview' training slides, then build EPICS Base on Linux or macOS and run a soft IOC with one record you can read using caget.
- **Activity:** Not checked yet. Run the GitHub API check in AGENTS.md section 5.
- **Sources (opened 2026-12-19):** <https://epics-controls.org/about/>, <https://controlssoftware.sns.ornl.gov/training/2026_USPAS/Presentations/01b%20EPICS%20Overview.pdf>, <https://github.com/epics-base/epics-base>
