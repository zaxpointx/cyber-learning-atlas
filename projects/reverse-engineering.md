# Reverse engineering and analyst tools

Tools analysts use to take files and malware apart safely.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [CyberChef, GCHQ's 'Cyber Swiss Army Knife' in a browser tab](#cyberchef-gchqs-cyber-swiss-army-knife-in-a-browser-tab) | beginner | free | GCHQ's browser tool for decoding, encrypting and parsing data by chaining simple operations into recipes. |
| [Ghidra, the NSA's open source reverse engineering suite](#ghidra-the-nsas-open-source-reverse-engineering-suite) | intermediate | free | NSA's free reverse engineering suite; its SLEIGH and p-code design lets one decompiler handle many processors. |
| [Thorium, Sandia and CISA's malware analysis platform built for billions of files](#thorium-sandia-and-cisas-malware-analysis-platform-built-for-billions-of-files) | advanced | free | Sandia and CISA's open source platform that runs analysis tools on huge numbers of files automatically and indexes the results. |

### CyberChef, GCHQ's 'Cyber Swiss Army Knife' in a browser tab

`proj-cyberchef` | **Who:** GCHQ (UK) | **Level:** beginner | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** encoding, data-analysis, ctf, gchq

- **What it is:** A web app from the UK's GCHQ for encoding, decoding, encryption, hashing, compression and data parsing, where you chain small operations into a 'recipe' [KNOWN]. It runs entirely in your browser, with only a few named operations making outside calls, and can be downloaded to run offline [KNOWN].
- **What makes it unusual:** It is unusual for a signals intelligence agency to ship a polished public tool that analysts and students use daily [INFERRED]. Its 'Magic' feature tries to detect and peel back several nested layers of encoding automatically [KNOWN].
- **What you learn:** Building recipes teaches the difference between encoding, encryption and hashing in a hands-on way, which is a common beginner confusion [INFERRED]. It is the fastest way to decode odd data you find in logs, packet captures or CTF puzzles [INFERRED].
- **Start here:** Open the live CyberChef page, type a sentence, Base64-encode it, then gzip it, then try the Magic operation to see if it can unwind your own layers.
- **Activity:** 36.8k stars; live app compiled 2026-12-16 per its own page; last push 2026-12-19 (GitHub API for gchq/CyberChef, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/gchq/CyberChef>, <https://gchq.github.io/CyberChef/>

### Ghidra, the NSA's open source reverse engineering suite

`proj-ghidra` | **Who:** National Security Agency Research Directorate | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** reverse-engineering, decompilers, binary-analysis, nsa

- **What it is:** A full software reverse engineering framework (disassembler, decompiler, graphing and scripting in Java or Python) built and maintained by the NSA Research Directorate, running on Windows, macOS and Linux [KNOWN].
- **What makes it unusual:** Its secret weapon is SLEIGH, a language for describing a processor's instructions, which translates every machine instruction into a neutral language called p-code so one decompiler works for many processors [KNOWN]. That design means adding a new chip is a specification job, not a rewrite [KNOWN]. Releases need a recent 64-bit JDK (JDK 25 per the current README) [KNOWN].
- **What you learn:** You learn how compiled programs really look underneath, and how one intermediate language lets a single analysis engine serve dozens of architectures, the same idea compilers use [INFERRED]. Ghidra skills are a core requirement in malware analysis and in student challenges like the NSA Codebreaker Challenge [INFERRED].
- **Start here:** Read the official 'Introduction to Ghidra' student guide in the Ghidra docs, then compile a tiny C program of your own and work through the guide's exercises on it.
- **Activity:** 103k stars; last push 2026-12-17 (GitHub API for NationalSecurityAgency/ghidra, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/NationalSecurityAgency/ghidra>, <https://ghidra.re/ghidra_docs/languages/html/sleigh.html>, <https://ghidra.re/ghidra_docs/GhidraClass/Beginner/Introduction_to_Ghidra_Student_Guide.html>

### Thorium, Sandia and CISA's malware analysis platform built for billions of files

`proj-cisa-thorium` | **Who:** Sandia National Laboratories with CISA | **Level:** advanced | **Cost:** free | **License:** see LICENSE in repo (type not named on the page read) | **Runs on your Mac or Linux laptop:** unknown

**Topics:** malware-analysis, kubernetes, automation, scale | **Most students don't know this one**

- **What it is:** An open source, Kubernetes-based platform that ingests files, runs many analysis tools on them automatically in sandboxes, and indexes all results for search [KNOWN]. CISA released it in 2025 with Sandia, where it grew out of malware automation work dating back to Sandia's FARM malware database in 2007 [KNOWN].
- **What makes it unusual:** CISA says it is configured to ingest over 10 million files per hour per permission group and schedule over 1,700 jobs per second [KNOWN]. Sandia's FARM database, which relies on it, holds nearly 300 million malware samples [KNOWN]. Uploaded files are converted into a neutered encrypted format (CaRT) so nobody runs malware by accident [KNOWN].
- **What you learn:** It is a rare look at how a national lab engineers analysis at true scale: job scheduling, storage partitioning, tool packaging as containers, and access control by group [INFERRED]. Its toolbox of 40-plus images (binwalk, capa, clamav and others) is a ready-made tour of real triage tools [KNOWN].
- **Start here:** Read the Thorium docs intro, then try the single-node 'Minithor' install the README describes for laptops (minikube), feeding it only harmless sample files you made yourself.
- **Activity:** 1.0k stars; last push 2026-12-14 (GitHub API for cisagov/thorium, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.cisa.gov/news-events/news/cisa-announces-release-thorium-malware-analysis>, <https://www.sandia.gov/labnews/2025/08/07/cybersecurity-suite-that-helps-protect-nation-now-available-to-public/>, <https://github.com/cisagov/thorium>, <https://cisagov.github.io/thorium/intro.html>
