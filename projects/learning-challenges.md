# Learning challenges and books

Free books and annual challenges that teach deep skills.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [The Fuzzing Book (free interactive textbook on automated testing)](#the-fuzzing-book-free-interactive-textbook-on-automated-testing) | intermediate | free | A free, runnable Python textbook that has you build your own fuzzers, from random to symbolic. |
| [Flare-On Challenge (annual reverse engineering contest)](#flare-on-challenge-annual-reverse-engineering-contest) | advanced | free | Mandiant's free yearly reverse engineering contest, with past puzzles and official solutions to learn from. |

### The Fuzzing Book (free interactive textbook on automated testing)

`proj-fuzzing-book` | **Who:** CISPA Helmholtz Center for Information Security | **Level:** intermediate | **Cost:** free | **License:** Code MIT, text CC BY-NC-SA 4.0 | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** fuzzing, software-testing, python, symbolic-execution | **Most students don't know this one**

- **What it is:** A textbook where every chapter is runnable Python, covering random, mutation, greybox, grammar-based, search-based, concolic and symbolic fuzzing, plus fuzzing APIs, web apps and GUIs [KNOWN]. Chapters open as Jupyter notebooks in the browser through mybinder [KNOWN].
- **What makes it unusual:** Instead of teaching a tool, it makes you build fuzzers from scratch, so you write your own grammar fuzzer, input reducer and symbolic fuzzer in plain Python [KNOWN]. It also covers questions most courses skip, such as when to stop fuzzing and how to fuzz in the large [KNOWN].
- **What you learn:** You come out understanding the ideas behind AFL++, OSS-Fuzz and symbolic tools like angr, not just their flags [INFERRED]. Because the code is small Python, it is ideal reading material for an AI agent or a student building their own test generators [INFERRED].
- **Start here:** Open the 'Fuzzing: Breaking Things with Random Inputs' chapter as a notebook and run every cell, then do its exercises against a function you wrote.
- **Activity:** 1.3k stars; last push 2026-01-22 (GitHub API for uds-se/fuzzingbook, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://fuzzingbook.org/>, <https://github.com/uds-se/fuzzingbook>

### Flare-On Challenge (annual reverse engineering contest)

`proj-flare-on` | **Who:** Mandiant FLARE team (Google Cloud) | **Level:** advanced | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** partly

**Topics:** reverse-engineering, ctf, malware-analysis, windows | **Most students don't know this one**

- **What it is:** A free, single-player, CTF-style reverse engineering contest run each autumn for about six weeks, with around 10 puzzles of rising difficulty [KNOWN]. The 2024 set covered Windows, Linux, JavaScript, .NET, YARA, UEFI, Verilog and Web3, modeled on real problems the team faced [KNOWN].
- **What makes it unusual:** It is written by professional malware analysts, so later levels feel like real analysis work across odd platforms like firmware and hardware description languages [KNOWN]. Past challenges and official write-ups are published, making it a free graded curriculum you can do any time of year [KNOWN].
- **What you learn:** You learn to read assembly, decompiled .NET and obfuscated scripts, and to keep notes like an analyst [INFERRED]. Comparing your approach to the official solutions teaches technique faster than solving alone [INFERRED].
- **Start here:** Download one early challenge from a past year inside an isolated VM, try it for an hour, then read the official FLARE write-up for that level.
- **Sources (opened 2026-12-19):** <https://cloud.google.com/blog/topics/threat-intelligence/announcing-eleventh-annual-flare-on-challenge/>
