# Supply chain and trust

Knowing the code you run is the code that was written.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Reproducible Builds](#reproducible-builds) | intermediate | free | A movement to make builds bit-for-bit repeatable so anyone can check a binary matches its source. |
| [Sigstore (keyless code signing with a public transparency log)](#sigstore-keyless-code-signing-with-a-public-transparency-log) | intermediate | free | Sign software with your login instead of a long-lived key, with every signature recorded in a public log. |
| [Bootstrappable Builds and the full-source bootstrap (live-bootstrap, stage0)](#bootstrappable-builds-and-the-full-source-bootstrap-live-bootstrap-stage0) | advanced | free | Rebuilding a Linux system from source, starting from a 357-byte seed, to answer the trusting-trust compiler problem. |
| [The Update Framework (TUF) and Uptane](#the-update-framework-tuf-and-uptane) | advanced | free | A spec for update systems that stay safe even after some signing keys are stolen, also used in cars. |

### Reproducible Builds

`proj-reproducible-builds` | **Who:** Reproducible Builds project | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** yes

**Topics:** build-systems, supply-chain, verification, linux-distributions | **Most students don't know this one**

- **What it is:** A cross-project effort and set of practices that create an independently verifiable path from source code to binary, so anyone can rebuild a package and get bit-for-bit the same file [KNOWN]. It publishes roughly monthly progress reports [KNOWN].
- **What makes it unusual:** Compilers and build tools leak timestamps, file orderings, paths and locale settings into binaries, so making two builds identical takes years of patching across whole operating systems [INFERRED]. The payoff is detecting a compromised build machine, the kind of attack that changes binaries while the source looks clean [KNOWN].
- **What you learn:** You learn exactly where non-determinism hides in a build, and why 'the source is open' does not prove 'the binary is honest' [INFERRED]. It pairs naturally with Sigstore and SLSA as the verification half of supply chain security [INFERRED].
- **Start here:** Read 'Which problems do Reproducible Builds solve?', then build one of your own small projects twice in different folders and compare the output hashes to find what differs.
- **Sources (opened 2026-12-19):** <https://reproducible-builds.org/>, <https://reproducible-builds.org/docs/which-problems-do-reproducible-builds-solve/>; opened 2026-12-22: <https://reproducible-builds.org/docs/definition/>

### Sigstore (keyless code signing with a public transparency log)

`proj-sigstore` | **Who:** Open Source Security Foundation (Linux Foundation) | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 (cosign) | **Runs on your Mac or Linux laptop:** yes

**Topics:** code-signing, transparency-logs, supply-chain, pki

- **What it is:** An open source project for signing and verifying release files, container images, binaries and SBOMs, made of Cosign (the client), Fulcio (a certificate authority that issues short-lived certificates tied to an identity) and Rekor (an append-only transparency log) [KNOWN].
- **What makes it unusual:** It removes a hard part of code signing, keeping a private key safe for years [INFERRED]. Cosign makes a throwaway key, proves who you are with an OpenID Connect login, gets a short-lived certificate, signs once and discards the key [KNOWN]. Trust moves from 'who holds this key' to 'which identity signed this, as recorded in a public log' [INFERRED].
- **What you learn:** You learn certificates, OIDC identity, transparency logs and how verifiers check identity and log inclusion, all in one workflow [INFERRED]. It is the practical side of the SLSA ideas already in the atlas [INFERRED].
- **Start here:** Install Cosign from Homebrew, sign a text file you made with 'cosign sign-blob' using your own login, then verify it with 'cosign verify-blob' and look up your entry in the Rekor log.
- **Activity:** 6.6k stars; last push 2026-12-21 (GitHub API for sigstore/cosign, checked 2026-12-22).
- **Sources (opened 2026-12-19):** <https://docs.sigstore.dev/>, <https://cdn.jsdelivr.net/gh/sigstore/cosign@main/README.md>, <https://github.com/sigstore/cosign>

### Bootstrappable Builds and the full-source bootstrap (live-bootstrap, stage0)

`proj-bootstrappable-builds` | **Who:** Bootstrappable Builds community, GNU Guix, live-bootstrap | **Level:** advanced | **Cost:** free | **License:** Free software, per-file (REUSE) | **Runs on your Mac or Linux laptop:** partly

**Topics:** compilers, trusting-trust, supply-chain, bootstrapping | **Most students don't know this one**

- **What it is:** An effort to build a whole Linux system from source starting with a tiny binary seed: in GNU Guix the package graph of over 22,000 nodes is rooted in a 357-byte hex0 program, though a roughly 25 MiB prebuilt Guile still drives the build [KNOWN]. The chain climbs from hex0 through stage0-posix and the M2-Planet C compiler to GNU Mes, TinyCC and finally GCC [KNOWN].
- **What makes it unusual:** The famous 'trusting trust' problem is that a compromised compiler can hide a backdoor that never appears in any source code [KNOWN], and this work is one answer to it [INFERRED]. The live-bootstrap project aims for human-auditable inputs all the way up [KNOWN], which is why the early stages are written in hex and very small languages [INFERRED]. live-bootstrap can also start from a minimal kernel written in hex0 [KNOWN].
- **What you learn:** You learn how compilers bootstrap themselves and why a binary seed is a trust decision [INFERRED]. It is one of the deepest supply chain lessons available: how far down you can verify before you must trust something [INFERRED].
- **Start here:** Read the 2023 Guix blog post on the full-source bootstrap and draw its chain from the 357-byte seed up to GCC, then read the classic 1984 'Reflections on Trusting Trust' lecture it responds to.
- **Activity:** 788 stars; last push 2026-12-12 (GitHub API for fosslinux/live-bootstrap, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://guix.gnu.org/blog/2023/the-full-source-bootstrap-building-from-source-all-the-way-down/>, <https://github.com/fosslinux/live-bootstrap>; opened 2026-12-22: <https://www.cs.cmu.edu/~rdriley/487/papers/Thompson_1984_ReflectionsonTrustingTrust.pdf>

### The Update Framework (TUF) and Uptane

`proj-tuf` | **Who:** TUF project (CNCF, Linux Foundation) | **Level:** advanced | **Cost:** free | **License:** MIT or Apache-2.0 (dual) | **Runs on your Mac or Linux laptop:** yes

**Topics:** software-updates, threat-modeling, key-management, automotive | **Most students don't know this one**

- **What it is:** A specification and reference implementation for secure software update systems that defends against rollback, freeze, mix-and-match, malicious mirror and key compromise attacks, among others [KNOWN]. Uptane is a variant of TUF for over-the-air car updates [KNOWN].
- **What makes it unusual:** Its design plans for keys being stolen: trust is split across roles, signatures need a threshold of keys, trust expires unless renewed, and clients never accept files older than ones already seen [KNOWN]. Most people think 'signed update' means safe, and TUF's attack list shows about ten ways a signed update system still fails [INFERRED].
- **What you learn:** You learn threat modeling at the level of a whole distribution system, including attacks that need no broken crypto at all, like serving an old but validly signed version [INFERRED]. The Python reference code strives to be a readable guide for implementers [KNOWN].
- **Start here:** Read the TUF 'Security' page and list each attack in your own words with one real-world example you can find, then read the python-tuf ngclient example that updates from a local test repository.
- **Activity:** 1.7k stars; last push 2026-12-16 (GitHub API for theupdateframework/python-tuf, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://theupdateframework.io/security/>, <https://github.com/theupdateframework/tuf>, <https://github.com/theupdateframework/python-tuf>
