# Cryptography programs

Government-scale crypto work, including post-quantum.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [NIST post-quantum cryptography standards (FIPS 203, 204, 205)](#nist-post-quantum-cryptography-standards-fips-203-204-205) | advanced | free | NIST's 2024 standards for encryption and signatures that resist quantum computers, chosen through an eight-year open contest. |
| [Open Quantum Safe (liboqs): try post-quantum crypto in real code](#open-quantum-safe-liboqs-try-post-quantum-crypto-in-real-code) | advanced | free | Open source library for experimenting with post-quantum encryption and signatures, including NIST's new standards. |
| [A zero-knowledge proof made of neutrons](#a-zero-knowledge-proof-made-of-neutrons) | advanced | free | Neutrons compare two objects so a match proves they agree without revealing the design. |

### NIST post-quantum cryptography standards (FIPS 203, 204, 205)

`proj-nist-pqc` | **Who:** NIST | **Level:** advanced | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** post-quantum, cryptography, standards, nist

- **What it is:** The first three standards meant to resist future quantum computers, published August 13, 2024: FIPS 203 (ML-KEM, from CRYSTALS-Kyber) for key exchange, FIPS 204 (ML-DSA, from CRYSTALS-Dilithium) for signatures, and FIPS 205 (SLH-DSA, from SPHINCS+) as a backup signature built on different math [KNOWN].
- **What makes it unusual:** NIST ran an open, worldwide competition, assessing 82 algorithms from 25 countries over about eight years, with cryptographers around the world helping to judge them [KNOWN]. A FALCON-based signature standard is still in development [KNOWN]. NIST encouraged administrators to start adding the new standards immediately rather than waiting [KNOWN].
- **What you learn:** You learn how trust in cryptography is built in public through years of attack and review, not by secrecy [INFERRED]. You also see the real-world planning problem: every system that uses RSA or elliptic curves will need replacing [INFERRED].
- **Start here:** Read NIST's August 2024 announcement, then skim the introduction of FIPS 203 from the CSRC standards page and write down what a key encapsulation mechanism does in one sentence.
- **Sources (opened 2026-12-19):** <https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards>, <https://csrc.nist.gov/Projects/post-quantum-cryptography/pqc-standards>

### Open Quantum Safe (liboqs): try post-quantum crypto in real code

`proj-open-quantum-safe` | **Who:** Open Quantum Safe project, under the Linux Foundation's Post-Quantum Cryptography Alliance | **Level:** advanced | **Cost:** free | **License:** MIT | **Runs on your Mac or Linux laptop:** yes

**Topics:** post-quantum, cryptography, libraries, benchmarking | **Most students don't know this one**

- **What it is:** An open source C library with wrappers for Python, Go, Java, C++ and Rust that implements NIST-standard post-quantum algorithms (ML-KEM, ML-DSA, SLH-DSA) plus many research candidates, along with integrations for OpenSSL, OpenSSH and BoringSSL [KNOWN]. It began at the University of Waterloo and is now backed by the Linux Foundation's PQC Alliance [KNOWN].
- **What makes it unusual:** It holds a whole zoo of algorithms side by side (lattice, code-based, hash-based, multivariate, isogeny) so you can compare sizes and speeds [KNOWN]. Its maintainers state plainly that it is for research and prototyping, not for protecting sensitive data in production [KNOWN].
- **What you learn:** Seeing that an ML-KEM key or signature is far larger than an elliptic curve one makes the migration trade-offs real [INFERRED]. It is the practical companion to reading the NIST standards [INFERRED].
- **Start here:** Install the liboqs-python wrapper in a Python virtual environment, follow its README to generate an ML-KEM key pair and encapsulate a key, and print the sizes of the public key and ciphertext.
- **Activity:** 3.3k stars; last push 2026-12-18 (GitHub API for open-quantum-safe/liboqs, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://openquantumsafe.org/>, <https://github.com/open-quantum-safe/liboqs>

### A zero-knowledge proof made of neutrons

`hidden-neutron-proof` | **Who:** Princeton first, Princeton Plasma Physics Laboratory second | **Level:** advanced | **Cost:** free | **We ran it:** no

- **What it is:** How do you prove a nuclear warhead is real without learning how it's built? Fire neutrons through two objects and compare them so that a match reveals nothing about the design. A 2016 experiment showed the comparison working on test objects, not real warheads. [KNOWN]
- **What you learn:** The safest secret is one your system never records. [INFERRED]
- **Start here:** Read the abstract, then explain to a friend how a match can reveal nothing about the design.
- **Sources (opened 2026-12-21):** <https://www.nature.com/articles/ncomms12890>, <https://www.osti.gov/biblio/1127356>
