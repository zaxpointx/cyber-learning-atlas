# Threat intelligence sharing

Sharing indicators and context between defenders.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [MISP (open threat intelligence sharing platform)](#misp-open-threat-intelligence-sharing-platform) | intermediate | free | The open platform CERTs and companies use to share threat indicators with trust controls built in. |

### MISP (open threat intelligence sharing platform)

`proj-misp` | **Who:** MISP project (core team at CIRCL, Luxembourg's CERT) | **Level:** intermediate | **Cost:** free | **License:** AGPL-3.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** threat-intelligence, ioc-sharing, cert, data-models | **Most students don't know this one**

- **What it is:** Open source software for collecting, storing and sharing cybersecurity indicators and threat information about malware, fraud and vulnerabilities, plus a shared data format, taxonomies, galaxies and warning lists [KNOWN]. It is a volunteer-led community project whose lead developer works at CIRCL, co-funded by the European Union [KNOWN].
- **What makes it unusual:** The hard part of threat intelligence is not the software but trust between organizations, and MISP builds that into the platform with sharing groups, distribution levels and taxonomies such as the Traffic Light Protocol [INFERRED]. Warning lists flag indicators that are probably false positives (like big cloud IP ranges), a detail many intel tools miss [INFERRED].
- **What you learn:** You learn how indicators of compromise are modeled, tagged, correlated and shared, and why context matters more than raw IP lists [INFERRED]. It shows how national CERTs and companies actually cooperate [INFERRED].
- **Start here:** Run MISP in a local Docker or VM install, create a fake event describing a made-up phishing campaign, tag it with a taxonomy, and see how correlation links it to a second event you add.
- **Activity:** 6.8k stars, 31k+ commits; last push 2026-12-18 (GitHub API for MISP/MISP, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.misp-project.org/who/>, <https://github.com/MISP/MISP>
