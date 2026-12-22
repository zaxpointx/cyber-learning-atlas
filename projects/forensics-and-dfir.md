# Forensics and incident response

Reconstructing what happened from memory and disk.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Plaso / log2timeline (super timelines for forensics)](#plaso--log2timeline-super-timelines-for-forensics) | intermediate | free | Turns a disk image's scattered timestamps into one merged timeline investigators can read. |
| [Volatility 3 (memory forensics framework)](#volatility-3-memory-forensics-framework) | intermediate | free | The standard open source tool for reconstructing what a computer was doing from a RAM capture. |

### Plaso / log2timeline (super timelines for forensics)

`proj-plaso` | **Who:** log2timeline open source project | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** timeline-analysis, digital-forensics, file-formats, incident-response | **Most students don't know this one**

- **What it is:** A Python engine and tool set (log2timeline, psort, pinfo, psteal, image_export) that pulls timestamps out of disk images, file systems, logs, browser data, SQLite databases, plists and the Windows Registry into one merged 'super timeline' [KNOWN]. It installs on Ubuntu, Fedora or macOS, or runs as a Docker container [KNOWN].
- **What makes it unusual:** It parses dozens of messy file formats and normalizes every event to one clock, so an investigator can see that a download, a registry change and a login happened in the same minute [INFERRED]. Super timelines are huge, so the real skill is filtering, not collecting [INFERRED].
- **What you learn:** You learn where operating systems and apps leave time evidence, and how investigators reconstruct a story from artifacts [INFERRED]. Reading its parsers is a tour of file formats most people never see [INFERRED].
- **Start here:** Run the Plaso Docker image against a disk image of a throwaway VM you made yourself, then use psort to export a CSV and find the minute you installed a program.
- **Activity:** 2.2k stars; last push 2026-11-25 (GitHub API for log2timeline/plaso, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://plaso.readthedocs.io/>, <https://github.com/Log2Timeline/plaso>, <https://github.com/log2timeline/plaso>

### Volatility 3 (memory forensics framework)

`proj-volatility3` | **Who:** The Volatility Foundation | **Level:** intermediate | **Cost:** free | **License:** Volatility Software License (VSL) | **Runs on your Mac or Linux laptop:** yes

**Topics:** memory-forensics, incident-response, operating-systems, python

- **What it is:** A Python framework that analyzes RAM captures from Windows, Linux and macOS, with plugins such as pslist that rebuild process lists and other kernel structures from raw memory [KNOWN]. The macOS plugins still ship but are no longer actively maintained [KNOWN: [macOS tutorial](https://volatility3.readthedocs.io/en/latest/getting-started-mac-tutorial.html)]. It installs with pip and needs Python 3.8 or later [KNOWN].
- **What makes it unusual:** It reads an operating system's internal data structures with no help from the running OS, using symbol tables to make sense of raw bytes, so it can see things malware hides from normal tools [KNOWN for symbol tables, INFERRED for the rest]. Windows symbols download automatically, while Linux and Mac need a table matching the exact kernel: the project offers downloadable packs, and any kernel they miss needs one you generate yourself [KNOWN].
- **What you learn:** You learn how processes, threads, handles and network connections actually sit in memory, which deepens your OS knowledge as much as your forensics [INFERRED]. It is a core incident-response skill that complements disk and log analysis [INFERRED].
- **Start here:** pip install volatility3 in a virtual environment, capture memory from a Linux VM you own (or use a public training image from a forensics course), and follow the docs' Linux tutorial to run linux.pslist.
- **Activity:** 4.7k stars; last push 2026-12-18 (GitHub API for volatilityfoundation/volatility3, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://volatility3.readthedocs.io/>, <https://github.com/volatilityfoundation/volatility3/blob/develop/README.md>, <https://github.com/volatilityfoundation/volatility3>
