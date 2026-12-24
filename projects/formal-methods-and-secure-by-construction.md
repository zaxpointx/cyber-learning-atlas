# Formal methods and secure by construction

Proving or building software so whole classes of bugs cannot happen.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [SELinux, the NSA research project that ships in Android and most Linux servers](#selinux-the-nsa-research-project-that-ships-in-android-and-most-linux-servers) | intermediate | free | NSA research released in 2000 that brought mandatory access control into Linux and now protects every Android phone. |
| [DARPA HACMS and seL4: the helicopter hackers could not break](#darpa-hacms-and-sel4-the-helicopter-hackers-could-not-break) | advanced | free | DARPA program that used the mathematically proven seL4 kernel to make a Boeing helicopter that its red team could not take over. |
| [DARPA SafeDocs: making file formats like PDF safe to parse](#darpa-safedocs-making-file-formats-like-pdf-safe-to-parse) | advanced | free | DARPA program that went after document security at the source by formalizing parts of the PDF spec and generating safer parsers. |
| [DARPA TRACTOR: Translating All C to Rust, with a public test corpus from MIT Lincoln Laboratory](#darpa-tractor-translating-all-c-to-rust-with-a-public-test-corpus-from-mit-lincoln-laboratory) | advanced | free | DARPA program that aims to auto-translate C into safe, idiomatic Rust, with an MIT Lincoln Lab test corpus anyone can download. |

### SELinux, the NSA research project that ships in Android and most Linux servers

`proj-nsa-selinux` | **Who:** National Security Agency (now an open community project) | **Level:** intermediate | **Cost:** free | **License:** Varies by component (GPL-2.0 tools, LGPL-2.1 libsepol, public domain libselinux) | **Runs on your Mac or Linux laptop:** yes

**Topics:** access-control, linux, android, history

- **What it is:** Security-Enhanced Linux, started by an NSA research lab in 1999 and released publicly in December 2000 as a reference implementation of the Flask architecture for flexible mandatory access control [KNOWN]. Its push into the kernel led to the Linux Security Modules framework, and Android has fully enforced SELinux since Android 5.0 [KNOWN].
- **What makes it unusual:** Before SELinux, mandatory access control mostly lived in separate 'trusted' operating systems with fixed rules; SELinux brought flexible policy to a mainstream OS, and loadable policy modules came later [KNOWN]. On Android it confines every process, even root, with default deny [KNOWN]. Writing correct policy is famously hard, which is why many admins turn it off [INFERRED].
- **What you learn:** You learn the difference between discretionary access control (file owners decide) and mandatory access control (a system policy decides), which is a Security+ level idea you can see working [INFERRED]. It is a real case of a spy agency's research ending up in billions of phones [INFERRED].
- **Start here:** In a Fedora or Rocky Linux VM, run 'getenforce' and 'ls -Z' to see security labels, then read the NSA history article to understand why those labels exist.
- **Activity:** 1.7k stars for the userspace repo; last push 2026-12-19 (GitHub API for SELinuxProject/selinux, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.govinfo.gov/content/pkg/GPO-TNW-18-2-2009/pdf/GPO-TNW-18-2-2009-3.pdf>, <https://source.android.com/docs/security/features/selinux>, <https://github.com/SELinuxProject/selinux>

### DARPA HACMS and seL4: the helicopter hackers could not break

`proj-hacms-sel4` | **Who:** DARPA, with seL4 (originally CSIRO's Data61 and UNSW) and Boeing | **Level:** advanced | **Cost:** free | **License:** GPL-2.0 kernel, BSD-2-Clause user-level code | **Runs on your Mac or Linux laptop:** partly

**Topics:** formal-verification, microkernels, isolation, drones | **Most students don't know this one**

- **What it is:** A DARPA program that used formal methods (math proofs checked by machine) to rebuild the software of a quadcopter and Boeing's Unmanned Little Bird helicopter so a red team could not take over flight control [KNOWN]. The core was the seL4 microkernel, which has a machine-checked proof that its code matches its specification [KNOWN].
- **What makes it unusual:** Before the work, a red team got into the helicopter's flight computer; afterward, with six weeks and even root access to a camera partition, they stayed trapped in that partition, including on a flight with pilots aboard [KNOWN]. The team on the quadcopter rewrote about 80,000 of 100,000 lines with formal methods [KNOWN]. The paper says not everything was proven: the argument for the security of the whole system was still informal, and some components were only shown to be type-safe [KNOWN].
- **What you learn:** You learn the 'seismic retrofit' pattern: run the old system in a VM on a proven kernel, then split it into isolated pieces and rewrite only the critical ones [KNOWN]. This is the clearest real-world proof that isolation by design beats patching bugs one at a time [INFERRED].
- **Start here:** Read the 'Formally Verified Software in the Real World' paper, then set up the seL4 tutorials in their Docker container and run the hello-world tutorial in QEMU.
- **Activity:** 6.0k stars for seL4; last push 2026-12-14 (GitHub API for seL4/seL4, checked 2026-12-19).
- **See also:** [seL4 in the software engineering atlas](https://github.com/zaxpointx/software-engineering-atlas/blob/main/projects/operating-systems.md#sel4-the-formally-verified-microkernel) for the kernel itself.
- **Sources (opened 2026-12-19):** <https://www.darpa.mil/news/resources/case-studies/hacms>, <https://cgi.cse.unsw.edu.au/~ikuz/publications/cacm.18.pdf>, <https://github.com/seL4/seL4>, <https://docs.sel4.systems/Tutorials/setting-up.html>

### DARPA SafeDocs: making file formats like PDF safe to parse

`proj-darpa-safedocs` | **Who:** DARPA with the PDF Association, Galois, Trail of Bits, NASA JPL and others | **Level:** advanced | **Cost:** free | **License:** varies by tool (DaeDaLus is BSD-3-Clause) | **Runs on your Mac or Linux laptop:** partly

**Topics:** parsers, langsec, pdf, file-formats | **Most students don't know this one**

- **What it is:** A DARPA program that attacked the root cause of document exploits: ambiguous file format specs and hand-written parsers [KNOWN]. It produced the Arlington PDF Model (a machine-readable definition of PDF objects), a large public PDF research corpus, parser-generator languages like DaeDaLus, and tools like PolyFile and PolyTracker [KNOWN].
- **What makes it unusual:** Researchers filed 117 disambiguating edits against the ISO PDF 2.0 standard itself, and ISO approved 88 [KNOWN]. DARPA reports that automated test and parser generation cut one task from three years of work to one day [KNOWN]. Generating the code helps avoid the mistakes people make when they misread or skip part of a spec [KNOWN]. It can still be wrong if the format description is wrong [INFERRED].
- **What you learn:** You learn why 'parse, then trust' is the key security boundary in almost every program, and why the spec is often the real bug [INFERRED]. It ties together formal languages from computer science class with practical security [INFERRED].
- **Start here:** Read DARPA's SafeDocs summary, then open the DaeDaLus user guide and read one of the small example format files (such as the PPM image description) to see what a formal format spec looks like.
- **Activity:** DaeDaLus 99 stars; last push 2026-12-09 (GitHub API for GaloisInc/daedalus, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.darpa.mil/news/2023/safedocs>, <https://www.pdfa.org/a-safedocs-update>, <https://github.com/GaloisInc/daedalus>

### DARPA TRACTOR: Translating All C to Rust, with a public test corpus from MIT Lincoln Laboratory

`proj-darpa-tractor` | **Who:** DARPA with MIT Lincoln Laboratory (test and evaluation) | **Level:** advanced | **Cost:** free | **License:** MIT (test corpus) | **Runs on your Mac or Linux laptop:** partly

**Topics:** memory-safety, rust, c, benchmarks | **Most students don't know this one**

- **What it is:** A DARPA program that aims to automate translating old C code into idiomatic Rust, combining static and dynamic analysis with machine learning such as large language models, to eliminate memory safety bugs at the source [KNOWN]. MIT Lincoln Laboratory acts as the independent evaluator and publishes batteries of C test programs, inputs and expected outputs [KNOWN].
- **What makes it unusual:** The goal is Rust with the quality and style a skilled Rust developer would produce [KNOWN]. That is much harder than line by line conversion [INFERRED]. The corpus holds back hidden tests until after each evaluation, uses Falco to watch system calls, and marks undefined-behavior cases so translators are not graded on C code that has no defined meaning [KNOWN]. The README's sample run finds 340 test cases, tests 338 and skips 2, with 2,628 test vectors passed and 158 skipped [KNOWN].
- **What you learn:** You learn exactly why memory safety bugs happen in C and what a compiler that refuses unsafe programs buys you [INFERRED]. The corpus is also a model of how to build a fair benchmark for AI coding tools: hidden tests, behavior-based checks and clear rules for undefined behavior [INFERRED].
- **Start here:** Clone the public test corpus, pick one small test in a B01 synthetic battery, read its C source and its cando_vector.json, and hand-translate it to Rust yourself before ever trying an AI tool.
- **Activity:** 19 stars; last push 2026-09-14 (GitHub API for DARPA-TRACTOR-Program/PUBLIC-Test-Corpus, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.darpa.mil/research/programs/translating-all-c-to-rust>, <https://www.ll.mit.edu/tractor>, <https://github.com/DARPA-TRACTOR-Program/PUBLIC-Test-Corpus/>, <https://github.com/DARPA-TRACTOR-Program/PUBLIC-Test-Corpus>
