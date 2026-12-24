# Binary analysis

Understanding programs when you only have the compiled file.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [angr (binary analysis and symbolic execution framework)](#angr-binary-analysis-and-symbolic-execution-framework) | advanced | free | UC Santa Barbara's Python framework for taking apart compiled programs with symbolic execution. |

### angr (binary analysis and symbolic execution framework)

`proj-angr` | **Who:** UC Santa Barbara Computer Security Lab and Arizona State University SEFCOM (Shellphish) | **Level:** advanced | **Cost:** free | **License:** BSD-2-Clause | **Runs on your Mac or Linux laptop:** yes

**Topics:** symbolic-execution, reverse-engineering, program-analysis, python | **Most students don't know this one**

- **What it is:** A platform-agnostic set of Python libraries for disassembly, control-flow analysis, symbolic execution and decompilation of compiled programs [KNOWN]. It is built by university security labs and their CTF team, Shellphish [KNOWN].
- **What makes it unusual:** Symbolic execution treats program inputs as math variables and asks a constraint solver which input reaches a given line, which explodes in cost as paths multiply [INFERRED]. angr came out of academic and competition work, and its team's tooling grew from automated hacking contests (the CTF team behind it) [KNOWN for the CTF team, INFERRED for the history].
- **What you learn:** You learn how a binary becomes a control-flow graph, an intermediate language and a set of constraints, which is the core of modern automated program analysis [INFERRED]. It is a bridge between the Fuzzing Book's ideas and real compiled code [INFERRED].
- **Start here:** pip install angr (an Apple Silicon wheel exists), then work through the docs' 'Top-level interfaces' page on a small crackme-style program you compile yourself.
- **Activity:** 9.5k stars; PyPI release 10.0.9 on 2026-12-16; last push 2026-12-19 (GitHub API for angr/angr, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/angr/angr>, <https://pypi.org/project/angr/>
