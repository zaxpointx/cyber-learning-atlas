# Supply chain and trust

Knowing the code you run is the code that was written.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Reproducible Builds](#reproducible-builds) | intermediate | free | A movement to make builds bit-for-bit repeatable so anyone can check a binary matches its source. |
| [Sigstore (keyless code signing with a public transparency log)](#sigstore-keyless-code-signing-with-a-public-transparency-log) | intermediate | free | Sign software with your login instead of a long-lived key, with every signature recorded in a public log. |
| [Bootstrappable Builds and the full-source bootstrap (live-bootstrap, stage0)](#bootstrappable-builds-and-the-full-source-bootstrap-live-bootstrap-stage0) | advanced | free | Rebuilding an entire Linux system from a 357-byte seed to answer the trusting-trust compiler problem. |
| [The Update Framework (TUF) and Uptane](#the-update-framework-tuf-and-uptane) | advanced | free | A spec for update systems that stay safe even after some signing keys are stolen, also used in cars. |

### Reproducible Builds

`proj-reproducible-builds` | **Who:** Reproducible Builds project | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** yes

**Topics:** build-systems, supply-chain, verification, linux-distributions | **Most students don't know this one**

- **What it is:** A cross-project effort and set of practices that create an independently verifiable path from source code to binary, so anyone can rebuild a package and get bit-for-bit the same file [KNOWN]. It publishes roughly monthly progress reports [KNOWN].
- **What makes it unusual:** Compilers and build tools leak timestamps, file orderings, paths and locale settings into binaries, so making two builds identical takes years of patching across whole operating systems [INFERRED]. The payoff is detecting a compromised build machine, the kind of attack that changes binaries while the source looks clean [KNOWN].
- **What you learn:** You learn exactly where non-determinism hides in a build, and why 'the source is open' does not prove 'the binary is honest' [INFERRED]. It pairs naturally with Sigstore and SLSA as the verification half of supply chain security [INFERRED].
- **Start here:** Read 'Which problems do Reproducible Builds solve?', then build one of your own small projects twice in different folders and compare the output hashes to find what differs.
- **Sources (opened 2026-12-19):** <https://reproducible-builds.org/>, <https://reproducible-builds.org/docs/which-problems-do-reproducible-builds-solve/>

### Sigstore (keyless code signing with a public transparency log)

`proj-sigstore` | **Who:** Open Source Security Foundation (Linux Foundation) | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 (not confirmed on page) | **Runs on your Mac or Linux laptop:** yes

**Topics:** code-signing, transparency-logs, supply-chain, pki

- **What it is:** An open source project for signing and verifying release files, container images, binaries and SBOMs, made of Cosign (the client), Fulcio (a certificate authority that issues short-lived certificates tied to an identity) and Rekor (an append-only transparency log) [KNOWN].
- **What makes it unusual:** It removes the hardest part of code signing, keeping a private key safe for years: Cosign makes a throwaway key, proves who you are with an OpenID Connect login, gets a short-lived certificate, signs once and discards the key [KNOWN]. Trust moves from 'who holds this key' to 'which identity signed this, as recorded in a public log' [INFERRED].
- **What you learn:** You learn certificates, OIDC identity, transparency logs and how verifiers check identity and log inclusion, all in one workflow [INFERRED]. It is the practical side of the SLSA ideas already in the atlas [INFERRED].
- **Start here:** Install Cosign from Homebrew, sign a text file you made with 'cosign sign-blob' using your own login, then verify it with 'cosign verify-blob' and look up your entry in the Rekor log.
- **Activity:** Not checked yet. Run the GitHub API check in AGENTS.md section 5.
- **Sources (opened 2026-12-19):** <https://docs.sigstore.dev/>, <https://cdn.jsdelivr.net/gh/sigstore/cosign@main/README.md>, <https://github.com/sigstore/cosign>

### Bootstrappable Builds and the full-source bootstrap (live-bootstrap, stage0)

`proj-bootstrappable-builds` | **Who:** Bootstrappable Builds community, GNU Guix, live-bootstrap | **Level:** advanced | **Cost:** free | **License:** Free software, per-file (REUSE); not confirmed | **Runs on your Mac or Linux laptop:** partly

**Topics:** compilers, trusting-trust, supply-chain, bootstrapping | **Most students don't know this one**

- **What it is:** An effort to build a whole Linux system from source starting with a tiny binary seed: in GNU Guix the package graph of over 22,000 nodes is rooted in a 357-byte hex0 program [KNOWN]. The chain climbs from hex0 through stage0-posix and the M2-Planet C compiler to GNU Mes, TinyCC and finally GCC [KNOWN].
- **What makes it unusual:** It is a direct answer to the famous 'trusting trust' problem, where a compromised compiler could hide a backdoor that never appears in any source code [KNOWN]. Every stage must be small enough for a human to audit, so people wrote assemblers and compilers by hand in hex and in minimal languages [KNOWN]. live-bootstrap goes further, starting from a minimal kernel written in hex0 [KNOWN].
- **What you learn:** You learn how compilers bootstrap themselves and why a binary seed is a trust decision [INFERRED]. It is one of the deepest supply chain lessons available: how far down you can verify before you must trust something [INFERRED].
- **Start here:** Read the 2023 Guix blog post on the full-source bootstrap and draw its chain from the 357-byte seed up to GCC, then read the classic 1984 'Reflections on Trusting Trust' lecture it responds to.
- **Activity:** 788 stars; last push 2026-12-12 (GitHub API for fosslinux/live-bootstrap, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://guix.gnu.org/blog/2023/the-full-source-bootstrap-building-from-source-all-the-way-down/>, <https://github.com/fosslinux/live-bootstrap/>, <https://github.com/fosslinux/live-bootstrap>

### The Update Framework (TUF) and Uptane

`proj-tuf` | **Who:** TUF project (CNCF, Linux Foundation) | **Level:** advanced | **Cost:** free | **License:** MIT or Apache-2.0 (dual) | **Runs on your Mac or Linux laptop:** yes

**Topics:** software-updates, threat-modeling, key-management, automotive | **Most students don't know this one**

- **What it is:** A specification and reference implementation for secure software update systems that defends against rollback, freeze, mix-and-match, malicious mirror and key compromise attacks, among others [KNOWN]. Uptane is a variant of TUF for over-the-air car updates [KNOWN].
- **What makes it unusual:** Its design assumes some keys will be stolen and plans for it: trust is split across roles, signatures need a threshold of keys, trust expires unless renewed, and clients never accept files older than ones already seen [KNOWN]. Most people think 'signed update' means safe, and TUF's attack list shows a dozen ways a signed update system still fails [INFERRED].
- **What you learn:** You learn threat modeling at the level of a whole distribution system, including attacks that need no broken crypto at all, like serving an old but validly signed version [INFERRED]. The Python reference code is written to be a readable guide for implementers [KNOWN].
- **Start here:** Read the TUF 'Security' page and list each attack in your own words with one real-world example you can find, then read the python-tuf ngclient example that updates from a local test repository.
- **Activity:** 1.7k stars; last push 2026-12-16 (GitHub API for theupdateframework/python-tuf, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://theupdateframework.io/security/>, <https://github.com/theupdateframework/tuf>, <https://github.com/theupdateframework/python-tuf>
