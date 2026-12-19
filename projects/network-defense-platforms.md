# Network defense platforms and evaluations

How defensive products are tested in public.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [MITRE ATT&CK Evaluations: public, unranked tests of security products against emulated adversaries](#mitre-attck-evaluations-public-unranked-tests-of-security-products-against-emulated-adversaries) | intermediate | free | MITRE's public, unranked tests of security products against realistic emulated intrusions, with all results published. |

### MITRE ATT&CK Evaluations: public, unranked tests of security products against emulated adversaries

`proj-attack-evaluations` | **Who:** MITRE | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** detection-testing, edr, adversary-emulation, benchmarks

- **What it is:** A program where vendors volunteer their defensive products to be tested against end-to-end intrusions that emulate real groups, with every result published [KNOWN]. The 2025 enterprise round emulated a Scattered Spider inspired intrusion and Mustang Panda, tested 11 vendors and for the first time included attacks that start and stay in the cloud [KNOWN].
- **What makes it unusual:** MITRE deliberately does not rank vendors, which forces readers to interpret raw detection data instead of trusting a score [KNOWN]. The 2025 round added the Reconnaissance tactic and rebalanced scoring toward high-fidelity alerts to reduce alert fatigue [KNOWN]. This is a separate project from the ATT&CK knowledge base already in the atlas: it is the measurement program built on top of it [INFERRED].
- **What you learn:** You learn how to read detection results critically, and why '100 percent detection' marketing claims mean little without context [INFERRED]. It is a model of a fair, open test methodology for defensive tools [INFERRED].
- **Start here:** Read MITRE's December 2025 release on the latest round, then open the public results site and compare how two vendors handled the same single step of one scenario.
- **Sources (opened 2026-12-19):** <https://www.mitre.org/news-insights/news-release/mitre-attck-evaluations-advance-cloud-security-and-counter-espionage>, <https://www.mitre.org/news-insights/impact-story/mitre-attck-evaluations-indispensable-resource-global-cyber-defenders>, <https://github.com/center-for-threat-informed-defense/adversary_emulation_library>
