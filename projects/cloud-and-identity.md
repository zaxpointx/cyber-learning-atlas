# Cloud and identity

Securing cloud tenants and identity setups.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [ScubaGear and the SCuBA baselines: Microsoft 365 security written as policy code](#scubagear-and-the-scuba-baselines-microsoft-365-security-written-as-policy-code) | intermediate | free | CISA's tool that checks Microsoft 365 settings against federal baselines using Rego policy code; mandated for agencies. |

### ScubaGear and the SCuBA baselines: Microsoft 365 security written as policy code

`proj-cisa-scubagear` | **Who:** CISA | **Level:** intermediate | **Cost:** free | **License:** CC0-1.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** cloud-security, policy-as-code, microsoft-365, compliance | **Most students don't know this one**

- **What it is:** A CISA tool that reads a Microsoft 365 tenant's settings through PowerShell, then uses Open Policy Agent and Rego policies to compare them against CISA's secure configuration baselines, producing HTML, JSON and CSV reports [KNOWN]. Federal civilian agencies were ordered by Binding Operational Directive 25-01 to deploy SCuBA tools and adopt the mandatory 'shall' settings [KNOWN].
- **What makes it unusual:** It turns a written security standard into executable policy code [KNOWN], so 'are we compliant?' becomes a test that runs [INFERRED]. BOD 25-01 cites real compromises caused by misconfigured cloud security controls [KNOWN]. A sister tool, ScubaGoggles, does the same for Google Workspace [KNOWN].
- **What you learn:** You learn that most cloud breaches are settings, not exotic exploits, and you see policy-as-code with OPA, a skill used far beyond Microsoft [INFERRED]. Running it needs Windows PowerShell 5 and a tenant [KNOWN], but the baselines and Rego files are plain text you can read on any machine [INFERRED].
- **Start here:** Without any tenant, open the ScubaGear repo, read one baseline (for example Exchange Online), then find its matching Rego policy and trace how one 'shall' rule becomes a pass or fail check.
- **Activity:** 2.9k stars; last push 2026-12-18 (GitHub API for cisagov/ScubaGear, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/cisagov/ScubaGear>, <https://cisa.gov/news-events/directives/bod-25-01-implementing-secure-practices-cloud-services>, <https://cisa.gov/resources-tools/services/secure-cloud-business-applications-scuba-project>
