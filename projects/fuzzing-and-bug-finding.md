# Fuzzing and bug finding

Throwing huge amounts of generated input at code to find crashes before attackers do.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [AFL++ (community-maintained coverage-guided fuzzer)](#afl-community-maintained-coverage-guided-fuzzer) | intermediate | free | The leading community fuzzer, packing LLVM, QEMU, FRIDA and Unicorn modes for finding bugs in your own code. |
| [CodeQL (query code like a database to find bug variants)](#codeql-query-code-like-a-database-to-find-bug-variants) | intermediate | freemium | GitHub's code-as-database engine for writing queries that look for variants of a known bug. |
| [OSS-Fuzz and ClusterFuzz (continuous fuzzing for open source)](#oss-fuzz-and-clusterfuzz-continuous-fuzzing-for-open-source) | intermediate | free | Google's always-on fuzzing service for about 1,000 open source projects, with over 13,000 vulnerabilities it helped find and fix. |
| [syzkaller and syzbot (kernel fuzzing with a public bug dashboard)](#syzkaller-and-syzbot-kernel-fuzzing-with-a-public-bug-dashboard) | advanced | free | Google's kernel fuzzer and its bot, which has filed thousands of Linux bugs on a public dashboard with reproducers. |

### AFL++ (community-maintained coverage-guided fuzzer)

`proj-aflplusplus` | **Who:** AFL++ open source community | **Level:** intermediate | **Cost:** free | **License:** AGPL-3.0-or-later (some files Apache-2.0) | **Runs on your Mac or Linux laptop:** yes

**Topics:** fuzzing, coverage, instrumentation, memory-safety

- **What it is:** A fork and major extension of the classic american fuzzy lop fuzzer, with LLVM instrumentation, CMPLOG for solving comparisons, custom mutators, and QEMU, FRIDA and Unicorn modes for fuzzing programs without source code [KNOWN]. It is one of the engines OSS-Fuzz runs [KNOWN].
- **What makes it unusual:** It packs a decade of academic fuzzing research into one tool, so its many modes and environment variables can feel like a research paper collection with a command line [INFERRED]. Binary-only modes let it test programs without their source: QEMU and FRIDA for ordinary programs, Unicorn for non-Linux targets [KNOWN].
- **What you learn:** You learn what coverage feedback is, why a fuzzer needs a fast fork server, and why magic-number comparisons stop naive fuzzers [INFERRED]. Fuzzing your own small C parser with it is the fastest way to feel why memory-safety bugs are so common [INFERRED].
- **Start here:** Use the arm64 Docker image or a Linux VM, then follow the docs' 'Fuzzing in depth' guide against a tiny C program you wrote yourself (for example a toy config-file parser).
- **Activity:** 7.0k stars, release 5.03c; last push 2026-12-19 (GitHub API for AFLplusplus/AFLplusplus, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/AFLplusplus/AFLplusplus>, <https://aflplus.plus/docs/>; opened 2026-12-22: <https://github.com/AFLplusplus/AFLplusplus/blob/stable/docs/features.md>, <https://github.com/AFLplusplus/AFLplusplus/blob/stable/docs/fuzzing_binary-only_targets.md>, <https://google.github.io/oss-fuzz/> (lists AFL++ as an engine)

### CodeQL (query code like a database to find bug variants)

`proj-codeql` | **Who:** GitHub | **Level:** intermediate | **Cost:** freemium | **License:** Queries and libraries MIT; CLI under GitHub CodeQL Terms (free on public repositories) | **Runs on your Mac or Linux laptop:** yes

**Topics:** static-analysis, taint-tracking, variant-analysis, secure-code-review

- **What it is:** A language and toolchain that extracts a codebase into a relational database and lets you write queries in an object-oriented language called QL to find bug patterns and data flows [KNOWN]. The CLI is free to use on public repositories; private organization repositories need a paid GitHub Code Security license [KNOWN].
- **What makes it unusual:** It is built for variant analysis: take one known vulnerability as a seed, write a query that describes it, and look for similar bugs, even across many repositories at once [KNOWN]. Writing good taint-tracking queries means thinking like both a compiler and an attacker [INFERRED].
- **What you learn:** You learn sources, sinks and data-flow analysis, the vocabulary behind most static application security testing [INFERRED]. It teaches you to turn one bug report into a rule that prevents a whole class of bugs in your own code [INFERRED].
- **Start here:** Install the CodeQL VS Code extension and run the standard JavaScript or Python query suite on one of your own public repositories, then read one result's data-flow path.
- **Activity:** 10.5k stars; last push 2026-12-21 (GitHub API for github/codeql, checked 2026-12-22).
- **Sources (opened 2026-12-19):** <https://codeql.github.com/docs/codeql-overview/about-codeql>, <https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-cli>, <https://github.com/github/codeql>

### OSS-Fuzz and ClusterFuzz (continuous fuzzing for open source)

`proj-oss-fuzz` | **Who:** Google | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** fuzzing, sanitizers, vulnerability-disclosure, ci

- **What it is:** A free service that fuzzes critical open source projects around the clock, using the libFuzzer, AFL++, Honggfuzz and Centipede engines plus sanitizers, on top of the ClusterFuzz distributed execution and reporting system [KNOWN]. It supports C/C++, Rust, Go, Python, Java, JavaScript and Lua [KNOWN].
- **What makes it unusual:** It ran about 4 trillion test cases a week at launch in 2016 [KNOWN], a scale no student lab can match [INFERRED]. By May 2025 it had helped identify and fix over 13,000 vulnerabilities and 50,000 bugs across 1,000 projects [KNOWN]. Bugs go into a tracker under a 90-day disclosure deadline [KNOWN], so it is also a working model of how responsible disclosure is run as a machine [INFERRED].
- **What you learn:** You see how a fuzz target (one small function that feeds bytes into a library) becomes a security control that never sleeps [INFERRED]. Reading real project integrations teaches build systems, sanitizers and how crash triage, deduplication and regression ranges are automated [INFERRED].
- **Start here:** Read the OSS-Fuzz docs home and its new-project guide, then pick one small project you already know in the oss-fuzz repo's projects/ folder and read its Dockerfile, build.sh and fuzz target to see how it is wired.
- **Activity:** 13.0k stars; last push 2026-12-19 (GitHub API for google/oss-fuzz, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://google.github.io/oss-fuzz/>, <https://opensource.googleblog.com/2016/12/announcing-oss-fuzz-continuous-fuzzing.html>, <https://github.com/google/oss-fuzz>

### syzkaller and syzbot (kernel fuzzing with a public bug dashboard)

`proj-syzkaller-syzbot` | **Who:** Google | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** kernel, fuzzing, operating-systems, bisection | **Most students don't know this one**

- **What it is:** syzkaller is a coverage-guided fuzzer for operating system kernels, and syzbot is the continuous system that builds kernels, fuzzes them and reports findings to kernel mailing lists and a public dashboard at syzkaller.appspot.com [KNOWN]. It supports Linux, FreeBSD, NetBSD, OpenBSD, Fuchsia, gVisor and Windows [KNOWN].
- **What makes it unusual:** The input is a sequence of system calls described in a special notation, the target runs inside virtual machines, and some crashes depend on races [KNOWN]. That makes a kernel much harder to fuzz than a library [INFERRED]. By 2023 syzbot had about 17,000 findings, 3,400+ kernel commits mention it, and it automatically tries to bisect to the commit that caused a bug, on a best-effort basis [KNOWN]. Its own talk shows reproducers go with faster responses: 39% of reports with a reproducer and a cause bisection were addressed within 45 days, versus 14% with neither (public reports, 2020-2023) [KNOWN].
- **What you learn:** You learn how kernels expose attack surface through system calls and how to measure a fuzzer's value by bugs actually fixed, not bugs found [INFERRED]. The public dashboard is a free library of real kernel crash reports with stack traces you can read like case studies [INFERRED].
- **Start here:** Read the 2023 Linux Plumbers talk slides on seven years of syzbot, then open the public syzbot dashboard and read three fixed bugs end to end (report, reproducer, fixing commit).
- **Activity:** 6.4k stars; last push 2026-12-19 (GitHub API for google/syzkaller, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://lpc.events/event/17/contributions/1521/attachments/1272/2698/LPC%2723_%20Syzbot_%207%20years%20of%20continuous%20kernel%20fuzzing.pdf>, <https://github.com/google/syzkaller>, <https://android.googlesource.com/platform/external/syzkaller/+/31e097a19f5fac01cf3d744f582f4c07ec8fd3ca/docs/syzbot.md>
