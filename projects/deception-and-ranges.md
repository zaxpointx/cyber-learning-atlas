# Deception, ranges and challenges

Cyber ranges, decoys and national challenges.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [NSA Codebreaker Challenge: a months-long, mission-style reverse engineering challenge for U.S. students](#nsa-codebreaker-challenge-a-months-long-mission-style-reverse-engineering-challenge-for-us-students) | intermediate | free | NSA's yearly long-form challenge for U.S. students: seven escalating tasks of reverse engineering and analysis in one story. |
| [Sandia Emulytics and minimega: building whole fake networks to study cyber attacks](#sandia-emulytics-and-minimega-building-whole-fake-networks-to-study-cyber-attacks) | advanced | free | Sandia's open source tools for building emulated networks and control systems to run repeatable cyber experiments. |
| [Shadow Figment: PNNL's physics-aware decoy for control systems](#shadow-figment-pnnls-physics-aware-decoy-for-control-systems) | advanced | paid | PNNL decoy that uses models of real physics to fool attackers inside a fake building or grid control system. |

### NSA Codebreaker Challenge: a months-long, mission-style reverse engineering challenge for U.S. students

`proj-nsa-codebreaker` | **Who:** National Security Agency | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** ctf, reverse-engineering, students, nsa | **Most students don't know this one**

- **What it is:** An annual NSA challenge, in its 12th year in 2025, open to anyone with an email address from a recognized U.S. school, where students work through seven tasks of rising difficulty in a realistic story [KNOWN]. Skills include reverse engineering, vulnerability research, cryptography and scripting [KNOWN].
- **What makes it unusual:** Unlike a quick CTF, it is one long investigation; the 2025 story has students helping an Air Force cyber squadron investigate odd behavior, and the 2024 story involved a threat to military vehicle software [KNOWN]. The 2024 round drew more than 7,200 students from 576 institutions, and finishers receive a medallion and a letter signed by the NSA Director [KNOWN].
- **What you learn:** You practice the full chain of an investigation (artifact, analysis, tool use, write-up) instead of isolated puzzles [INFERRED]. It is also a direct, legitimate line on a resume for government cyber jobs [INFERRED].
- **Start here:** Read the 2025 NSA press release and watch the kickoff video it links, then ask your school whether your student email counts as a recognized U.S. school address before the next round opens.
- **Sources (opened 2026-12-19):** <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4312875/nsas-12th-annual-codebreaker-challenge-is-underway-for-2025/>, <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4155277/georgia-tech-wins-nsas-codebreaker-challenge-for-fourth-consecutive-year>

### Sandia Emulytics and minimega: building whole fake networks to study cyber attacks

`proj-sandia-emulytics` | **Who:** Sandia National Laboratories | **Level:** advanced | **Cost:** free | **License:** GPL-3.0 (minimega) | **Runs on your Mac or Linux laptop:** unknown

**Topics:** cyber-ranges, emulation, virtualization, experiments | **Most students don't know this one**

- **What it is:** Sandia's nearly two-decade effort to combine large-scale network emulation, modeling and data analysis ('Emulytics') to answer quantitative questions about cyber systems [KNOWN]. Its open source pieces include minimega for launching and managing VMs from a laptop to big clusters, SCEPTRE for ICS and SCADA simulation, and Firewheel for experiment design [KNOWN].
- **What makes it unusual:** Instead of testing on real infrastructure, Sandia builds emulated copies, links virtual systems to physical hardware, generates workloads and captures data, then treats it like a science experiment [KNOWN]. Uses listed by Sandia include training, deception networks, defense optimization and risk studies [KNOWN].
- **What you learn:** You learn how cyber ranges are actually built underneath: VM orchestration, virtual networks and repeatable experiments [INFERRED]. It is the research version of a homelab, and the same thinking applies to testing any multi-machine system safely [INFERRED].
- **Start here:** Read the minimega quickstart in its docs, then on a Linux machine with KVM launch two small VMs on one virtual network and ping between them.
- **Activity:** 162 stars for minimega; last push 2026-12-17 (GitHub API for sandia-minimega/minimega, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.sandia.gov/emulytics/>, <https://github.com/sandia-minimega/minimega>, <https://sandia-minimega.github.io/minimega/>

### Shadow Figment: PNNL's physics-aware decoy for control systems

`proj-pnnl-shadow-figment` | **Who:** Pacific Northwest National Laboratory | **Level:** advanced | **Cost:** paid | **License:** n/a (patent pending, licensable from PNNL) | **Runs on your Mac or Linux laptop:** n/a

**Topics:** deception, ics, machine-learning, honeypots | **Most students don't know this one**

- **What it is:** A deception technology that lures attackers into a fake copy of a physical system; machine learning models of the real process make the decoy respond believably, so turning off a fan shows airflow dropping and temperature rising [KNOWN]. It targets building controls and grid infrastructure, won a 2021 R&D 100 Award and was licensed to a commercial deception vendor [KNOWN].
- **What makes it unusual:** Ordinary honeypots are static and experienced attackers spot them; Shadow Figment uses 'model-driven dynamic deception' so the fake physics stays consistent with the attacker's actions [KNOWN]. It is not open source, so you study it through PNNL's public descriptions and its patent application [KNOWN].
- **What you learn:** You learn why deception for industrial systems is harder than for IT: the fake has to obey physics, not just answer network requests [INFERRED]. It connects machine learning, control systems and security in one idea [INFERRED].
- **Start here:** Read PNNL's technology page and news story, then write a one-page design sketch of what a believable decoy for a simple home thermostat would need to fake.
- **Sources (opened 2026-12-19):** <https://www.pnnl.gov/news-media/pnnls-shadow-figment-technology-foils-cyberattacks>, <https://www.pnnl.gov/available-technologies/shadow-figment-model-driven-cyber-defense-control-systems>
