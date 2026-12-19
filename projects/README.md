# Cyber projects atlas

The most interesting, unusual and best-to-learn-from cyber security projects anywhere: DARPA programs, NSA and CISA open source, national lab work on the grid, university research, and the open-source projects that changed how software is secured. This sits next to the [tools catalog](../tools/README.md): tools are what you run in your home lab, projects are what you study to understand where the field is going.

> Independent learning project. Not affiliated with, sponsored by or endorsed by DARPA, NSA, CISA, NIST, any lab or any company listed here. Public sources only. First full check: 2026-12-19.

**Key takeaway:** the biggest shift in cyber is away from finding bugs one at a time and toward making whole classes of bugs impossible (seL4, CHERI, TRACTOR, SafeDocs) or finding and fixing them by machine (AIxCC, OSS-Fuzz, syzbot). A student who understands both directions will read every new headline differently. [INFERRED]

## Rules for this folder

- Every **Start here** step is safe and legal: read a paper, run a tool on the project's own samples, or point it at code and models you own. The rules in [AGENTS.md](../AGENTS.md) and [labs/SAFETY.md](../labs/SAFETY.md) still apply.
- No exploit code or attack steps live here. Entries describe what a project does and why it matters.
- Tags: **[KNOWN]** is stated in the linked source, **[INFERRED]** is our reasoning, **[UNKNOWN]** was looked for and not found.

## How to search it

```
python3 scripts/search.py fuzzing --topic cyber-project
python3 scripts/search.py grid --level intermediate
python3 scripts/search.py rust --full
```

## Categories (43 entries)

### Machines that find, fix or prevent bugs

| Category | Entries | What it covers |
|---|---|---|
| [AI for cyber defense](ai-for-cyber.md) | 3 | Machines that find and fix bugs on their own. |
| [Fuzzing and bug finding](fuzzing-and-bug-finding.md) | 4 | Throwing huge amounts of generated input at code to find crashes before attackers do. |
| [Binary analysis](binary-analysis.md) | 1 | Understanding programs when you only have the compiled file. |
| [Reverse engineering and analyst tools](reverse-engineering.md) | 3 | Tools analysts use to take files and malware apart safely. |
| [Formal methods and secure by construction](formal-methods-and-secure-by-construction.md) | 4 | Proving or building software so whole classes of bugs cannot happen. |

### Trust, crypto and platforms

| Category | Entries | What it covers |
|---|---|---|
| [Supply chain and trust](supply-chain-and-trust.md) | 4 | Knowing the code you run is the code that was written. |
| [Cryptography programs](cryptography.md) | 2 | Government-scale crypto work, including post-quantum. |
| [Cryptography and protocols](cryptography-and-protocols.md) | 3 | Protocols and test suites that keep crypto honest. |
| [Secure platforms and hardware](secure-platforms-and-hardware.md) | 2 | Operating systems and chips designed around isolation. |

### Defending real systems

| Category | Entries | What it covers |
|---|---|---|
| [ICS and the grid](ics-and-grid.md) | 3 | Defending power, water and industrial control systems. |
| [Network defense platforms and evaluations](network-defense-platforms.md) | 1 | How defensive products are tested in public. |
| [Cloud and identity](cloud-and-identity.md) | 1 | Securing cloud tenants and identity setups. |
| [Forensics and incident response](forensics-and-dfir.md) | 2 | Reconstructing what happened from memory and disk. |
| [Threat intelligence sharing](threat-intel.md) | 1 | Sharing indicators and context between defenders. |
| [Honeypots and deception](honeypots-and-deception.md) | 1 | Fake systems that waste attackers' time and teach defenders. |
| [Deception, ranges and challenges](deception-and-ranges.md) | 3 | Cyber ranges, decoys and national challenges. |
| [AI security](ai-security.md) | 1 | Testing your own AI models for safety and robustness. |

### Guides and challenges

| Category | Entries | What it covers |
|---|---|---|
| [Government practice guides](government-practice-guides.md) | 2 | Reference builds and baselines from NIST, CISA and allies. |
| [Learning challenges and books](learning-challenges.md) | 2 | Free books and annual challenges that teach deep skills. |

## Ten picks most students have never heard of

1. [DARPA AIxCC](ai-for-cyber.md#darpa-ai-cyber-challenge-aixcc-and-its-seven-open-source-cyber-reasoning-systems): AI systems found and patched real bugs on their own in 2025, and all seven finalist systems are now open source. [KNOWN]
2. [DARPA HACMS and seL4](formal-methods-and-secure-by-construction.md#darpa-hacms-and-sel4-the-helicopter-hackers-could-not-break): a red team with root access to one part of a helicopter's software still could not reach flight control. [KNOWN]
3. [DARPA TRACTOR](formal-methods-and-secure-by-construction.md#darpa-tractor-translating-all-c-to-rust-with-a-public-test-corpus-from-mit-lincoln-laboratory): translating C into safe Rust automatically, with a public test corpus. [KNOWN]
4. [DARPA SafeDocs](formal-methods-and-secure-by-construction.md#darpa-safedocs-making-file-formats-like-pdf-safe-to-parse): fixing the PDF standard itself, with dozens of approved edits filed with ISO. [KNOWN]
5. [Bootstrappable Builds](supply-chain-and-trust.md#bootstrappable-builds-and-the-full-source-bootstrap-live-bootstrap-stage0): a whole Linux distribution rebuilt from a 357-byte seed, the real answer to "can you trust your compiler?" [KNOWN]
6. [Project Wycheproof](cryptography-and-protocols.md#project-wycheproof-test-vectors-that-catch-crypto-library-bugs): famous crypto attacks turned into unit tests that found 40+ library bugs. [KNOWN]
7. [CHERI and Morello](secure-platforms-and-hardware.md#cheri-and-morello-capability-hardware-for-memory-safety): chips that make out-of-bounds pointers impossible, runnable in an emulator. [KNOWN]
8. [Thorium](reverse-engineering.md#thorium-sandia-and-cisas-malware-analysis-platform-built-for-billions-of-files): Sandia and CISA's open-source analysis platform, rated at more than 10 million files per hour. [KNOWN]
9. [PNNL Shadow Figment](deception-and-ranges.md#shadow-figment-pnnls-physics-aware-decoy-for-control-systems): a decoy that fakes the physics of a building or grid so attackers believe it. [KNOWN]
10. [Cyber-Informed Engineering](ics-and-grid.md#cyber-informed-engineering-cie-engineering-out-cyber-risk-instead-of-patching-it): DOE and INL's way of designing plants so a hack cannot easily cause physical harm. [KNOWN]

## Where to go next

- For ORNL's own public cyber projects, see the [ORNL cyber atlas](https://github.com/zaxpointx/ornl-public-tech-research/tree/main/atlas/cyber) in the ORNL research repo, and the [real world layer](../real-world/README.md) here.
- For the software side of the same ideas (seL4, testing, verification), see the [software engineering atlas](../software-engineering/README.md).
