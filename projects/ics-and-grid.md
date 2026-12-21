# ICS and the grid

Defending power, water and industrial control systems.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Cyber-Informed Engineering (CIE): engineering out cyber risk instead of patching it](#cyber-informed-engineering-cie-engineering-out-cyber-risk-instead-of-patching-it) | intermediate | free | DOE and INL's method for designing plants and grids so a cyber intrusion cannot easily cause physical damage. |
| [CyOTE: catching attacks on energy control systems earlier, with real incident case studies](#cyote-catching-attacks-on-energy-control-systems-earlier-with-real-incident-case-studies) | intermediate | free | INL and DOE program that studies real control system attacks to teach operators which early warning signs they can catch. |
| [Malcolm, INL and CISA's network traffic analysis suite with deep industrial protocol support](#malcolm-inl-and-cisas-network-traffic-analysis-suite-with-deep-industrial-protocol-support) | intermediate | free | INL and CISA's one-box network analysis kit that understands power, water and factory protocols, not just IT traffic. |

### Cyber-Informed Engineering (CIE): engineering out cyber risk instead of patching it

`proj-inl-cie` | **Who:** Idaho National Laboratory and the U.S. Department of Energy | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** ics, grid-security, safety-engineering, resilience | **Most students don't know this one**

- **What it is:** An engineering method, championed by INL and set as a DOE national strategy in 2022 at Congress's direction (FY2020 NDAA section 5726), that designs physical systems so a hacker with full digital access still cannot easily cause physical harm [KNOWN]. It uses tools like manual overrides, analog backups and functional isolation [KNOWN].
- **What makes it unusual:** It flips the usual question from 'how do we keep attackers out' to 'what is the worst physical outcome, and how do we make it impossible even if they get in' [KNOWN]. Its 12 principles include Consequence-Focused Design, Engineered Controls, Design Simplification and Planned Resilience with No Assumed Security [KNOWN]. INL offers free workbooks for real systems such as substations, water systems and microgrids [KNOWN].
- **What you learn:** You learn to think like a safety engineer and a security engineer at once, which is the core skill for grid and plant security jobs at labs like INL and ORNL [INFERRED]. It is a strong counterweight to tool-centered security study [INFERRED].
- **Start here:** Read the 12 CIE principles in the DOE National CIE Strategy PDF, then pick one INL CIE workbook (for example the water system one) and answer its guided questions about a made-up plant.
- **Sources (opened 2026-12-19):** <https://inl.gov/cie/>, <https://www.energy.gov/sites/default/files/2022-06/FINAL%20DOE%20National%20CIE%20Strategy%20-%20June%202022_0.pdf>

### CyOTE: catching attacks on energy control systems earlier, with real incident case studies

`proj-inl-cyote` | **Who:** Idaho National Laboratory for DOE CESER | **Level:** intermediate | **Cost:** free | **License:** n/a (tools limited to non-commercial use) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** ics, detection, incident-analysis, attack-for-ics | **Most students don't know this one**

- **What it is:** A DOE program led by INL that helps energy operators spot adversary techniques in their operational technology by tying everyday anomalies (alarm logs, remote logins, HMI behavior) to MITRE ATT&CK for ICS [KNOWN]. It publishes case studies of real incidents and a Bayesian attack model built from 27 documented incidents [KNOWN].
- **What makes it unusual:** Its core ideas are 'perception' and 'comprehension': noticing small observables and anomalies before the 'triggering event' when damage becomes obvious [KNOWN]. The case studies work backward from real attacks, such as a 2019 Kansas water plant intrusion by a former employee using shared remote access credentials that were never revoked, to show which early signs operators could have caught [KNOWN].
- **What you learn:** You learn to read an ICS incident as a timeline of observable clues, which is exactly how detection engineers think [INFERRED]. The case study format is a model for writing your own incident analyses [INFERRED].
- **Start here:** Read the CyOTE Kansas Water Utility case study PDF and list, in your own words, the three earliest observables an operator might have noticed.
- **Sources (opened 2026-12-19):** <https://cyote.inl.gov>, <https://www.energy.gov/sites/default/files/2021-09/CyOTE_Fact_Sheet_508.pdf>, <https://cyote.inl.gov/content/uploads/24/2025/12/CyOTE-Case-Study_Kansas-Water-Utility.pdf>

### Malcolm, INL and CISA's network traffic analysis suite with deep industrial protocol support

`proj-inl-malcolm` | **Who:** Idaho National Laboratory with CISA | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** network-analysis, ics, ot-protocols, zeek | **Most students don't know this one**

- **What it is:** A container-based suite that takes packet captures or live traffic, runs them through Zeek, Suricata and Arkime, and indexes everything in OpenSearch with dashboards, developed by INL in partnership with CISA [KNOWN]. It includes a hardened sensor distribution called Hedgehog Linux for passive capture [KNOWN].
- **What makes it unusual:** Its focus is operational technology: INL lists dashboards for protocols like BACnet, DNP3, Modbus, EtherNet/IP, PROFINET, S7comm and OPC UA, and claims it supports more OT protocols than other open source or paid tools [KNOWN]. It packages tools that the atlas already covers (Zeek, Suricata, Arkime) into one opinionated, field-deployable kit, which is a different lesson than any single tool [INFERRED].
- **What you learn:** You learn what power plant, water and factory networks actually say on the wire, which very few IT students ever see [INFERRED]. It also shows how a national lab designs a tool for analysts who deploy to a site for a few days and must be productive fast [INFERRED].
- **Start here:** Install Malcolm in a Linux VM with Docker following its docs, then upload a public sample ICS packet capture through the browser upload page and explore the Modbus or DNP3 dashboard.
- **Activity:** 2.7k stars; last push 2026-12-18 (GitHub API for cisagov/Malcolm, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://inl.gov/national-security/ics-malcolm/>, <https://inl.gov/content/uploads/2023/07/Network-Traffic-Analysis-with-Malcolm.pdf>, <https://github.com/cisagov/Malcolm>
