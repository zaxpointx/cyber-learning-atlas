# Government practice guides

Reference builds and baselines from NIST, CISA and allies.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Australia's Essential Eight: eight controls with a maturity ladder](#australias-essential-eight-eight-controls-with-a-maturity-ladder) | beginner | free | Australia's eight prioritized security controls with maturity levels, a compact checklist aimed at common attacks. |
| [NIST SP 1800-35: 19 real zero trust architectures built in a lab](#nist-sp-1800-35-19-real-zero-trust-architectures-built-in-a-lab) | advanced | free | NIST's lab-built record of 19 working zero trust designs, with configs and test results, from 24 vendors over four years. |

### Australia's Essential Eight: eight controls with a maturity ladder

`proj-asd-essential-eight` | **Who:** Australian Signals Directorate (Australian Cyber Security Centre) | **Level:** beginner | **Cost:** free | **License:** CC BY 4.0 | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** hardening, maturity-models, small-business, australia | **Most students don't know this one**

- **What it is:** A short, prioritized list of eight mitigations from Australia's signals agency: patch applications, patch operating systems, multi-factor authentication, restrict admin privileges, application control, restrict Office macros, user application hardening and regular backups [KNOWN]. A separate maturity model sets requirements at increasing levels [KNOWN].
- **What makes it unusual:** Many frameworks list hundreds of controls, while this one bets on eight [INFERRED]. The maturity model spells out requirements for each, and there is a guide for assessing them [KNOWN]. The FAQ says Maturity Level One may suit small and medium businesses, Level Two for large enterprises and Level Three for critical infrastructure and high-threat organizations [KNOWN].
- **What you learn:** You learn to prioritize: which few controls stop the most common attacks, and how to measure whether they are really in place [INFERRED]. It maps well onto Security+ topics and onto small-business IT work like a help desk or local client [INFERRED].
- **Start here:** Read the 'Essential Eight explained' PDF, then score a home or school lab against each of the eight strategies as 'not done', 'partly' or 'done'.
- **Sources (opened 2026-12-19):** <https://www.cyber.gov.au/sites/default/files/2026-10/Essential%20Eight%20explained%20%28November%202023%29.pdf>, <https://www.cyber.gov.au/sites/default/files/2025-03/Essential%20Eight%20maturity%20model%20FAQ%20%28October%202024%29.pdf>

### NIST SP 1800-35: 19 real zero trust architectures built in a lab

`proj-nccoe-zero-trust` | **Who:** NIST National Cybersecurity Center of Excellence (NCCoE) with 24 industry collaborators | **Level:** advanced | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** zero-trust, architecture, identity, nist | **Most students don't know this one**

- **What it is:** A practice guide, finalized June 2025, documenting 19 example zero trust implementations built from off-the-shelf products with 24 vendors over four years [KNOWN]. It covers simulated enterprises with multiple clouds, a branch office and even a coffee shop with public Wi-Fi [KNOWN].
- **What makes it unusual:** A lot of zero trust writing is marketing or theory [INFERRED]. This guide records the actual install, configuration, troubleshooting and test results of each build [KNOWN]. Builds are labeled by enterprise and build number (E1B1, E4B5, E1B6 and so on) across approaches like identity governance, software-defined perimeter, microsegmentation and SASE, with product guides and hardening notes in Volume C [KNOWN].
- **What you learn:** You learn what 'zero trust' means concretely: policy decision points, policy enforcement points and how identity, device and network signals combine [INFERRED]. Comparing two builds shows that there is no single zero trust product, only architectures [INFERRED].
- **Start here:** Read Volume A's executive summary on the full-document site, then pick one build in Volume B and draw its diagram from memory.
- **Sources (opened 2026-12-19):** <https://nist.gov/news-events/news/2025/06/nist-offers-19-ways-build-zero-trust-architectures>, <https://pages.nist.gov/zero-trust-architecture/>
