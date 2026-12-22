# SSVC (CERT/CC) and Vulnrichment (CISA): how vulnerabilities get triaged

**What it is:** SSVC is a decision-tree method for deciding what to do about a vulnerability, built by the CERT Coordination Center at Carnegie Mellon's SEI. Vulnrichment is CISA's public repo of its SSVC answers (plus CWE, CVSS and a KEV marker) for CVE records. Together they now drive U.S. federal patch deadlines under BOD 26-04. [KNOWN: both READMEs, the BOD 26-04 page]
**Repos:** https://github.com/CERTCC/SSVC pinned at `bf3213bc0bd2bf3cf1329c9b48f72d7163a682b1` (2026-10-22); https://github.com/cisagov/vulnrichment pinned at `72945affda40b6095800d1996c2fc7182581335c` (2026-11-23).
**License:** Vulnrichment is CC0-1.0 (public domain). SSVC uses an MIT (SEI)-style license. [KNOWN]
**Level:** beginner to intermediate. **Mac fit:** native, pure data and Python. **Lanes:** cyber, software.

## Why it's special

It's the bridge from "a CVE exists" to "do something by Friday". And because the whole chain is public, you can rebuild the government's decision yourself. We did: see the [BOD 26-04 study](../studies/bod-26-04-ssvc/README.md).

## How it works (the mechanism)

- **Decision points** are small questions with fixed answers: Exploitation (none, poc, active), Automatable (yes, no), Technical Impact (partial, total), Mission and Well-being (low, medium, high), and in CISA's newer table, Publicly Exposed and In KEV. [KNOWN: SSVC data and source]
- **Decision tables** map every combination of answers to an outcome. They're stored as CSV in `data/csv/`, generated from Python models in `src/ssvc/` (built with pydantic). CISA's two tables are the older "Coordinator" tree (outcomes Track, Track*, Attend, Act) and the BOD 26-04 table (outcomes from "fix on system upgrade" to "3 days and forensic triage"). [KNOWN: data/csv/cisa/]
- **Vulnrichment** stores one JSON file per CVE, organized by year. CISA's answers sit in an "ADP" container in the record, with a timestamp, so you can see when CISA scored it. [KNOWN: CVE-2024-4947 record]

## What you learn

- Why "highest CVSS first" isn't how serious teams patch.
- How to make a decision rule auditable: small questions, written definitions, a table anyone can check.
- How to work with a 200,000-file public dataset without a database.

## Try it

1. Read the SSVC docs at https://certcc.github.io/SSVC/ and try the calculator linked from the repo README.
2. Run the [BOD 26-04 study script](../studies/bod-26-04-ssvc/analyze.py) and reproduce our numbers.
3. Look up the CISA SSVC block for the Cisco IOS CVEs you found in [Lab 10](../labs/10-kev-patch-priorities.md).

## Watch out

- Vulnrichment is about 2 GB as a shallow clone. Clone it outside this repo. [KNOWN: our clone]
- SSVC answers can lag the KEV catalog by days for brand-new entries. Use the KEV catalog for KEV status. [KNOWN: our study]

## Sources

- https://github.com/CERTCC/SSVC
- https://certcc.github.io/SSVC/
- https://github.com/cisagov/vulnrichment
- https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk
