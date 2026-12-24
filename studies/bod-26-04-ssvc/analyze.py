#!/usr/bin/env python3
"""Measure how CISA's public data feeds the BOD 26-04 remediation timelines.

Inputs (all public, pinned in README.md):
  --vulnrichment  local clone of github.com/cisagov/vulnrichment
  --kev           known_exploited_vulnerabilities.json from github.com/cisagov/kev-data
  --ssvc          local clone of github.com/CERTCC/SSVC

Questions:
  Q1  Does CERT/CC's machine-readable BOD 26-04 table match CISA's Table 1?
  Q2  How many KEV CVEs carry the CISA-ADP SSVC values the directive relies on?
  Q3  For KEV CVEs that have them, how often is the ADP "Exploitation" value
      something other than "active", and was it scored before or after KEV listing?
  Q4  How does the "publicly exposed" answer (the one value an agency supplies)
      change the timeline for KEV CVEs and for all CISA-scored CVEs?

Reads JSON and CSV only. Never executes anything from the inputs.
Usage: python3 -I analyze.py --vulnrichment DIR --kev FILE --ssvc DIR --out results.json
"""
import argparse
import csv
import json
import os
from collections import Counter
from pathlib import Path

# CISA BOD 26-04 Table 1, transcribed by hand from the image on
# https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk
# (exposed, in_kev, automatable, technical_impact) -> timeline
TABLE_1 = {
    ("yes", "yes", "yes", "total"): "3 days & forensic triage",
    ("yes", "yes", "yes", "partial"): "3 days",
    ("yes", "yes", "no", "total"): "3 days & forensic triage",
    ("yes", "yes", "no", "partial"): "14 days",
    ("yes", "no", "yes", "total"): "3 days",
    ("yes", "no", "yes", "partial"): "14 days",
    ("yes", "no", "no", "total"): "14 days",
    ("yes", "no", "no", "partial"): "60 days",
    ("no", "yes", "yes", "total"): "3 days & forensic triage",
    ("no", "yes", "yes", "partial"): "14 days",
    ("no", "yes", "no", "total"): "14 days",
    ("no", "yes", "no", "partial"): "14 days",
    ("no", "no", "yes", "total"): "60 days",
    ("no", "no", "yes", "partial"): "60 days",
    ("no", "no", "no", "total"): "fix on system upgrade",
    ("no", "no", "no", "partial"): "fix on system upgrade",
}


def norm(s):
    return s.strip().lower().replace("forensic investigation", "forensic triage")


def load_certcc_table(ssvc_dir):
    path = Path(ssvc_dir) / "data" / "csv" / "cisa" / "cisa_bod_26_04_1_0_0.csv"
    table = {}
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            key = (
                r["Publicly Exposed v1.0.0 (cisa)"].strip(),
                r["In KEV v1.0.0 (cisa)"].strip(),
                r["Automatable v2.0.0"].strip(),
                r["Technical Impact v1.0.0"].strip(),
            )
            table[key] = r["CISA BOD 26-04 Remediation Timelines v1.0.0 (cisa)"].strip()
    return table


def cisa_adp(record):
    """Return (ssvc_options_dict, ssvc_timestamp, has_kev_block) from the CISA-ADP container."""
    for adp in record.get("containers", {}).get("adp", []) or []:
        if adp.get("providerMetadata", {}).get("shortName") != "CISA-ADP":
            continue
        opts, ts, kev = None, None, False
        for m in adp.get("metrics", []) or []:
            other = m.get("other") or {}
            if other.get("type") == "ssvc":
                c = other.get("content", {})
                opts = {}
                for o in c.get("options", []):
                    opts.update({k.strip().lower(): str(v).strip().lower() for k, v in o.items()})
                ts = c.get("timestamp")
            elif other.get("type") == "kev":
                kev = True
        return opts, ts, kev
    return None, None, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vulnrichment", required=True)
    ap.add_argument("--kev", required=True)
    ap.add_argument("--ssvc", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    # Q1
    cert = load_certcc_table(a.ssvc)
    q1_mismatch = [
        {"key": k, "table1": TABLE_1[k], "certcc": cert.get(k)}
        for k in TABLE_1
        if norm(cert.get(k, "")) != norm(TABLE_1[k])
    ]
    wording = sorted({v for v in cert.values() if "forensic" in v})

    # KEV list
    kev_json = json.loads(Path(a.kev).read_text(encoding="utf-8"))
    kev = {v["cveID"]: v for v in kev_json["vulnerabilities"]}

    # Walk vulnrichment
    scored = {}
    files = 0
    for root, _dirs, names in os.walk(a.vulnrichment):
        if "/.git" in root:
            continue
        for n in names:
            if not (n.startswith("CVE-") and n.endswith(".json")):
                continue
            files += 1
            try:
                rec = json.loads(Path(root, n).read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                continue
            opts, ts, kev_block = cisa_adp(rec)
            if opts:
                scored[n[:-5]] = {"opts": opts, "ts": ts, "kev_block": kev_block}

    # Q2 coverage
    kev_ids = set(kev)
    kev_with = [c for c in kev_ids if c in scored and {"automatable", "technical impact"} <= set(scored[c]["opts"])]
    kev_by_year = Counter(c.split("-")[1] for c in kev_ids)
    kev_with_by_year = Counter(c.split("-")[1] for c in kev_with)
    kev_block_missing = sorted(c for c in kev_with if not scored[c]["kev_block"])

    # Q3 exploitation snapshot vs KEV listing
    q3 = Counter()
    q3_examples = []
    for c in kev_with:
        exp = scored[c]["opts"].get("exploitation", "missing")
        if exp == "active":
            q3["active"] += 1
            continue
        ts = (scored[c]["ts"] or "")[:10]
        added = kev[c]["dateAdded"]
        label = f"{exp}, scored before KEV listing" if ts and ts < added else f"{exp}, scored on/after KEV listing"
        q3[label] += 1
        q3_examples.append({"cve": c, "exploitation": exp, "ssvc_timestamp": ts, "kev_date_added": added})

    # Q4 timelines
    def timeline(exposed, in_kev, o):
        return TABLE_1.get((exposed, in_kev, o["automatable"], o["technical impact"]), "unmapped")

    kev_tl = {"exposed=no": Counter(), "exposed=yes": Counter()}
    for c in kev_with:
        o = scored[c]["opts"]
        kev_tl["exposed=no"][timeline("no", "yes", o)] += 1
        kev_tl["exposed=yes"][timeline("yes", "yes", o)] += 1
    flips = Counter(
        (timeline("no", "yes", scored[c]["opts"]), timeline("yes", "yes", scored[c]["opts"])) for c in kev_with
    )

    all_tl = {"exposed=no": Counter(), "exposed=yes": Counter()}
    usable = 0
    for c, s in scored.items():
        o = s["opts"]
        if not {"automatable", "technical impact"} <= set(o):
            continue
        usable += 1
        ink = "yes" if c in kev_ids else "no"
        all_tl["exposed=no"][timeline("no", ink, o)] += 1
        all_tl["exposed=yes"][timeline("yes", ink, o)] += 1

    out = {
        "inputs": {"vulnrichment_files": files, "cisa_adp_ssvc_records": len(scored), "kev_entries": len(kev_ids),
                   "kev_catalog_version": kev_json.get("catalogVersion"), "kev_date_released": kev_json.get("dateReleased")},
        "q1_table_match": {"rows_checked": len(TABLE_1), "mismatches": q1_mismatch, "certcc_forensic_wording": wording},
        "q2_kev_coverage": {"kev_with_adp_ssvc": len(kev_with), "kev_total": len(kev_ids),
                            "pct": round(100 * len(kev_with) / len(kev_ids), 1),
                            "by_cve_year": {y: [kev_with_by_year[y], kev_by_year[y]] for y in sorted(kev_by_year)},
                            "kev_with_ssvc_but_no_adp_kev_block": len(kev_block_missing),
                            "examples_missing_kev_block": kev_block_missing[:10]},
        "q3_exploitation_value_for_kev": dict(q3),
        "q3_examples": sorted(q3_examples, key=lambda e: e["cve"]),
        "q4_kev_timelines": {k: dict(v) for k, v in kev_tl.items()},
        "q4_kev_flip_pairs": {f"{a_} -> {b_}": n for (a_, b_), n in flips.most_common()},
        "q4_all_scored_timelines": {"usable_records": usable, **{k: dict(v) for k, v in all_tl.items()}},
    }
    Path(a.out).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
