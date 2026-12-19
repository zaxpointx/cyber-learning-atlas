# Secure platforms and hardware

Operating systems and chips designed around isolation.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Qubes OS (security by compartmentalization)](#qubes-os-security-by-compartmentalization) | intermediate | free | A desktop OS that runs each activity in its own Xen VM so one hacked app cannot reach the rest. |
| [CHERI and Morello (capability hardware for memory safety)](#cheri-and-morello-capability-hardware-for-memory-safety) | advanced | free | Cambridge and Arm's hardware that makes out-of-bounds pointers impossible, runnable in an emulator. |

### Qubes OS (security by compartmentalization)

`proj-qubes-os` | **Who:** Qubes OS project | **Level:** intermediate | **Cost:** free | **License:** GPL-2.0 for most components (not confirmed) | **Runs on your Mac or Linux laptop:** no (x86 only)

**Topics:** virtualization, isolation, xen, endpoint-security

- **What it is:** A desktop operating system that splits your work into many lightweight Xen virtual machines (qubes), so a compromised browser in one qube cannot reach files in another, with secure copy-paste, disposable VMs and separate network VMs [KNOWN].
- **What makes it unusual:** It accepts that apps will be hacked and designs around containment instead of prevention [KNOWN]. It needs a 64-bit Intel or AMD CPU with VT-x/AMD-V and an IOMMU (VT-d/AMD-Vi), 6 GB RAM minimum, and is not recommended inside a VM, so it will not run on an Apple Silicon Mac [KNOWN].
- **What you learn:** You learn isolation as an architecture: trust domains, what the hypervisor must protect, and why device drivers and networking get their own VMs [INFERRED]. Even just reading its design docs teaches threat modeling for a whole desktop [INFERRED].
- **Start here:** Read the Qubes 'Security design goals' and architecture pages and sketch how you would split your own daily work into qubes; install only if you have spare x86 hardware that meets the requirements.
- **Activity:** Not checked yet. Run the GitHub API check in AGENTS.md section 5.
- **Sources (opened 2026-12-19):** <https://doc.qubes-os.org/en/r4.3/developer/system/security-design-goals.html>, <https://doc.qubes-os.org/en/latest/user/hardware/system-requirements.html>, <https://github.com/QubesOS/qubes-issues>

### CHERI and Morello (capability hardware for memory safety)

`proj-cheri` | **Who:** University of Cambridge Computer Laboratory, with Arm | **Level:** advanced | **Cost:** free | **License:** Mixed open source (CheriBSD BSD-style; not confirmed) | **Runs on your Mac or Linux laptop:** partly

**Topics:** memory-safety, computer-architecture, capabilities, compartmentalization | **Most students don't know this one**

- **What it is:** CHERI adds hardware 'capabilities' (pointers that carry bounds and permissions the CPU enforces) to existing instruction sets, giving fine-grained memory protection and compartments [KNOWN]. Morello is an experimental multi-core CHERI Arm CPU and board built under the UK's Digital Security by Design programme [KNOWN].
- **What makes it unusual:** Instead of finding memory bugs one by one, it changes the hardware so an out-of-bounds pointer simply cannot be used [INFERRED]. Porting real software (CheriBSD, nginx, OpenSSH, WebKit demos) shows what breaks when C pointers become unforgeable [KNOWN]. You can run it without the hardware in CHERI-QEMU, which emulates Morello and CHERI-RISC-V [KNOWN].
- **What you learn:** You learn why memory-safety bugs dominate vulnerability lists and the hardware-level alternative to rewriting everything in a memory-safe language [INFERRED]. It connects CPU architecture, compilers and operating systems in one project [INFERRED].
- **Start here:** Read the CHERI QEMU page, use cheribuild in a Linux VM to build and boot CheriBSD for RISC-V in emulation, then compile a tiny C program with an off-by-one bug and watch the hardware stop it.
- **Activity:** Not checked yet. Run the GitHub API check in AGENTS.md section 5.
- **Sources (opened 2026-12-19):** <https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/cheri-morello-software.html>, <https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/cheri-qemu.html>, <https://github.com/CTSRD-CHERI/cheribuild>
