# Real-world projects to study

Study cards for open-source security projects from national labs, government agencies, FFRDCs and universities. Each card explains **how the project works inside**, not just what it is, then gives you a safe way to practice with it on your own Mac.

Every card pins a commit, so what you read matches what we read. Stars and dates are from the GitHub API on 2026-11-24. [KNOWN]

**Key takeaway:** start with the two you can use this week on your own Mac: **mSCP** (audit your Mac the way the government does) and **SSVC plus Vulnrichment** (rebuild the federal patch decision). Then read the **VRDP course** slowly over a few months; it's the best "how to think" material here. [INFERRED]

## How a card is built

Each card has: what it is, pinned repo, license, level and Mac fit; why it's special; **how it works** (the mechanism, from reading the code); what you learn; try it; watch out; sources. Studies that actually ran code live in [studies/](../studies/README.md).

## Cards

| Project | From | What it teaches | Level | Mac fit | We ran it? |
|---|---|---|---|---|---|
| [SSVC and Vulnrichment](certcc-ssvc-vulnrichment.md) | CERT/CC (CMU SEI), CISA | How vulnerabilities get triaged; the data behind federal patch deadlines | beginner+ | native | Yes, see [study](../studies/bod-26-04-ssvc/README.md) |
| [macOS Security Compliance Project](nist-macos-security.md) | NIST, NASA, DISA, LANL | How control frameworks become real settings and checks | beginner+ | native | No (read rules only) |
| [Surfactant](llnl-surfactant.md) | LLNL | Building an SBOM from binaries; supply chain visibility | beginner+ | native | Yes, on 3 macOS binaries |
| [President's Cup challenge archive](cisa-presidents-cup.md) | CISA, CMU | Competition challenges with solutions, plus 19 guided labs | beginner to advanced | mixed | No |
| [ICSNPP](inl-icsnpp.md) | INL, CISA | Teaching Zeek to read industrial protocols | intermediate | via Zeek container | No |
| [Hipcheck](mitre-hipcheck.md) | MITRE | Scoring open-source dependencies for supply chain risk | intermediate | native binary | No |
| [VRDP course](sandia-vrdp-course.md) | Sandia | How to think like a vulnerability researcher (bottom-up auditing) | intermediate+ | builds anywhere | No |
| [Malcolm](inl-malcolm.md) | INL, CISA | How a full network analysis stack is wired | intermediate | partial (24 GB RAM) | No |

"We ran it" means we executed it and recorded output. "No" cards are code and documentation studies: the mechanism comes from reading the pinned source, not from running it. [KNOWN]

## More to explore (verified, no card yet)

Each one was opened on 2026-11-24. Good candidates for your next study card.

| Project | From | What it is | Why look | Activity |
|---|---|---|---|---|
| [GHOSTS](https://github.com/cmu-sei/GHOSTS) | CMU SEI | Simulated users (with optional LLMs) that browse, email and work so lab networks look real | Detection is hard with no normal background noise; this makes the noise | 747 stars, pushed 2026-11-20 |
| [FIREWHEEL](https://github.com/sandialabs/firewheel) and [minimega](https://github.com/sandia-minimega/minimega) | Sandia | Build and repeat networked cyber experiments at scale | How labs run "what if" experiments on hundreds of VMs | pushed 2026-11-16 and 2026-11-24 |
| [sceptre-bennu](https://github.com/sandialabs/sceptre-bennu) | Sandia | Simulated ICS field devices | A fake PLC for your ICS lab. Prebuilt arm64 .deb packages are not published, so on Apple Silicon you build from source or use Docker [KNOWN: README] | pushed 2026-11-19 |
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra), [Kaiju](https://github.com/CERTCC/kaiju), [OGhidra](https://github.com/llnl/OGhidra) | NSA, CERT/CC, LLNL | Reverse engineering, plus CERT's analysis add-ons, plus LLM agents driving Ghidra | The RE stack the VRDP course uses, and where AI is heading in RE | 101k, 337 and 471 stars |
| [caisi-cyber-evals](https://github.com/usnistgov/caisi-cyber-evals) | NIST | Runs AI agents against CVE-Bench, Cybench and pwn.college tasks with the Inspect framework | How the government measures AI hacking ability; fits your AI agents lane | last push 2026-01-06 |
| [buttercup](https://github.com/trailofbits/buttercup) | Trail of Bits (DARPA AIxCC finalist) | An AI system that finds and patches bugs | See what placed second at AIxCC | 1.8k stars |
| [Thorium](https://github.com/cisagov/thorium) | CISA | Large-scale file analysis platform in Rust | How malware triage scales | pushed 2026-11-23 |
| [decider](https://github.com/cisagov/decider) and [playbook-ng](https://github.com/cisagov/playbook-ng) | CISA | Map a report to ATT&CK; match findings to countermeasures | Practice tools for the [techniques/](../techniques/README.md) map | pushed 2026-02 and 2026-11 |
| [bad-practices](https://github.com/cisagov/bad-practices) | CISA | CISA's catalog of exceptionally risky practices | A short "never do this" list | pushed 2026-08 |
| [ELITEWOLF](https://github.com/nsacyber/ELITEWOLF) | NSA | Signatures for monitoring OT networks | ICS detection rules to read next to ICSNPP | last push 2024-01 |
| [CIE_EC_Database](https://github.com/idaholab/CIE_EC_Database) | INL | Cyber-Informed Engineering resources | Engineering-side defense for physical systems | pushed 2026-06 |
| [SCOT](https://github.com/sandialabs/scot) | Sandia | Incident response tracking system | How a lab SOC tracks cases | pushed 2026-11-02 |

Not recommended to start: CISA's Logging Made Easy. CISA retired it on 2026-05-22 and archived the repo. [KNOWN: LME README] Use Wazuh from [Lab 7](../labs/07-endpoint-visibility-wazuh-osquery.md) instead.

## Adding a card

Follow [AGENTS.md](../AGENTS.md) section 4. A card needs a pinned commit, a "How it works" section written from the source (not just the README), at least one safe "Try it" step, and sources you actually opened.
