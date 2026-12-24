# Study: how CISA's public data sets federal patch deadlines (BOD 26-04)

**Question:** in June 2026 CISA replaced the old KEV patch rule with a new directive, BOD 26-04. It sets patch deadlines from four yes/no style answers, and CISA publishes three of them for every CVE. Can you rebuild the deadline for any CVE yourself, from public data, and which of the four answers matters most?

**Answer in one line:** yes. Every one of the 1,792 KEV vulnerabilities has the public values needed, the open-source table from CERT/CC matches CISA's official table on all 16 rows, and the one answer CISA *doesn't publish* (is the machine reachable from the internet?) matters a lot: for KEV bugs, a yes shifts 1,057 of 1,792 to a faster timeline. [KNOWN: our run, numbers below] Being in KEV matters even more: flip that answer and the deadline changes in all 8 matching row pairs of the table, against 6 of 8 for exposure. [KNOWN: counted from CISA's Table 1]

**Why this is worth your time:** this is how the U.S. government actually decides what to patch first, and every piece is public. It turns [Lab 10](../../labs/10-kev-patch-priorities.md) from "KEV first, then EPSS" into the real federal decision model.

> Independent study. Not affiliated with CISA, CERT/CC or any agency. Public data only. Run on 2026-11-24.

## Background in plain words

Think of a hospital triage nurse. They don't treat patients in the order they arrive; they ask a few fast questions (breathing? bleeding?) and sort. BOD 26-04 does the same for vulnerabilities with four questions:

| Question | Who answers it | Where the answer lives |
|---|---|---|
| Is the vulnerable machine **publicly exposed** (reachable from the internet)? | The agency (you); CISA's Cyber Hygiene scans can help agencies | Your own asset inventory |
| Is the CVE **in the KEV catalog**? | CISA | [KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| Is it **automatable** (can an attacker run the whole attack by script, at scale)? | CISA | Vulnrichment SSVC block |
| **Technical impact**: does the attacker get partial or total control? | CISA | Vulnrichment SSVC block |

[KNOWN: https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk]

The answer is one of five timelines: fix on next system upgrade, 60 days, 14 days, 3 days, or 3 days plus a forensic check for compromise. BOD 26-04 was issued June 10, 2026 and "supersedes and hereby revokes" BOD 19-02 and BOD 22-01, the directive that created KEV in 2021. [KNOWN: same page]

The four questions come from **SSVC** (Stakeholder-Specific Vulnerability Categorization), a decision method that Carnegie Mellon's Software Engineering Institute (home of the CERT Coordination Center, CERT/CC) created with CISA in 2019. [KNOWN: [CISA's SSVC page](https://www.cisa.gov/resources-tools/resources/stakeholder-specific-vulnerability-categorization-ssvc)] CERT/CC publishes a Python package and machine-readable decision tables, including one for BOD 26-04. [KNOWN: https://github.com/CERTCC/SSVC] CISA publishes its SSVC answers for each CVE through **Vulnrichment**, its role as an Authorized Data Publisher (ADP) in the CVE program. [KNOWN: https://github.com/cisagov/vulnrichment]

## What we pinned

| Input | Version |
|---|---|
| [cisagov/vulnrichment](https://github.com/cisagov/vulnrichment) | commit `72945affda40b6095800d1996c2fc7182581335c` (2026-11-23), 226,730 CVE files |
| [cisagov/kev-data](https://github.com/cisagov/kev-data) | commit `6192ecdda713e91373a589a5d0e71d9e6b31d872`, catalog version 2026.11.23, 1,792 entries |
| [CERTCC/SSVC](https://github.com/CERTCC/SSVC) | commit `bf3213bc0bd2bf3cf1329c9b48f72d7163a682b1` (2026-10-22), file `data/csv/cisa/cisa_bod_26_04_1_0_0.csv` |
| CISA BOD 26-04 Table 1 | image on the directive page, transcribed by hand into [analyze.py](analyze.py) |

Environment: macOS on Apple Silicon, Python 3.11, standard library only. The script reads JSON and CSV; it runs nothing from the downloaded data.

## Predictions (written before the run)

1. CERT/CC's table matches CISA's Table 1 on all 16 rows.
2. Only 25 to 40 percent of KEV CVEs have CISA SSVC values, because Vulnrichment started in 2024 and KEV includes CVEs back to 2002.
3. More than 30 percent of KEV CVEs that have SSVC values will say exploitation is something other than "active", because the score is a snapshot from when it was first made.
4. Saying "publicly exposed: yes" moves most KEV CVEs from 14 days to 3 days.

## How to run it

```bash
mkdir -p ~/lab-data && cd ~/lab-data
git clone --depth 1 https://github.com/cisagov/vulnrichment.git   # about 2 GB
git clone --depth 1 https://github.com/cisagov/kev-data.git
git clone --depth 1 https://github.com/CERTCC/SSVC.git
cd /path/to/cyber-learning-atlas/studies/bod-26-04-ssvc
python3 -I analyze.py --vulnrichment ~/lab-data/vulnrichment \
  --kev ~/lab-data/kev-data/known_exploited_vulnerabilities.json \
  --ssvc ~/lab-data/SSVC --out results.json
```

It takes about 30 seconds on a Mac mini. Our raw output is in [results.json](results.json).

## Results

**1. The open-source table matches the directive.** 16 of 16 rows match. The only difference is wording: CERT/CC says "3 days & forensic investigation", CISA's table says "3 days & forensic triage". Prediction 1 held. [KNOWN: our run]

**2. Coverage is complete, not partial.** All 1,792 KEV CVEs have a CISA SSVC block with Automatable and Technical Impact, including the 2002 to 2023 ones. Across the whole Vulnrichment repo, 226,166 of 226,730 CVE records carry CISA SSVC values (99.8 percent). Prediction 2 was wrong: CISA has gone back and scored old CVEs. [KNOWN: our run] That matters because BOD 26-04 says CISA publishes these answers "for every CVE ID". [KNOWN: directive page]

**3. The exploitation snapshot almost always says "active".** 1,782 of 1,792 KEV CVEs (99.4 percent) say exploitation is "active". The other 10 are all 2026 CVEs, scored between 0 and 14 days before CISA added them to KEV and not yet re-scored (examples: CVE-2026-21643 scored "poc" on 2026-03-30, added to KEV 2026-04-13). Five recent KEV CVEs also lack the ADP "kev" marker. Prediction 3 was wrong: the lag exists but touches few CVEs. It can last, though: CVE-2026-21643 still said "poc" seven months after it joined KEV. [KNOWN: our run] This lag doesn't change BOD 26-04 deadlines, because the directive asks "is it in KEV?" (the catalog), not the SSVC exploitation value. [INFERRED from the table's inputs]

**4. Exposure is a big lever.** For the 1,792 KEV CVEs:

| If the machine is... | 3 days + forensic triage | 3 days | 14 days |
|---|---|---|---|
| not publicly exposed | 588 | 0 | 1,204 |
| publicly exposed | 1,500 | 145 | 147 |

So 1,057 KEV CVEs (59 percent) get a faster deadline just because the machine faces the internet, and 912 of those jump straight from 14 days to 3 days plus a compromise check. Prediction 4 held. [KNOWN: our run]

Across all 226,166 scored CVEs (KEV and not), "not exposed" sends 173,188 (77 percent) to "fix on system upgrade", while "exposed" sends 17,113 non-KEV CVEs to a 3-day deadline (17,258 in the 3-day bucket minus the 145 KEV ones). [KNOWN: our run]

## What this teaches

- **Patching is triage, not a to-do list.** On machines that aren't exposed, a federal agency can leave most CVEs until the next major upgrade, and it has to sprint on a small set. The sorting rule is public and fits in a 16-row table.
- **Asset inventory is the hard part.** You know best what faces the internet. [INFERRED] CISA publishes three of the four answers for everyone. In the directive's own example, pulling a machine off the internet is a valid way to buy time. [KNOWN: directive page]
- **Public data has a freshness edge.** Some KEV additions carry a stale exploitation value for days, and a few for months. If you build tools on this data, use the KEV catalog for KEV status. [INFERRED]
- **"Total control" plus KEV means assume breach.** The forensic step exists because an exploited total-control bug may already have been used on you. [INFERRED from the table]

## Limits

- Table 1 is published as an image. We transcribed it by hand and cross-checked against CERT/CC's CSV; a typo in both would go unnoticed. [INFERRED] A second reader compared the image with the script on 2026-12-22 and found all 16 rows the same, and a rerun on the pinned data gave the same numbers. [KNOWN: our recheck]
- We compared dates, not times, so "scored on or after KEV listing" includes same-day cases.
- BOD 26-04 binds federal civilian agencies only. Using it for your home lab is our suggestion, not a requirement. [KNOWN: scope section of the directive]
- We did not test the CISA Implementation Guidance's forensic triage steps.

## Practice

1. Run the script yourself, then pick five CVEs from `scripts/kev_lookup.py --vendor cisco --product ios` and look up their SSVC blocks in your Vulnrichment clone (`grep -l` the CVE ID, then read the `CISA-ADP` container).
2. Redo your Lab 10 patch plan using BOD 26-04 timelines. Your Parrot VM is "not exposed"; pretend your router's WAN side is "exposed". What changes?
3. Read the SSVC docs at https://certcc.github.io/SSVC/ and explain to your agent why "automatable" matters more than CVSS's attack complexity.
4. Stretch: write a small `ssvc_lookup.py` that prints the BOD 26-04 timeline for one CVE ID. Add it to `scripts/` with a test.

## Sources

- https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk
- https://www.cisa.gov/news-events/directives (lists BOD 26-04 and its implementation guidance)
- https://github.com/cisagov/vulnrichment
- https://github.com/cisagov/kev-data
- https://github.com/CERTCC/SSVC and https://certcc.github.io/SSVC/
- https://www.cisa.gov/resources-tools/resources/stakeholder-specific-vulnerability-categorization-ssvc
