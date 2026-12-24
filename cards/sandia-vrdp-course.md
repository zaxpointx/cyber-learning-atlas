# Sandia Vulnerability Research Development Program (VRDP) course

**What it is:** the course guide Sandia National Laboratories used to train new vulnerability researchers over 6 to 12 months: instructor guide, student guide, slides, and "spot the bug" exercises built from real public CVEs. [KNOWN: repo README]
**Repo:** https://github.com/sandialabs/vrdp-snl-course, pinned at `3420bd82aafd9d5a015ac159b211b8aedfe568cf` (2023-06-05). 13 stars on 2026-11-24, no pushes since 2023-06-06.
**License:** BSD-3-Clause style terms in each file header, copyright NTESS (Sandia's operator). [KNOWN: student/index.rst header]
**Level:** intermediate to advanced. **Mac fit:** the guide builds with Python and Sphinx anywhere; the exercises target Linux C programs. **Lanes:** cyber, software.

The repo is marked UNCLASSIFIED and its README says the main branch must stay that way. [KNOWN] That's a normal public release marking, not a control marking.

## Why it's special

It's rare to see how a national lab actually *teaches* vulnerability research, not just what it finds. Thirteen stars means almost nobody has found it. [INFERRED]

## How it works (how it teaches)

The course's core idea is **bottom-up auditing**. [KNOWN: instructor/Methodology.rst]

- **Top-down** (the traditional way): find where input enters a program, then follow it until something breaks. Powerful, but it overloads beginners: you hold a whole call stack in your head and can't tell if you're making progress.
- **Bottom-up**: look at one small function at a time, usually a leaf of the call tree, and list every way it *could* go wrong. Potential problems are far more common than real bugs, so you always have something to find, and an instructor can see your progress.

Students learn bottom-up first for confidence, then learn when top-down is the better tool. [KNOWN: same file]

## What's inside

- **Six modules:** intro, variables, control flow, functions, the C language, binaries. [KNOWN: instructor/modules/]
- **Exercises on real software:** systemd DHCP, Exim, Redis, a MikroTik exercise with three solution write-ups. [KNOWN: exercises folder]
- **Tool guides:** gdb, Ghidra (including C++ reverse engineering), ropper, Wireshark. [KNOWN]
- **Spot the bug (easy, medium, hard):** short code excerpts from real disclosed bugs, such as a c-ares bug found by Google Project Zero, a net-snmp PDU parsing bug, a Squid nonce bug, and a Talos live555 bug. [KNOWN: instructor/stb/ file names]

## Try it

1. Clone it and build the student guide: `python3 -m venv env && source env/bin/activate && pip3 install -r requirements.txt && cd student && make`. Open `_build/html/index.html`. (Untested by us. [UNKNOWN] whether the 2023 Sphinx pins still install cleanly on Python 3.12+.)
2. Do one "easy" spot-the-bug a week. Write down every *potential* issue in the function before reading the answer. Count how many you found.
3. Pair it with [SEED Labs](https://seedsecuritylabs.org/) buffer overflow labs on an ARM Ubuntu VM to see the same bug classes run.

## Watch out

- The instructor guide contains answers. Read the student version first.
- It's a 2023 snapshot with no maintenance since. The method ages well; tool versions don't. [INFERRED]
- Anything you exploit stays inside your lab VM. No live targets.

## Sources

- https://github.com/sandialabs/vrdp-snl-course
- https://github.com/sandialabs/vrdp-snl-course/blob/main/instructor/Methodology.rst
