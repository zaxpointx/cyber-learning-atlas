# Sources: Famous hacks as case studies

Every source cited in [README.md](README.md). All were opened and read for this guide. Date accessed for all: 2026-12-19, rechecked in a fact-check pass on 2026-12-20.

Source types: **Gov** = government agency, directive, advisory or statement. **Court/Testimony** = court filing, indictment, Congressional record. **CVE** = vulnerability record. **Vendor** = postmortem or analysis by the affected company or a security vendor. **Project** = the open source project's own channels. **Secondary** = think tank, compiled timeline, law firm or trade press, used only where no primary source was found.

Link check on 2026-12-20: all 43 URLs resolve. 39 returned HTTP 200 to a plain scripted request. Four (the two sec.gov pages, Cisco Talos and Jones Day) returned 403 to plain scripts, which is bot blocking, and loaded normally in a browser-based fetch. The two justice.gov pages return 200 but serve an empty shell to plain scripts; their full text loaded in a browser-based fetch.

## Cross-cutting

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| Security+ (V7) certification page and exam objectives summary (SY0-701) | CompTIA | Accessed 2026-12-19 | Exam body | https://www.comptia.org/en-us/certifications/security/v7/ |
| Security+ certification page (V8 named as recommended version) | CompTIA | Accessed 2026-12-19 | Exam body | https://www.comptia.org/en-us/certifications/security/ |
| Executive Order on Improving the Nation's Cybersecurity | The White House (archived) | May 12, 2021 | Gov | https://bidenwhitehouse.archives.gov/briefing-room/presidential-actions/2021/05/12/executive-order-on-improving-the-nations-cybersecurity/ |

## Stuxnet

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| W32.Stuxnet Dossier, Version 1.4 (Falliere, O Murchu, Chien) | Symantec (copy hosted on a University of Maryland course site) | February 2011 | Vendor | https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf |
| ICS Advisory ICSA-10-272-01: Primary Stuxnet Indicators | CISA (originally ICS-CERT) | 2010; last revised Sept 6, 2018 | Gov | https://www.cisa.gov/news-events/ics-advisories/icsa-10-272-01 |
| Microsoft Security Bulletin MS10-046: Vulnerability in Windows Shell Could Allow Remote Code Execution (2286198) | Microsoft | Aug 2, 2010 | Vendor | https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-046 |
| Did Stuxnet Take Out 1,000 Centrifuges at the Natanz Enrichment Plant? (Albright, Brannan, Walrond) | Institute for Science and International Security | Dec 22, 2010 | Secondary (think tank) | https://www.isis-online.org/isis-reports/detail/did-stuxnet-take-out-1000-centrifuges-at-the-natanz-enrichment-plant |

## NotPetya

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| Alert TA17-181A: Petya Ransomware | CISA (originally US-CERT/NCCIC) | July 1, 2017; revised Feb 15, 2018 | Gov | https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware |
| Statement from the Press Secretary (NotPetya attribution) | The White House (archived) | Feb 15, 2018 | Gov | https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/ |
| Six Russian GRU Officers Charged in Connection with Worldwide Deployment of Destructive Malware and Other Disruptive Actions in Cyberspace | U.S. Department of Justice | Oct 19, 2020 | Court/Testimony (indictment announcement) | https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and |
| The MeDoc Connection | Cisco Talos | July 5, 2017 | Vendor | https://blog.talosintelligence.com/the-medoc-connection/ |
| New Jersey Appeals Court Affirms War Exclusion Does Not Apply to Cyber Attack | Insurance Journal | May 2, 2023 | Secondary (trade press on a court ruling) | https://www.insurancejournal.com/news/east/2023/05/02/718771.htm |

## SolarWinds SUNBURST

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| Emergency Directive 21-01: Mitigate SolarWinds Orion Code Compromise | CISA | Dec 13, 2020 (updated through Apr 22, 2021; closed) | Gov | https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise |
| Advisory AA20-352A: Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations | CISA | Dec 17, 2020; revised Apr 15, 2021 | Gov | https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a |
| Fact Sheet: Imposing Costs for Harmful Foreign Activities by the Russian Government | The White House (archived) | Apr 15, 2021 | Gov | https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/15/fact-sheet-imposing-costs-for-harmful-foreign-activities-by-the-russian-government/ |
| Prepared statement of the FireEye CEO before the Senate Select Committee on Intelligence | U.S. Senate Select Committee on Intelligence | Feb 23, 2021 | Court/Testimony | https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf |
| Hearing on the Hack of U.S. Networks by a Foreign Adversary (S. Hrg. 117-79) | U.S. Government Publishing Office (govinfo) | Hearing Feb 23, 2021 | Court/Testimony | https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm |
| Highly Evasive Attacker Leverages SolarWinds Supply Chain to Compromise Multiple Global Victims With SUNBURST Backdoor | FireEye/Mandiant (Google Cloud blog) | Dec 13, 2020 | Vendor | https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor |
| New Findings From Our Investigation of SUNBURST (company CEO) | SolarWinds | Jan 11, 2021 | Vendor (victim company postmortem) | https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst |
| SUNSPOT: An Implant in the Build Process | CrowdStrike | Jan 11, 2021 | Vendor | https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/ |
| SEC Charges SolarWinds and Chief Information Security Officer with Fraud, Internal Control Failures (Press Release 2023-227) | U.S. Securities and Exchange Commission | Oct 30, 2023 | Gov | https://www.sec.gov/newsroom/press-releases/2023-227 |
| Litigation Release No. 26423: SolarWinds Corp. and its chief information security officer (title shortened) | U.S. Securities and Exchange Commission | Nov 20, 2025 | Gov | https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26423 |
| SEC Dismisses Remaining SolarWinds Claims | Jones Day | December 2025 | Secondary (law firm) | https://www.jonesday.com/en/insights/2025/12/sec-dismisses-remaining-solarwinds-claims |

## Colonial Pipeline

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| Testimony of the President and CEO, Colonial Pipeline Company | U.S. Senate Committee on Homeland Security and Governmental Affairs | June 8, 2021 | Court/Testimony | https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf |
| Senator Presses President and CEO of Colonial Pipeline on Gaps in Cybersecurity Practices | U.S. Senate HSGAC (Ranking Member release) | June 8, 2021 | Court/Testimony | https://www.hsgac.senate.gov/media/reps/portman-presses-president-and-ceo-of-colonial-pipeline-on-gaps-in-cybersecurity-practices/ |
| Cyber Threats in the Pipeline: Using Lessons from the Colonial Ransomware Attack to Defend Critical Infrastructure (House hearing record, incl. testimony from Mandiant) | U.S. Government Publishing Office (govinfo) | Hearing June 9, 2021 | Court/Testimony | https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm |
| Department of Justice Seizes $2.3 Million in Cryptocurrency Paid to the Ransomware Extortionists Darkside | U.S. Department of Justice | June 7, 2021 | Gov | https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside |
| Advisory AA21-131A: DarkSide Ransomware: Best Practices for Preventing Business Disruption from Ransomware Attacks | CISA and FBI | May 11, 2021; revised July 8, 2021 | Gov | https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a |
| Ratification of Security Directive (TSA Pipeline-2021-01 and 2021-02), 86 FR 52953 | Federal Register via govinfo | Sept 24, 2021 | Gov | https://www.govinfo.gov/content/pkg/FR-2021-09-24/html/2021-20738.htm |
| Security Directive Pipeline-2021-01D: Enhancing Pipeline Cybersecurity | Transportation Security Administration | Effective May 29, 2024; expiring May 29, 2025 | Gov | https://www.tsa.gov/sites/default/files/sd-pipeline-2021-01d.pdf |
| Security Directive Pipeline-2021-01G (current revision) | Transportation Security Administration | Effective January 16, 2026; expiring January 15, 2027 | Gov | https://www.tsa.gov/sites/default/files/signed_security-directive-pipeline-2021-01g-and-transmittal-memo_508c.pdf |
| Cyber Incident Reporting for Critical Infrastructure Act of 2022 (CIRCIA) | CISA | Accessed 2026-12-19 (page reflects status through June 2026 town halls) | Gov | https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/cyber-incident-reporting-critical-infrastructure-act-2022-circia |

## Log4Shell

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| Review of the December 2021 Log4j Event | Cyber Safety Review Board (DHS/CISA) | July 11, 2022 | Gov | https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf |
| CVE-2021-44228 (NVD API record) | NIST National Vulnerability Database | Published Dec 10, 2021 | CVE | https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228 |
| Apache Log4j Security Vulnerabilities | Apache Software Foundation, Logging Services | Accessed 2026-12-19 | Project | https://logging.apache.org/security.html |
| Emergency Directive 22-02: Mitigate Apache Log4j Vulnerability | CISA | Dec 17, 2021; closed Apr 8, 2022 | Gov | https://www.cisa.gov/emergency-directive-22-02 |

## XZ Utils backdoor

| Title | Publisher | Date of source | Type | URL |
|---|---|---|---|---|
| backdoor in upstream xz/liblzma leading to ssh server compromise (original disclosure) | oss-security mailing list (Openwall) | Mar 29, 2024 | Project (original disclosure) | https://www.openwall.com/lists/oss-security/2024/03/29/4 |
| CVE-2024-3094 (NVD API record) | NIST National Vulnerability Database | Published Mar 29, 2024 | CVE | https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2024-3094 |
| Reported Supply Chain Compromise Affecting XZ Utils Data Compression Library, CVE-2024-3094 | CISA | Mar 29, 2024 | Gov | https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094 |
| XZ Utils backdoor | Tukaani Project | Last updated Jan 17, 2025 | Project | https://tukaani.org/xz-backdoor/ |
| Re: [xz-devel] XZ for Java (maintainer reply) | xz-devel mailing list archive (mail-archive.com) | June 8, 2022 | Project | https://www.mail-archive.com/xz-devel@tukaani.org/msg00567.html |
| Urgent security alert for Fedora Linux 40 and Fedora Rawhide users (originally titled for Fedora 41, which the URL still shows) | Red Hat | Mar 29, 2024; updated Mar 30, 2024 | Vendor | https://www.redhat.com/en/blog/urgent-security-alert-fedora-41-and-rawhide-users |
| Open Source Security (OpenSSF) and OpenJS Foundations Issue Alert for Social Engineering Takeovers of Open Source Projects | OpenSSF | Apr 15, 2024 | Project/industry foundation | https://openssf.org/blog/2024/04/15/open-source-security-openssf-and-openjs-foundations-issue-alert-for-social-engineering-takeovers-of-open-source-projects/ |
| Timeline of the xz open source attack | research.swtch.com | 2024 | Secondary (compiled timeline linking primary posts and commits) | https://research.swtch.com/xz-timeline |

## Looked at but not cited

These came up in searches but were not opened or did not load, so the guide does not rely on them:

- DOJ Northern District of California version of the DarkSide seizure release (blocked; the Office of Public Affairs version above was read instead).
- Merck v. Ace American Insurance appellate opinion PDF copies (one link redirected to a law firm home page, the court URL tried returned 404).
- FBI statement on the Colonial Pipeline compromise (403).
