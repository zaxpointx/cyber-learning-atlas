# AI for cyber defense

Machines that find and fix bugs on their own.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Buttercup, the second place AIxCC cyber reasoning system you can run on one machine](#buttercup-the-second-place-aixcc-cyber-reasoning-system-you-can-run-on-one-machine) | advanced | freemium | Trail of Bits' open source AI bug finder and patcher from DARPA AIxCC, runnable on one strong machine with your own LLM keys. |
| [DARPA AI Cyber Challenge (AIxCC) and its seven open source cyber reasoning systems](#darpa-ai-cyber-challenge-aixcc-and-its-seven-open-source-cyber-reasoning-systems) | advanced | free | DARPA's 2025 contest where AI systems found and patched real bugs on their own; all seven finalist systems are now open source. |
| [DARPA Cyber Grand Challenge (2016) and its Challenge Binaries](#darpa-cyber-grand-challenge-2016-and-its-challenge-binaries) | advanced | free | DARPA's 2016 machine-vs-machine hacking contest; its vulnerable test programs remain a top benchmark for analysis tools. |

### Buttercup, the second place AIxCC cyber reasoning system you can run on one machine

`proj-buttercup-crs` | **Who:** Trail of Bits | **Level:** advanced | **Cost:** freemium | **License:** AGPL-3.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** ai-agents, fuzzing, automated-patching, kubernetes | **Most students don't know this one**

- **What it is:** An open source system that took second place in DARPA's AI Cyber Challenge; it combines AI-guided fuzzing and static analysis to find bugs in C and Java projects, proves each bug, and then writes and tests a patch [KNOWN].
- **What makes it unusual:** Trail of Bits says it runs anywhere from a single laptop to a big Kubernetes cluster [KNOWN]. The minimum is still heavy: 8 CPU cores, 16 GB RAM and 100 GB of disk, plus at least one paid LLM API key, and it works best with both OpenAI and Anthropic models [KNOWN]. Targets must be OSS-Fuzz compatible with existing fuzzing harnesses, and ARM64 support is only partial [KNOWN].
- **What you learn:** Running it end to end on its bundled example teaches you how a real multi-agent security pipeline is deployed, monitored and fed with tasks [INFERRED]. Reading its patch validation step shows how to stop an AI from shipping a fix that compiles but breaks the program [INFERRED].
- **Start here:** In a Linux VM or Docker Desktop with enough RAM, follow the README to deploy it and send the included example-libpng task, which ships with a known bug for exactly this purpose.
- **Activity:** 1.8k stars; last push 2026-11-02 (GitHub API for trailofbits/buttercup, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.trailofbits.com/buttercup/>, <https://github.com/trailofbits/buttercup>, <https://archive.aicyberchallenge.com/>

### DARPA AI Cyber Challenge (AIxCC) and its seven open source cyber reasoning systems

`proj-darpa-aixcc` | **Who:** DARPA with ARPA-H | **Level:** advanced | **Cost:** free | **License:** varies by team (Atlantis's LICENSE file is GPL-3.0 though its README says MIT, Buttercup is AGPL-3.0) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** ai-agents, fuzzing, automated-patching, competitions | **Most students don't know this one**

- **What it is:** A two-year DARPA competition, with a final at DEF CON 33 in 2025, where teams built fully automatic AI systems that find and patch bugs in real open source code [KNOWN]. All seven finalist systems were released as open source, along with the competition API, challenges and a scoring pipeline [KNOWN].
- **What makes it unusual:** In the final, systems found 54 of the planted bugs across 63 challenges and patched 43, and also found 18 real bugs nobody had planted, at about $152 per task and 45 minutes per patch on average [KNOWN]. A follow-up survey paper argues the winner won mainly by staying up and running the whole time, and that several systems broke down late in the 143-hour run [KNOWN]. So engineering mattered as much as clever AI [INFERRED]. A separate WOOT 2026 paper says most of these systems were still largely unusable outside their own teams, and built a framework (OSS-CRS) to fix that [KNOWN].
- **What you learn:** You see how fuzzing, static analysis and large language models are wired together into one pipeline that proves a bug and then checks its own patch [INFERRED]. The lessons about penalties for wrong answers, flaky builds and budget limits transfer directly to any AI agent you build, including research projects like a robustness lab [INFERRED].
- **Start here:** Read the SoK survey paper on arXiv (2602.07666), then open the AIxCC archive site and compare how two finalist teams describe their architecture.
- **Activity:** 671 stars on the winning Atlantis repo; last push 2025-11-25 (GitHub API for Team-Atlanta/aixcc-afc-atlantis, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://darpa.mil/news/2025/aixcc-results>, <https://archive.aicyberchallenge.com/>, <https://arxiv.org/html/2602.07666v1>, <https://www.usenix.org/node/320148>, <https://github.com/Team-Atlanta/aixcc-afc-atlantis>

### DARPA Cyber Grand Challenge (2016) and its Challenge Binaries

`proj-darpa-cgc` | **Who:** DARPA (challenge binaries ported by Trail of Bits) | **Level:** advanced | **Cost:** free | **License:** MIT (cb-multios port) | **Runs on your Mac or Linux laptop:** partly

**Topics:** autonomous-cyber, program-analysis, benchmarks, history | **Most students don't know this one**

- **What it is:** The first all-machine hacking tournament, held August 4, 2016 in Las Vegas, where seven autonomous systems were challenged to find and patch hidden bugs in never-seen software within seconds; DARPA named ForAllSecure's Mayhem the preliminary winner that night, with a $2 million first prize [KNOWN]. The purpose-built vulnerable programs from the event live on as the cb-multios benchmark, ported to Linux, macOS and Windows [KNOWN].
- **What makes it unusual:** The machines played Capture the Flag against each other with no humans, defending their own code while probing rivals [KNOWN]. The challenge binaries come with two kinds of tests: POLLs (normal behavior that must keep working) and POVs (proofs that a bug exists) [KNOWN]. Together they check that a patch stops the bug without breaking the program [INFERRED]. The port's README calls them the best available benchmark for evaluating program analysis tools [KNOWN].
- **What you learn:** CGC is the direct ancestor of AIxCC, so studying both shows what changed in nine years: symbolic execution and fuzzing then, LLMs on top of them now [INFERRED]. Building the binaries and running only the POLL functional tests teaches test-driven thinking about patches without touching anyone else's system [INFERRED].
- **Start here:** In a Linux VM, build cb-multios following its README, pick one challenge, read its description, and run its POLL functional tests with tester.py.
- **Activity:** 545 stars; last push 2023-06-29 (GitHub API for trailofbits/cb-multios, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.darpa.mil/news/2016/mayhem-winner-cyber-grand-challenge>, <https://www.github.com/trailofbits/cb-multios>, <https://github.com/trailofbits/cb-multios>
