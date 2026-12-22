# Secure platforms and hardware

Operating systems, browsers and chips designed around isolation.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Chromium Site Isolation and security architecture](#chromium-site-isolation-and-security-architecture) | advanced | free | How Chrome re-architected so different sites get different processes, work that Spectre made urgent, with public design docs and a USENIX paper. |
| [Qubes OS (security by compartmentalization)](#qubes-os-security-by-compartmentalization) | intermediate | free | A desktop OS that runs activities in separate Xen VMs to keep one hacked app away from the rest. |
| [CHERI and Morello (capability hardware for memory safety)](#cheri-and-morello-capability-hardware-for-memory-safety) | advanced | free | Cambridge and Arm's hardware that blocks the use of out-of-bounds pointers, runnable in an emulator. |

### Chromium Site Isolation and security architecture

`se-chromium-site-isolation` | **Who:** Google Chrome team | **Level:** advanced | **Cost:** free | **License:** BSD-3-Clause (Chromium) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** browser-security, sandboxing, spectre, design-docs | **Most students don't know this one**

- **What it is:** Site Isolation puts pages from different sites, including cross-site iframes, into separate sandboxed renderer processes and blocks most cross-site HTML, XML, JSON and PDF files from reaching them [KNOWN]. It was enabled for all sites on desktop in Chrome 67 to mitigate Spectre-style data reads, while Android isolates only some sites [KNOWN].
- **What makes it hard:** Spectre meant a web page could read its own process memory without any Chrome bug [KNOWN]. The project was already under way (its talks date from January 2015) [KNOWN], and Spectre made it more urgent [INFERRED]. It needed a major architecture change: out-of-process iframes composited into one page, tracked with an internal unit called the SiteInstance [KNOWN]. A USENIX Security 2019 paper describes the work [KNOWN].
- **What you learn:** You learn defense in depth, threat modeling and how a security change can force a deep architecture change in a huge codebase [INFERRED]. The public design docs are a model of how to write a design doc [INFERRED].
- **Start here:** Read the Site Isolation design doc and draw the browser process, two renderer processes and one cross-site iframe on paper, marking which process can see which data.
- **Sources (opened 2026-12-19):** <https://www.chromium.org/Home/chromium-security/site-isolation/>, <https://www.chromium.org/developers/design-documents/site-isolation>; opened 2026-12-22: <https://www.usenix.org/conference/usenixsecurity19/presentation/reis>

### Qubes OS (security by compartmentalization)

`proj-qubes-os` | **Who:** Qubes OS project | **Level:** intermediate | **Cost:** free | **License:** GPL-2.0 unless a component says otherwise | **Runs on your Mac or Linux laptop:** no (x86 only)

**Topics:** virtualization, isolation, xen, endpoint-security

- **What it is:** A desktop operating system that splits your work into many lightweight Xen virtual machines (qubes), so a compromised browser in one qube is kept away from files in another, with secure copy-paste, disposable VMs and separate network VMs [KNOWN].
- **What makes it unusual:** It accepts that apps will be hacked and designs around containment instead of prevention [KNOWN]. It needs a 64-bit Intel or AMD CPU with VT-x/AMD-V and an IOMMU (VT-d/AMD-Vi), 6 GB RAM minimum, and is not recommended inside a VM [KNOWN], so it will not run on an Apple Silicon Mac [INFERRED].
- **What you learn:** You learn isolation as an architecture: trust domains, what the hypervisor must protect, and why device drivers and networking get their own VMs [INFERRED]. Even just reading its design docs teaches threat modeling for a whole desktop [INFERRED].
- **Start here:** Read the Qubes 'Security design goals' and architecture pages and sketch how you would split your own daily work into qubes; install only if you have spare x86 hardware that meets the requirements.
- **Activity:** 625 stars; last push 2026-12-17 (GitHub API for QubesOS/qubes-issues, checked 2026-12-22).
- **Sources (opened 2026-12-19):** <https://doc.qubes-os.org/en/r4.3/developer/system/security-design-goals.html>, <https://doc.qubes-os.org/en/latest/user/hardware/system-requirements.html>, <https://github.com/QubesOS/qubes-issues>

### CHERI and Morello (capability hardware for memory safety)

`proj-cheri` | **Who:** University of Cambridge Computer Laboratory, with Arm | **Level:** advanced | **Cost:** free | **License:** Mixed open source (CheriBSD is BSD-style) | **Runs on your Mac or Linux laptop:** partly

**Topics:** memory-safety, computer-architecture, capabilities, compartmentalization | **Most students don't know this one**

- **What it is:** CHERI adds hardware 'capabilities' (pointers that carry bounds and permissions the CPU enforces) to existing instruction sets, giving fine-grained memory protection and compartments [KNOWN]. Morello is an experimental multi-core CHERI Arm CPU and board built under the UK's Digital Security by Design programme [KNOWN].
- **What makes it unusual:** Instead of finding memory bugs one by one, it changes the hardware so an out-of-bounds pointer simply cannot be used [INFERRED]. Real software has been ported to it, including CheriBSD and demos of nginx, OpenSSH and WebKit [KNOWN]. Those ports show what breaks when C pointers become unforgeable [INFERRED]. You can run it without the hardware in CHERI-QEMU, which emulates Morello and CHERI-RISC-V [KNOWN].
- **What you learn:** You learn why memory-safety bugs dominate vulnerability lists and the hardware-level alternative to rewriting everything in a memory-safe language [INFERRED]. It connects CPU architecture, compilers and operating systems in one project [INFERRED].
- **Start here:** Read the CHERI QEMU page, use cheribuild in a Linux VM to build and boot CheriBSD for RISC-V in emulation, then compile a tiny C program with an off-by-one bug and watch the hardware stop it.
- **Activity:** 97 stars; last push 2026-12-13 (GitHub API for CTSRD-CHERI/cheribuild, checked 2026-12-22).
- **Sources (opened 2026-12-19):** <https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/cheri-morello-software.html>, <https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/cheri-qemu.html>, <https://github.com/CTSRD-CHERI/cheribuild>
