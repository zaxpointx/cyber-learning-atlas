# Hipcheck: score an open-source project for supply chain risk (MITRE)

**What it is:** a command-line tool that looks at an open-source repository or package and tells you whether its development practices look risky, and whether it shows signs of an active supply chain attack. [KNOWN: README]
**Repo:** https://github.com/mitre/hipcheck, pinned at `85cc5f10f59e98ee3636ebde961696d208a8a7d1` (2026-11-24). 136 stars on 2026-11-24. Docs: https://hipcheck.mitre.org/ (v3.15.0 on 2026-11-24).
**License:** Apache-2.0. [KNOWN]
**Level:** intermediate. **Mac fit:** prebuilt binary for Apple Silicon macOS (`aarch64-apple-darwin`). [KNOWN: install page] **Lanes:** cyber, software, AI and agents (dependency choices).

## Why it's special

After the [XZ Utils backdoor](../incidents/xz-utils-2024.md), "is this dependency trustworthy?" became a real question. Hipcheck turns it into measurable signals you can argue about. [INFERRED]

## How it works (the mechanism)

Every analysis is a separate **plugin**, and a policy file decides how much each one counts. The built-in plugins at the pinned commit are: activity, affiliation, binary, churn, entropy, fuzz, git, github, identity, linguist, npm, review and typo. [KNOWN: plugins/ folder and docs menu]

A few, in plain words:
- **activity:** has anyone touched this lately?
- **review:** do changes get reviewed before merging?
- **churn** and **entropy:** are there commits that are unusually large or unusually strange-looking, the kind of thing a hidden payload might create?
- **typo:** does a dependency name look like a typo of a popular one (typosquatting)?
- **fuzz:** is the project fuzz-tested?

Plugins can be written in Rust or Python and talk to the core through a query protocol. [KNOWN: docs menu] The design is described in public "RFD" documents. [KNOWN: README]

## Try it

1. Install with the script from https://hipcheck.mitre.org/docs/getting-started/install/ (read it before piping to `sh`), then `hc setup`.
2. `hc check https://github.com/expressjs/express` (the README's own example). Then check two Python packages you actually use.
3. Pick one plugin that flagged something, run `hc explain`, and write one paragraph: is it a real risk or a false alarm?

## Watch out

- Some plugins call the GitHub API and may need a token. Use a token with no scopes and never commit it. [INFERRED]
- A low score is a reason to look closer, not proof of malice.

## Sources

- https://github.com/mitre/hipcheck
- https://hipcheck.mitre.org/
- https://hipcheck.mitre.org/docs/getting-started/install/
