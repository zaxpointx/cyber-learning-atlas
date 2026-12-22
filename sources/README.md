# Where good cyber knowledge lives (and how to find more)

This page is a map of **sources**, not a list of links to read today. It answers: when you want to go deeper on something, where do the people who actually build and defend systems publish their work?

Every site below was opened on 2026-11-24. GitHub numbers (stars, last push) come from the GitHub API that day. [KNOWN] Our ratings of usefulness are judgment. [INFERRED]

**Key takeaway:** the best lesser-known material sits in **government and national lab GitHub organizations** and in **public course repositories**, not in "top 10" lists. Learn to browse an organization's repo list sorted by recent activity, and you'll find things like Sandia's vulnerability research course or CISA's President's Cup challenge archive that almost nobody links to. [INFERRED]

## How the sources fit together

```mermaid
flowchart LR
  R[Research: labs, universities, FFRDCs] --> C[Code: GitHub orgs, DOE CODE]
  R --> P[Papers: USENIX, NDSS, OSTI]
  G[Government: CISA, NSA, NIST] --> D[Data and rules: KEV, SSVC, baselines]
  C --> S[Your lab: run it, break it, write it up]
  P --> S
  D --> S
  T[Training: courses, CTF archives] --> S
```

## 1. U.S. national laboratories

The labs have their own atlas now. See [where the labs publish](https://github.com/zaxpointx/national-labs-atlas/blob/main/sources/README.md).

One lab program for students lives here:
- [DOE CyberForce Program](https://cyberforce.energy.gov/): DOE's student competitions (defend/attack on a cyber-physical scenario). The Conquer the Hill series needs you to be 18 and working on a degree at an accredited U.S. college. [KNOWN: [eligibility page](https://cyberforce.energy.gov/conquer-the-hill/eligibility/)] That makes it a 2028 target. [INFERRED] The program's [101 Library](https://cyberforce.energy.gov/cyberforce-101-library/) is open now. [KNOWN]

## 2. Government agencies

| Agency | Where to look | What's there |
|---|---|---|
| **CISA** | [github.com/cisagov](https://github.com/cisagov) (about 500 repos), [no-cost services and tools](https://www.cisa.gov/resources-tools/resources/no-cost-cybersecurity-services-and-tools), [directives](https://www.cisa.gov/news-events/directives) | [prescup-challenges](https://github.com/cisagov/prescup-challenges) (seven seasons of President's Cup challenges plus guided labs), [vulnrichment](https://github.com/cisagov/vulnrichment) (CISA's scoring of every CVE), [kev-data](https://github.com/cisagov/kev-data), [ScubaGear](https://github.com/cisagov/ScubaGear) (Microsoft 365 config checks), [Thorium](https://github.com/cisagov/thorium) (file analysis at scale, in Rust), [decider](https://github.com/cisagov/decider) (maps a report to ATT&CK), [playbook-ng](https://github.com/cisagov/playbook-ng), [bad-practices](https://github.com/cisagov/bad-practices) |
| **NSA** | [github.com/nsacyber](https://github.com/nsacyber), [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | Ghidra (101k stars), configuration guidance repos (Windows event forwarding, AppLocker, web shell mitigation), [ELITEWOLF](https://github.com/nsacyber/ELITEWOLF) (OT monitoring signatures), [HIRS](https://github.com/nsacyber/HIRS) (TPM-based supply chain checks). Several guidance repos are old (Event-Forwarding-Guidance was last pushed 2020-11), so check dates. [KNOWN: GitHub API] |
| **NSA Codebreaker Challenge** | [nsa-codebreaker.org](https://nsa-codebreaker.org/home) | A yearly reverse engineering challenge, 2026 season runs to 2027-01-20. Open to anyone with an email from a recognized U.S. school or university. [KNOWN: its home page and [FAQ](https://nsa-codebreaker.org/FAQ)] Whether your high school's domain is recognized is [UNKNOWN]; the FAQ has a request-access form. |
| **NIST** | [CSRC](https://csrc.nist.gov/), [NCCoE](https://www.nccoe.nist.gov/), [github.com/usnistgov](https://github.com/usnistgov) | [macos_security](https://github.com/usnistgov/macos_security) (harden your own Mac), [OSCAL](https://github.com/usnistgov/OSCAL) (controls as machine-readable data), [SARD](https://samate.nist.gov/SARD/) (test programs with known bugs), [caisi-cyber-evals](https://github.com/usnistgov/caisi-cyber-evals) (how NIST tests AI agents on cyber tasks). NCCoE publishes practice guides built with industry. |
| **CISA NICCS** | [niccs.cisa.gov](https://niccs.cisa.gov/), [NICE Framework](https://niccs.cisa.gov/tools/nice-framework) | The official map of cyber work roles and tasks. Useful for naming what your write-ups prove. |
| **DARPA AIxCC** | [aicyberchallenge.com](https://aicyberchallenge.com/) | DARPA's AI Cyber Challenge, a two-year contest that ended in August 2025. In the final, the systems found 54 of 63 planted bugs and patched 43 of the 63 (68 percent). [KNOWN: [DARPA results](https://www.darpa.mil/news/2025/aixcc-results)] The site links the open-source "cyber reasoning systems". [KNOWN: AIxCC site] One finalist's system, [trailofbits/buttercup](https://github.com/trailofbits/buttercup), is on GitHub (AGPL-3.0). |

Note: NIST's old `nist.gov/caisi` link now redirects to a page titled "Center for Advancing Innovation and Standards for Super Intelligence (CAISSI)". [KNOWN: redirect seen 2026-11-24] The caisi-cyber-evals main branch hasn't changed since 2025-11-05, though a side branch got a commit on 2026-01-06. [KNOWN: GitHub API, checked 2026-12-22]

## 3. FFRDCs and university institutes

FFRDCs (federally funded research and development centers) like MITRE and CMU's Software Engineering Institute sit between government and academia. A lot of the "standard" security vocabulary comes from them. [INFERRED]

| Source | Entry points | Why |
|---|---|---|
| **CMU SEI and CERT/CC** | [SEI Digital Library](https://insights.sei.cmu.edu/library/), [CERT Vulnerability Notes](https://kb.cert.org/vuls/), [github.com/cmu-sei](https://github.com/cmu-sei), [github.com/CERTCC](https://github.com/CERTCC) | [SSVC](https://github.com/CERTCC/SSVC) (vulnerability triage, now inside a federal directive), [Kaiju](https://github.com/CERTCC/kaiju) (Ghidra binary analysis tools), [GHOSTS](https://github.com/cmu-sei/GHOSTS) (fake users that make lab traffic realistic), [TopoMojo](https://github.com/cmu-sei/TopoMojo) and [Crucible](https://github.com/cmu-sei/crucible) (cyber range builders), [secure-coding-standards](https://github.com/cmu-sei/secure-coding-standards) |
| **MITRE** | [ATT&CK](https://attack.mitre.org/), [ATLAS](https://atlas.mitre.org/) (attacks on AI systems), [CWE](https://cwe.mitre.org/), [CAPEC](https://capec.mitre.org/), [Center for Threat-Informed Defense](https://ctid.mitre.org/), [github.com/mitre](https://github.com/mitre) | [hipcheck](https://github.com/mitre/hipcheck) (scores open-source supply chain risk), [caldera-ot](https://github.com/mitre/caldera-ot), [cti](https://github.com/mitre/cti) (ATT&CK as STIX data). Note: Caldera itself now lives at [apache/caldera](https://github.com/apache/caldera). [KNOWN: GitHub redirect] |
| **Carnegie Mellon CyLab** | [CyLab Security Academy](https://learn.cylabacademy.org/) | Runs picoCTF. Already in [practice/](../practice/README.md). |

## 4. University courses you can take for free

| Course or project | Who | What you get |
|---|---|---|
| [SEED Labs](https://seedsecuritylabs.org/) | Started at Syracuse University in 2002 with NSF funding | 40+ hands-on labs (software, network, web, OS security) used at 1,180 institutions. Has an Apple Silicon setup path using Ubuntu 22.04 for ARM; most labs work on it, not all. [KNOWN: SEED site, its [setup page](https://seedsecuritylabs.org/labsetup.html) and [GitHub README](https://github.com/seed-labs/seed-labs)] Probably the single best next step after this repo's labs. [INFERRED] |
| [Computer Security textbook (CS 161)](https://textbook.cs161.org/) | UC Berkeley | A free textbook: memory safety, crypto, web security, network security (39 chapters). [KNOWN: table of contents] |
| [CS 155](https://cs155.stanford.edu/) | Stanford | Lecture slides and projects for computer and network security. |
| [6.5660 Computer Systems Security](https://css.csail.mit.edu/6.5660/) | MIT | Systems security course. The link redirects to the 2023 offering. [KNOWN: checked 2026-12-22] |
| [pwn.college](https://pwn.college/) | Arizona State University | Already in [practice/](../practice/README.md). Its [ctf-archive dojo](https://github.com/pwncollege/ctf-archive/) has 615 tasks. [KNOWN: caisi-cyber-evals README] |
| [angr](https://github.com/angr/angr) | UC Santa Barbara and ASU research groups | Open binary analysis platform (9.4k stars, BSD-2-Clause). Install with pip on your Mac. |
| [CyBOK](https://www.cybok.org/) | UK government-funded project led from the University of Bristol, 115 contributors worldwide | A free "body of knowledge" (version 1.2, 21 knowledge areas). [KNOWN: CyBOK site and [UK NCSC page](https://www.ncsc.gov.uk/section/education-skills/cybok)] Good for finding the edges of what you don't know. [INFERRED] |
| [vrdp-snl-course](https://github.com/sandialabs/vrdp-snl-course) | Sandia | See its [study card](../cards/sandia-vrdp-course.md). |

## 5. Research papers and artifacts

| Source | Tip |
|---|---|
| [USENIX Security](https://www.usenix.org/conferences/byname/108) and [NDSS](https://www.ndss-symposium.org/) | Both publish papers free. Read the abstract, the figures and the conclusion first. |
| [Security Research Artifacts](https://secartifacts.github.io/) | Lists papers whose code and data went through artifact review at security conferences, plus a separate "Non-evaluated" list that nobody reviewed. [KNOWN: site home page] This is the shortcut from "cool paper" to "code I can run". [INFERRED] |
| [arXiv cs.CR](https://arxiv.org/list/cs.CR/recent) | Preprints, not peer reviewed. Already in [research/](../research/README.md). |
| [OSTI.gov](https://www.osti.gov/) | The DOE lab version of the above. |
| "SoK" papers | "Systematization of Knowledge" papers survey a whole topic. Search a conference site for "SoK" plus your topic. [INFERRED: naming convention] |

## 6. Practitioner research teams (blogs worth following)

Organizations, not individuals, so the list stays useful when people move.

| Team | Strength |
|---|---|
| [Google Project Zero](https://projectzero.google/) | Deep bug hunting writeups. (Already in research/.) |
| [Trail of Bits blog](https://blog.trailofbits.com/) | Program analysis, fuzzing, supply chain, AI security. An AIxCC finalist. |
| [NCC Group research](https://www.nccgroup.com/research/) | Broad offensive research, many public whitepapers. |
| [The DFIR Report](https://thedfirreport.com/) | Full intrusion timelines from real cases, step by step. Great tabletop material for Lab 11. |
| [Elastic Security Labs](https://www.elastic.co/security-labs) and its [detection rules explorer](https://elastic.github.io/detection-rules-explorer/) | Malware analysis plus open detection rules you can read. |
| [Unit 42](https://unit42.paloaltonetworks.com/), [Microsoft MSRC blog](https://msrc.microsoft.com/blog/), [Cisco Talos](https://blog.talosintelligence.com/) | Vendor threat research. Read with the vendor's incentives in mind. [INFERRED] |
| [Phrack](https://phrack.org/) | The long-running hacker zine. Advanced, but history lives here. |
| [SANS white papers](https://www.sans.org/white-papers/) | Student and practitioner papers on narrow topics. |

## 7. Future paths (after high school)

- [CAE in Cybersecurity community](https://www.caecommunity.org/): the community for the National Centers of Academic Excellence in Cybersecurity, colleges whose cyber programs earned an NSA designation. [KNOWN: [What is a CAE-C?](https://www.caecommunity.org/what-is-a-cae-c)] Useful when you pick schools. [INFERRED]
- [CyberCorps Scholarship for Service](https://sfs.opm.gov/): scholarships for up to three years of a cyber degree. In return you work in a government cyber job for as long as the scholarship lasted. Only some colleges take part, and you apply through them. [KNOWN: [SFS overview](https://sfs.opm.gov/Student/Overview)]
- DOE CyberForce and NSA Codebreaker above.

## How to find lesser-known projects yourself

1. **Browse an org, don't search the web.** On GitHub, open an org (say `github.com/sandialabs`), switch to the repository list, sort by "Last updated", and scan descriptions for words like cyber, malware, packet, firmware, ICS, fuzz. That's how we found the VRDP course (13 stars) and FIREWHEEL (10 stars). [KNOWN: our method]
2. **Follow the joint projects.** Lab tools often land under a partner's org: INL's Malcolm and ICSNPP live under `cisagov`. Check the copyright line in the README ("Battelle Energy Alliance" means INL). [KNOWN: [ICSNPP](https://github.com/cisagov/icsnpp) and [Malcolm](https://github.com/cisagov/Malcolm) READMEs; Malcolm's pairs that copyright line with an inl.gov contact]
3. **Read the acknowledgments.** A README that names a program (like Surfactant's default "cytrics" SBOM format) points you to the bigger effort behind it. [KNOWN: Surfactant source]
4. **Go from paper to code.** Find a paper on USENIX or NDSS, then look it up on Security Research Artifacts or search GitHub for its title.
5. **Use DOE CODE and OSTI** for lab software that never made it to GitHub.
6. **Watch the directives.** Policy changes create new tools and data. BOD 26-04 made Vulnrichment and SSVC central to federal patching overnight. See the [study](../studies/bod-26-04-ssvc/README.md).

## How to judge a source in five minutes

- **Who made it, and are they accountable?** A lab or agency org beats a random fork.
- **Is it alive?** Last push date, open issues answered, releases. Archived is fine for learning, risky for running. (CISA retired Logging Made Easy on 2026-05-22 and archived its repo. [KNOWN: [LME README](https://github.com/cisagov/LME) and GitHub API])
- **Can you run it on your hardware?** Look for ARM64 images or pure Python. Malcolm has ARM64 images but wants 24 GB of RAM minimum. [KNOWN: Malcolm docs on [system requirements](https://malcolm.fyi/docs/system-requirements.html) and [packaging](https://malcolm.fyi/docs/development.html)]
- **Is there a test or sample data?** ICSNPP ships sample pcaps with its parsers, mostly in `testing/` (the OPC UA parser uses `pcaps/`, and a few are base64 text you decode first). [KNOWN: file lists of its 16 parser repos] That's a ready-made lab. [INFERRED]
- **What license?** Some government code is public domain or CC0, some is GPL, some has custom terms. Check before reusing.
