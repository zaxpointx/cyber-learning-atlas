# Cryptography and protocols

Protocols and test suites that keep crypto honest.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Certificate Transparency (public logs of every web certificate)](#certificate-transparency-public-logs-of-every-web-certificate) | intermediate | free | Public append-only logs of web certificates that make a rogue certificate impossible to issue quietly. |
| [WireGuard (small, formally verified VPN protocol)](#wireguard-small-formally-verified-vpn-protocol) | intermediate | free | A VPN under 4,000 lines of code with machine-checked protocol proofs and no cipher negotiation. |
| [Project Wycheproof (test vectors that catch crypto library bugs)](#project-wycheproof-test-vectors-that-catch-crypto-library-bugs) | advanced | free | Thousands of crypto test vectors that turned famous attacks into unit tests and found 40+ library bugs. |

### Certificate Transparency (public logs of every web certificate)

`proj-certificate-transparency` | **Who:** Certificate Transparency community | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 for Google's Go code (not confirmed) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** pki, merkle-trees, tls, transparency-logs | **Most students don't know this one**

- **What it is:** An ecosystem of append-only, publicly queryable logs where certificate authorities must record certificates, built on Merkle trees with signed tree heads [KNOWN]. Chrome and Safari require certificates to carry signed proofs (SCTs) from logs [KNOWN].
- **What makes it unusual:** It does not stop a certificate authority from issuing a bad certificate; it makes misissuance impossible to hide, because monitors can prove a log is append-only and that a given certificate is in it [KNOWN]. A clever 'poison extension' on precertificates solves the chicken-and-egg problem of needing the log's proof before the certificate exists [KNOWN].
- **What you learn:** You learn Merkle trees, inclusion and consistency proofs, and the idea of transparency as a security control, the same idea Sigstore's Rekor log uses [INFERRED]. Domain owners can watch the logs for certificates issued for their names, which is a practical defensive skill [KNOWN].
- **Start here:** Read the 'How CT works' page, then write a 30-line Python script that builds a Merkle tree over five strings and checks an inclusion proof for one of them.
- **Activity:** Not checked yet. Run the GitHub API check in AGENTS.md section 5.
- **Sources (opened 2026-12-19):** <https://certificate.transparency.dev/howctworks/>, <https://github.com/google/certificate-transparency-go>

### WireGuard (small, formally verified VPN protocol)

`proj-wireguard` | **Who:** WireGuard project | **Level:** intermediate | **Cost:** free | **License:** GPL-2.0 for the Linux module (not confirmed) | **Runs on your Mac or Linux laptop:** yes

**Topics:** vpn, protocol-design, formal-verification, noise-protocol

- **What it is:** A VPN tunnel whose Linux implementation is under 4,000 lines of code excluding crypto primitives, built on a Noise IK handshake with fixed primitives (Curve25519, ChaCha20-Poly1305, BLAKE2s) [KNOWN]. Its protocol has been verified with Tamarin and CryptoVerif, and parts of its Curve25519 code come from formally verified projects (HACL* and Fiat-Crypto) [KNOWN].
- **What makes it unusual:** It deliberately rejects cipher negotiation, arguing that agility caused years of TLS trouble [KNOWN]. It stays silent to any unauthenticated packet, so scanners cannot even tell it is there, and uses encrypted cookies to resist floods [KNOWN]. Few production protocols have both a tiny code base and machine-checked proofs [INFERRED].
- **What you learn:** You learn how to read a real protocol paper, what forward secrecy and key-compromise impersonation mean, and how 'cryptokey routing' ties keys to IP addresses [INFERRED]. It is a model of security through simplicity [INFERRED].
- **Start here:** Read the NDSS 2017 WireGuard paper, then set up a tunnel between two VMs you own and trace one handshake in Wireshark.
- **See also:** its small code base also makes it a good software engineering read, next to the [security architecture page](../software-engineering/security-architecture.md) [INFERRED].
- **Sources (opened 2026-12-19):** <https://www.ndss-symposium.org/wp-content/uploads/2017/09/ndss2017_04A-3_Donenfeld_paper.pdf>, <https://wireguard.com/formal-verification>

### Project Wycheproof (test vectors that catch crypto library bugs)

`proj-wycheproof` | **Who:** C2SP (originally Google security engineers) | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** cryptography, test-vectors, implementation-bugs, unit-testing | **Most students don't know this one**

- **What it is:** A community repository of JSON test vectors that check crypto libraries against known attacks and implementation bugs, covering AES-GCM, ChaCha20-Poly1305, ECDSA, EdDSA, RSA, X25519 and post-quantum ML-KEM and ML-DSA [KNOWN]. At launch in 2016 its 80+ tests found over 40 security bugs, including private-key recovery in widely used DSA and ECDH code [KNOWN].
- **What makes it unusual:** Its insight is that decades of academic crypto attacks (invalid curves, biased nonces, Bleichenbacher's padding attack) can be turned into ordinary unit tests, so developers do not need to read hundreds of papers [KNOWN]. Its authors stress that passing does not prove a library secure, only that it resists these known attacks [KNOWN].
- **What you learn:** You learn why 'the math is secure' and 'the code is secure' are different claims, and what edge cases crypto code must reject [INFERRED]. It is a great way to understand attacks by reading the defenses [INFERRED].
- **Start here:** Pick one JSON file (for example an X25519 or AES-GCM vector file), write a small test that runs your language's standard crypto library against it, and read the 'flags' on any vectors marked invalid.
- **Activity:** 3.2k stars; last push 2026-12-14 (GitHub API for C2SP/wycheproof, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/C2SP/wycheproof>, <https://security.googleblog.com/2016/12/project-wycheproof.html>
