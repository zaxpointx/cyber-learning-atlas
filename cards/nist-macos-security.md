# NIST macOS Security Compliance Project (mSCP)

**What it is:** the official, open-source way the U.S. government hardens Apple devices. You pick a set of rules (a baseline), and mSCP generates configuration profiles, documentation, and compliance scripts that check and fix settings. A joint project of NIST, NASA, DISA and Los Alamos National Laboratory. [KNOWN: repo README]
**Repo:** https://github.com/usnistgov/macos_security, pinned at `fd08e552e00e1c235f0b81af8a5d31a7c24220ac` (2026-11-23). 2,537 stars on 2026-11-24. Website: https://pages.nist.gov/macos_security/
**License:** CC BY 4.0 per the README badge. [KNOWN]
**Level:** beginner to intermediate. **Mac fit:** native, this is the one project here built for your exact machine. **Lanes:** cyber, Linux/infrastructure (configuration management).

## Why it's special

It's the technical implementation of NIST SP 800-219 and Apple lists it on its own platform certification pages. [KNOWN: README] It also shows how a giant control catalog (NIST SP 800-53) turns into a single shell check on one Mac setting.

## How it works (the mechanism)

Every rule is one YAML file under `src/mscp/data/rules/`. Take `os_firewall_log_enable.yaml`: [KNOWN: file at the pinned commit]

1. **What and why:** a title ("Enable Firewall Logging") and a discussion of the risk.
2. **References:** which controls it satisfies, for example NIST 800-53 AU-12 and SC-7, NIST 800-171, CMMC, and a CIS benchmark item.
3. **Check:** a short script that reads the firewall's settings and prints `true` or `false`.
4. **Expected result:** `true`.
5. **Tags:** which baselines include it (800-53 low, moderate, high, CIS, and others).

The generator reads all the rule files for a baseline and writes out one compliance script, the profiles and a guide. So "compliance" becomes data plus small checks you can read. [INFERRED from structure]

## What you learn

- How a control framework connects to real settings (you'll see SC-7 again on Security+).
- How to audit a machine without changing it: run only the checks.
- How config-as-code projects are built, with schema, tests and generated output.

## Try it

1. Install per `install.md`: Python 3.12.1 or newer, a virtual environment, `pip install -r requirements.txt`, then run `./mscp.py` to see the commands. [KNOWN: install.md]
2. Pick 10 rules from the CIS baseline and read each check script before running anything. Run the **check** parts only, by hand, on your Mac. Record pass or fail.
3. For any fail, look up the control ID in [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) and write one line on why it matters.
4. Only change a setting if you understand it and can undo it. A safer path is to apply fixes in a macOS VM, not on your daily Mac. [INFERRED]

## Watch out

- The generated "fix" scripts and profiles change system settings. Don't run them on your main Mac blindly. Some rules (like disabling features) can break things you use.
- Rules move between macOS versions; check the `introduced` field and your macOS version.

## Sources

- https://github.com/usnistgov/macos_security
- https://pages.nist.gov/macos_security/
- https://csrc.nist.gov/pubs/sp/800/219/r1/final
