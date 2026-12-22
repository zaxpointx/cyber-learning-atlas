# Famous hacks as case studies

Six incidents that changed how defenders work, told from the defender's side: what happened, how it worked in plain terms, how someone noticed, and what changed afterward. Each one ends with a tie-in to the CompTIA Security+ SY0-701 objectives, so you can use these as memory hooks while studying.

Ground rules for this guide:

- Every factual claim links to the source it came from. Government reports, court records, testimony, CVE records and vendor postmortems come first. Where a claim rests on a think tank, a researcher's compiled timeline or trade press, the text says so.
- Each case has three clearly marked layers: **Facts** (what the sources say), **Interpretation** (my read, which you can disagree with), and **Unknowns** (what the public record does not settle).
- Defensive framing only. There is no exploit code here and no step-by-step attack recipe. The mechanism sections explain ideas at the level you need to defend against them.
- Research date: 2026-12-19. Anything that can change (exam versions, rulemaking status, court cases) is dated.

## Contents

1. [Why these six](#why-these-six)
2. [Quick comparison](#quick-comparison)
3. [Stuxnet (2009 to 2010)](#1-stuxnet-2009-to-2010)
4. [NotPetya (2017)](#2-notpetya-2017)
5. [SolarWinds SUNBURST (2019 to 2020)](#3-solarwinds-sunburst-2019-to-2020)
6. [Colonial Pipeline (2021)](#4-colonial-pipeline-2021)
7. [Log4Shell (2021)](#5-log4shell-2021)
8. [XZ Utils backdoor (2021 to 2024)](#6-xz-utils-backdoor-2021-to-2024)
9. [Patterns across all six](#patterns-across-all-six)
10. [Security+ SY0-701 map](#security-sy0-701-map)
11. [Study drills](#study-drills)
12. [Gaps in this guide](#gaps-in-this-guide)

Full source list: [sources.md](sources.md).

---

## Why these six

Each one teaches a different lesson that the field absorbed the hard way:

- **Stuxnet**: code can break physical machines, and an "air gap" is not a wall.
- **NotPetya**: a trusted software update can deliver a weapon, and "ransomware" can be a wiper in disguise.
- **SolarWinds**: an attacker inside a vendor's build system can sign malware with the vendor's real key.
- **Colonial Pipeline**: one old account without multifactor authentication can halt the pipeline that carries nearly half the East Coast's fuel, even though no compromise of the control systems was found.
- **Log4Shell**: one tiny library buried in thousands of products, and nobody has a list of where it is.
- **XZ Utils**: an attacker can spend years earning trust in an open source project, then ship a backdoor through the official release.

Read them in order. They build on each other: SolarWinds and XZ are both supply chain stories, but the second one shows the attack moving from a company's build server to a volunteer maintainer's inbox.

## Quick comparison

| Incident | Year public | Who (per official attribution) | Entry point | Main lesson |
|---|---|---|---|---|
| Stuxnet | 2010 | No government has officially claimed it | Removable drives and Windows zero-days, aimed at Siemens industrial software | Industrial control systems can be sabotaged while operators see normal readings |
| NotPetya | 2017 | Russian military (GRU Unit 74455), per a [2020 U.S. indictment](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and) | Backdoored update of Ukrainian tax software M.E.Doc | Patch SMBv1, limit credential reuse, treat vendor updates as a risk |
| SolarWinds | 2020 | Russia's SVR, per the [White House, April 2021](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/15/fact-sheet-imposing-costs-for-harmful-foreign-activities-by-the-russian-government/) | Malicious code inserted during the Orion build | Build systems are crown jewels; signed does not mean safe |
| Colonial Pipeline | 2021 | DarkSide ransomware group, per [Colonial's CEO](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf) and the [DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside) | Legacy VPN profile with a single password | MFA everywhere, IT/OT separation, incident response that works |
| Log4Shell | 2021 | A vulnerability, not a single actor | A logging feature that would fetch and run remote code | Asset inventory and SBOMs; vulnerabilities can be "endemic" |
| XZ Utils | 2024 | "Jia Tan," identity unknown | Years of social engineering, then a backdoored release tarball | Open source maintainers are part of your supply chain |

---

## 1. Stuxnet (2009 to 2010)

### The short version

Stuxnet was a Windows worm built to find one specific kind of industrial setup: Siemens control software driving a set of motor speed controllers. When it found that setup, it quietly changed how fast the motors spun, while hiding its changes from the engineers watching the screens. Symantec's analysis concluded its goal was to sabotage a facility "likely in Iran" by reprogramming its controllers ([Symantec W32.Stuxnet Dossier v1.4, Feb 2011](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)).

Think of it like a thief who sneaks into a factory, adjusts the dial on one specific machine, and tapes a photo of the normal dial over the gauge so nobody notices.

### Timeline (Facts)

All dates below come from the timeline in the [Symantec dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf) unless another link is given.

- **November 20, 2008**: a different piece of malware (a Trojan.Zlob variant) is seen using the Windows shortcut (LNK) flaw that Stuxnet would later use.
- **June 2009**: earliest Stuxnet sample seen. It does not yet use the LNK flaw and its drivers are not signed.
- **June 2009 to May 2010**: Symantec's infection data shows five organizations, all with a presence in Iran, were targeted in waves in June 2009, July 2009, March 2010, April 2010 and May 2010.
- **January 25, 2010**: a Stuxnet driver appears signed with a valid certificate belonging to Realtek Semiconductor.
- **March 2010**: first variant that exploits the LNK flaw (later patched as MS10-046).
- **June 17, 2010**: the antivirus company VirusBlokAda reports the malware (calling it RootkitTmphider) and its use of the shortcut-file flaw.
- **July 16, 2010**: Microsoft publishes Security Advisory 2286198 on the shortcut flaw. VeriSign revokes the Realtek certificate.
- **July 17, 2010**: ESET finds a new Stuxnet driver signed with a JMicron Technology certificate. VeriSign revokes it on July 22.
- **July 19, 2010**: Siemens says it is investigating reports of malware infecting its WinCC systems.
- **August 2, 2010**: Microsoft ships [MS10-046](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-046), rated Critical, fixing how Windows validates shortcut icon references.
- **2010**: the U.S. ICS-CERT (now part of CISA) publishes advisory [ICSA-10-272-01](https://www.cisa.gov/news-events/ics-advisories/icsa-10-272-01), saying Stuxnet targets Siemens SIMATIC WinCC and STEP 7 and uses four zero-day exploits.
- **As of September 29, 2010**: about 100,000 infected hosts, roughly 60% of them in Iran, based on Symantec's monitoring of the malware's command servers.
- **December 22, 2010**: the Institute for Science and International Security (a think tank) publishes an analysis suggesting Stuxnet could explain Iran's replacement of about 1,000 centrifuges at Natanz ([ISIS report](https://www.isis-online.org/isis-reports/detail/did-stuxnet-take-out-1000-centrifuges-at-the-natanz-enrichment-plant)).

### How it worked, in plain terms (Facts)

Industrial plants are run by PLCs (programmable logic controllers), small rugged computers that open valves and spin motors. Engineers program PLCs from ordinary Windows laptops, which are often never connected to the internet ([Symantec dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)). Stuxnet had to cross that gap in three stages.

**Stage 1: get onto Windows machines and spread.** Per the [dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf) and [CISA's advisory](https://www.cisa.gov/news-events/ics-advisories/icsa-10-272-01), it used:

- USB drives, through a flaw where Windows would run code just by displaying a malicious shortcut's icon (MS10-046).
- A Windows Print Spooler flaw to spread across a local network (MS10-061).
- An older SMB flaw also used by the Conficker worm (MS08-067).
- Network shares, WinCC database servers (through a hardcoded database password), and Siemens STEP 7 project files, so that opening an infected project ran the worm.
- Two more unpatched Windows privilege escalation flaws. In total, four unpatched Microsoft vulnerabilities.
- A peer-to-peer update system so copies inside a closed network could update each other without the internet.

**Stage 2: hide.** It installed a Windows rootkit whose drivers were signed with stolen certificates from two real hardware companies, so Windows treated them as trustworthy ([dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)).

**Stage 3: check for the target, then sabotage.** Stuxnet fingerprinted the PLC setup before acting. It looked for specific Siemens PLC models connected to at least 33 frequency converter drives (devices that set motor speed) from one of two manufacturers, one of them Fararo Paya in Tehran ([dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)). The dossier says the attackers expected these drives to normally run between 807 Hz and 1,210 Hz. One attack sequence pushed the maximum frequency to 1,410 Hz, then down to 2 Hz, then back to 1,064 Hz, and repeated. During the attack sequences, it played previously recorded normal operating frequencies back to the WinCC monitoring software, so the monitoring systems believed the drives were running normally. It also hid its own code blocks on the PLC, which Symantec called the first PLC rootkit. (A second, more complex sabotage routine aimed at a different PLC model would have recorded 21 seconds of normal inputs and suppressed real output commands, but the dossier says that routine was unfinished and never deliberately executed.)

### How it was found (Facts)

A small antivirus company found it first. VirusBlokAda reported it on June 17, 2010, focused on the new shortcut-file spreading trick, not the industrial payload ([dossier timeline](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)). The industrial purpose was worked out over the following months by researchers who reverse engineered the code. Symantec reported on August 6, 2010 how it could inject and hide code on a PLC.

### What defenders changed afterward

**Facts:**

- Microsoft patched the shortcut flaw ([MS10-046](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-046)) and the print spooler flaw (MS10-061, per the [dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)).
- VeriSign revoked both stolen code-signing certificates within days of discovery ([dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf)).
- ICS-CERT told control system owners to follow its Stuxnet mitigation guidance, do an impact analysis and risk assessment before taking defensive measures, and follow defense-in-depth practices for control systems ([ICSA-10-272-01](https://www.cisa.gov/news-events/ics-advisories/icsa-10-272-01)).

**Interpretation:** Stuxnet's biggest legacy is mental, not technical. Before it, many people treated an air-gapped plant as safe. Stuxnet showed that USB drives, contractor laptops and project files are bridges across the gap. It also proved that code can cause physical damage, which is why industrial control security is now its own field. Note that CISA's own advice included "do a risk assessment before acting." In a plant, a rushed patch or reboot can itself be dangerous, which is a key difference from regular IT.

### Unknowns

- **Who built it.** No government has officially claimed it. The [dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf) guesses the effort may have taken about six months and five to ten core developers, but that estimate sits inside an attack scenario Symantec labels "only speculation." Attribution in this guide stays open.
- **What it actually broke.** The [ISIS analysis](https://www.isis-online.org/isis-reports/detail/did-stuxnet-take-out-1000-centrifuges-at-the-natanz-enrichment-plant) argues Stuxnet "could have" caused Iran to replace about 1,000 IR-1 centrifuges in late 2009 or early 2010, using IAEA inspection data and the fact that 1,064 Hz matches the IR-1's nominal frequency. The authors are careful: they say other explanations had not been ruled out and they could not confirm the plant used the drives Stuxnet targeted.
- **How the first infection got in.** Symantec's attack scenario (a contractor or insider carrying a removable drive) is explicitly labeled speculation in the [dossier](https://www.cs.umd.edu/class/fall2023/cmsc614/papers/stuxnet-dossier.pdf).

### Security+ SY0-701 tie-in

- **Domain 3.0 Security architecture**: architecture models include industrial control systems (ICS) ([CompTIA](https://www.comptia.org/en-us/certifications/security/v7/)). Stuxnet is the textbook example of why ICS needs its own controls.
- **Domain 2.0 Threats, vulnerabilities, and mitigations**: nation-state threat actors, file-based threat vectors (here, infected USB drives and project files), malware (worm plus rootkit), and mitigations like isolation and patching.
- **Domain 1.0 General security concepts**: cryptographic solutions and PKI. The stolen signing certificates show what happens when a trusted private key leaks, and why certificate revocation matters.
- **Exam hook**: if a question mentions "air-gapped," "USB," "PLC" or "SCADA," Stuxnet is the story to picture.

---

## 2. NotPetya (2017)

### The short version

On June 27, 2017, malware that looked like ransomware spread across Ukraine and then the world, encrypting hard drives. It was not really ransomware: even victims who paid could not get files back. It entered through a backdoored update of M.E.Doc, accounting software widely used in Ukraine, then spread inside networks using stolen passwords and a leaked Windows exploit ([CISA alert TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)). The White House later called it "the most destructive and costly cyber-attack in history" ([White House statement, Feb 15, 2018](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/)).

Picture a burglar who gets a job at the company that delivers your mail, slips a key copier into a routine package, and then uses copied keys to open every door in your building.

### Timeline (Facts)

- **March 14, 2017**: Microsoft releases security update MS17-010, patching the SMBv1 flaws later abused as EternalBlue and EternalRomance ([CISA TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)).
- **As far back as April 14, 2017**: attackers have a backdoor in M.E.Doc's development environment ([CISA TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)). Cisco Talos, citing ESET, lists backdoored M.E.Doc updates on April 14, May 15 and June 22, 2017 ([Talos](https://blog.talosintelligence.com/the-medoc-connection/)).
- **June 27, 2017**: NotPetya is pushed out. Talos logs show the active infection phase ran from about 09:11 to 12:31 UTC that day, and Ukrainian Cyber Police confirmed more than 2,000 affected companies in Ukraine alone ([Talos](https://blog.talosintelligence.com/the-medoc-connection/)).
- **July 1, 2017**: US-CERT (now CISA) publishes alert TA17-181A ([CISA](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)).
- **February 15, 2018**: the White House attributes NotPetya to the Russian military ([statement](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/)).
- **October 15, 2020**: a federal grand jury in Pittsburgh indicts six officers of GRU Unit 74455 (tracked by researchers as "Sandworm"), with NotPetya among the charged attacks. DOJ announces it October 19, 2020 ([DOJ](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and)).
- **May 2023**: a New Jersey appeals court rules that a "hostile/warlike action" exclusion in Merck's property insurance does not cover NotPetya, upholding a January 2022 trial ruling. Merck said it suffered about $1.4 billion in losses ([Insurance Journal, May 2, 2023](https://www.insurancejournal.com/news/east/2023/05/02/718771.htm), trade press reporting on the decision).

### How it worked, in plain terms (Facts)

**Getting in.** The attackers stole an M.E.Doc administrator's credentials, got root access on the update server, and redirected update traffic to a server they controlled ([Talos](https://blog.talosintelligence.com/the-medoc-connection/)). The backdoored update code could collect information and run commands on every customer machine that installed it. On June 27 they used it to launch NotPetya.

**Spreading.** Once on one machine, NotPetya moved sideways ([CISA TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)):

- Its first and usually most effective method was a modified Mimikatz tool that pulled Windows credentials out of memory. It then used those real credentials with normal admin tools (PsExec and WMIC) to log into other machines.
- Its backup method was EternalBlue and EternalRomance, exploits for the SMBv1 file sharing protocol, against machines missing MS17-010.

The first method is the scary one: it worked even on fully patched machines, because it used legitimate passwords and legitimate tools.

**Destroying.** It encrypted files and, with admin rights, the master boot record, so the computer would not start. CISA found no relationship between the encryption key and the "victim ID" shown in the ransom note, meaning "it may not be possible for the attacker to decrypt the victim's files even if the ransom is paid." CISA concluded it "behaves more like destructive malware rather than ransomware." The email address for payment was also shut down by the provider ([CISA TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)). Talos assessed with high confidence that the attack was destructive, not financially motivated ([Talos](https://blog.talosintelligence.com/the-medoc-connection/)).

### How it was found (Facts)

NotPetya was loud. Unlike the other cases here, nobody had to hunt for it: screens across many countries and sectors displayed ransom notes the same day, and the NCCIC (part of DHS) was notified of events in multiple countries on June 27 ([CISA TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)). The detective work was figuring out the delivery path. Talos traced every installation back to the M.E.Doc update system using server logs and endpoint telemetry ([Talos](https://blog.talosintelligence.com/the-medoc-connection/)).

### Damage (Facts)

- DOJ says NotPetya caused nearly $1 billion in losses to just three victims named in the indictment: Heritage Valley Health System in Pennsylvania, FedEx subsidiary TNT Express, and a large U.S. pharmaceutical manufacturer ([DOJ](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and)).
- Heritage Valley lost access to mission-critical systems (cardiology, nuclear medicine, radiology, surgery) for about a week and administrative systems for almost a month ([DOJ](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and)).
- The White House described "billions of dollars in damage across Europe, Asia, and the Americas" ([statement](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/)).

### What defenders changed afterward

**Facts:**

- CISA's advice: do not pay (it would not work anyway), patch MS17-010, and treat systems with M.E.Doc installed as suspicious ([CISA TA17-181A](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)).
- Talos recommended isolating M.E.Doc and Ukraine-linked systems on separate network architecture, more monitoring and least-privilege access, and stronger supply chain security for vendors of all sizes ([Talos](https://blog.talosintelligence.com/the-medoc-connection/)).
- Governments shifted to public attribution and criminal charges against state officers ([White House](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/), [DOJ](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and)).
- The insurance world was forced to confront whether a state cyberattack counts as "war." The New Jersey courts said Merck's exclusion required traditional military action ([Insurance Journal](https://www.insurancejournal.com/news/east/2023/05/02/718771.htm)).

**Interpretation:** The lasting lesson is about credentials, not exploits. Patching MS17-010 only closed the second door. The first door was cached admin passwords that let one infected machine log into the next. That is why modern guidance pushes least privilege, separate admin accounts, and network segmentation. NotPetya also shows that "ransomware" in a headline tells you about the ransom note, not the attacker's goal.

### Unknowns

- **Total global cost.** The public record has large, rounded numbers ("billions" from the White House) but no single authoritative total.
- **Intent toward non-Ukrainian victims.** The White House called it part of an effort to destabilize Ukraine and "reckless and indiscriminate" ([statement](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/)). Whether the worldwide spread was intended or a side effect is not settled in the sources used here.
- **Trial outcome.** The indicted officers are charged, not convicted, and DOJ notes they are presumed innocent ([DOJ](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and)). None of the sources here report an arrest.

### Security+ SY0-701 tie-in

- **Domain 2.0 Threats, vulnerabilities, and mitigations**: supply chain threat vectors; malware attacks (worm, wiper, fake ransomware); password attacks (credential theft); mitigations of segmentation, access control and patching ([CompTIA](https://www.comptia.org/en-us/certifications/security/v7/)).
- **Domain 3.0 Security architecture**: resilience and recovery, especially backups. A wiper is a pure test of whether your backups work offline.
- **Domain 4.0 Security operations**: vulnerability management (MS17-010 was available three months before the attack) and identity and access management (privileged access tools).
- **Exam hook**: "malware that looks like ransomware but cannot be decrypted" is a wiper. "Spreads using legitimate admin tools" is living off the land.

---

## 3. SolarWinds SUNBURST (2019 to 2020)

### The short version

Attackers broke into SolarWinds, a company that makes IT monitoring software called Orion, and planted a tool on its build server. Every time the Orion product was compiled, that tool swapped one source file for a backdoored version, then swapped it back. The result was official, signed Orion updates carrying a backdoor. Thousands of organizations installed them. The attackers then picked a small number of high-value victims for deeper intrusion ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a), [CrowdStrike SUNSPOT analysis](https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/)). The U.S. government attributed it to Russia's Foreign Intelligence Service (SVR) ([White House](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/15/fact-sheet-imposing-costs-for-harmful-foreign-activities-by-the-russian-government/)).

Imagine a factory that bottles medicine. Someone sneaks a device onto the assembly line that adds poison to the mix only while the machine is running, and cleans itself up after. The bottles get the real safety seal, because the factory really did seal them.

### Timeline (Facts)

- **September 2019**: earliest suspicious activity SolarWinds found on its internal systems ([SolarWinds, Jan 11, 2021](https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst)).
- **October 2019**: a test run. SolarWinds says the October 2019 Orion release contained modifications meant to test whether the attackers could insert code into builds ([SolarWinds](https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst)). FireEye's CEO described it as "innocuous code" put into the build as a dry run ([Senate Intelligence hearing record](https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm)).
- **February 20, 2020**: SUNBURST starts being inserted into Orion builds ([SolarWinds](https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst)). The SUNSPOT build-injection tool was likely built that day, based on its timestamp ([CrowdStrike](https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/)).
- **March 2020**: compromises begin at least this early ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)). FireEye says trojanized updates were posted to SolarWinds' update site from March to May 2020 ([FireEye/Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)).
- **June 2020**: attackers remove SUNBURST from SolarWinds' environment, still undetected ([SolarWinds](https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst)).
- **Late November 2020**: FireEye notices an odd security alert (details below) ([FireEye CEO testimony](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)).
- **December 8, 2020**: FireEye publicly discloses it was breached by a highly sophisticated, likely state-sponsored actor ([FireEye CEO testimony](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)).
- **December 12, 2020**: FireEye tells SolarWinds its Orion platform was compromised ([FireEye CEO testimony](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)).
- **December 13, 2020**: FireEye publishes indicators and detections ([FireEye/Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)). CISA issues Emergency Directive 21-01 ordering federal agencies to disconnect or power down affected Orion products ([CISA ED 21-01](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise)).
- **December 14, 2020**: SolarWinds files a Form 8-K about the attack. Its stock falls about 25% over the next two days, per the SEC ([SEC](https://www.sec.gov/newsroom/press-releases/2023-227)).
- **December 17, 2020**: CISA publishes advisory AA20-352A ([CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)).
- **February 23, 2021**: Senate Intelligence Committee hearing with FireEye, Microsoft, SolarWinds and CrowdStrike leaders ([hearing record](https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm)).
- **April 15, 2021**: White House formally attributes the campaign to the SVR (also tracked as APT29 or Cozy Bear) "with high confidence" ([White House](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/15/fact-sheet-imposing-costs-for-harmful-foreign-activities-by-the-russian-government/)).
- **May 12, 2021**: Executive Order 14028 on improving the nation's cybersecurity (details below) ([White House](https://bidenwhitehouse.archives.gov/briefing-room/presidential-actions/2021/05/12/executive-order-on-improving-the-nations-cybersecurity/)).
- **October 30, 2023**: the SEC sues SolarWinds and its CISO, alleging they misled investors about security practices ([SEC](https://www.sec.gov/newsroom/press-releases/2023-227)).
- **November 20, 2025**: the SEC dismisses the case with prejudice "in the exercise of its discretion" ([SEC Litigation Release 26423](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26423)).

### How it worked, in plain terms (Facts)

**Inside the build.** SUNSPOT ran on a SolarWinds build server. It watched for the compiler process building Orion, swapped the file `InventoryManager.cs` for a backdoored copy just before compilation, and restored the original after the build finished. It checked file hashes first so it would only act on the exact file it expected, and it suppressed compiler warnings that might have revealed the change ([CrowdStrike](https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/)). The key point: the source code repository looked clean. Only the build output was poisoned.

**Signed and shipped.** The result was a malicious `SolarWinds.Orion.Core.BusinessLayer.dll` signed with SolarWinds' legitimate code-signing certificate ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)). Customers had every reason to trust it. CISA listed five affected Orion versions ([ED 21-01](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise)).

**Quiet on arrival.** Per FireEye ([Mandiant analysis](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)):

- It waited up to about two weeks before doing anything, which helps defeat automated sandboxes that only watch a file for minutes.
- It checked for security and forensic tools and backed off if it found them.
- Its network traffic was designed to look like Orion's real telemetry feature, the Orion Improvement Program.
- It called home by looking up subdomains of `avsvmcloud[.]com` that encoded information about the victim. The attackers' DNS answers decided which victims got a second stage and which were left alone ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)).

**Going deeper on chosen victims.** For selected targets, the attackers used a memory-only dropper (TEARDROP) to load Cobalt Strike, then preferred stolen legitimate credentials over malware ([Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)). CISA described a cloud identity technique: with high Active Directory privileges, the actor stole the SAML token-signing certificate and forged valid login tokens for services like hosted email ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)). In plain terms, they stole the stamp used to make hall passes, so every pass they printed looked real.

**Not only SolarWinds.** CISA noted other initial access methods in the same campaign, including password guessing and spraying, poorly secured admin credentials on remote access services, and a forged cookie that bypassed Duo MFA on Outlook Web App (reported by Volexity) ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)).

### How it was found (Facts)

This is the best detection story in the guide. FireEye's CEO testified that FireEye first identified the intrusion in late November 2020 while investigating "a peculiar alert" showing that an employee's account had registered a second phone to receive two-factor codes. The employee had not registered a new device. That told FireEye an outsider was in ([FireEye CEO prepared statement](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)).

After disclosing the breach on December 8, FireEye "exhausted virtually every investigative lead" on how the attackers got in, then decided to decompile and reverse engineer its entire SolarWinds platform, which is where it found the implant ([FireEye CEO prepared statement](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)). One senator noted at the hearing that if FireEye had not chased an anomalous event in its own network, the operation might have continued unchecked ([hearing record](https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm)).

FireEye also found a "kill switch" in SUNBURST and worked with GoDaddy and Microsoft to trigger it. That made SUNBURST much harder to use but did not remove intruders already inside ([FireEye CEO prepared statement](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)). CISA reported that as of December 15, 2020 the domain resolved to a Microsoft-blocklisted IP ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)).

### What defenders changed afterward

**Facts:**

- **Emergency containment.** ED 21-01 ordered federal agencies to immediately disconnect or power down affected Orion products and to keep hosts off the domain until CISA issued rebuild guidance. CISA has since closed the directive ([CISA ED 21-01](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise)).
- **Treat identity as compromised.** CISA said that if admin credential or SAML abuse is found, treat the entire identity trust store as compromised, reset the Kerberos KRBTGT password twice, and keep logs for at least 180 days in a central system ([CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)).
- **Sharing defenses.** FireEye published countermeasures (YARA, Snort, indicators) in a public GitHub repository ([Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)). The CEO asked Congress for a confidential, non-punitive breach reporting system modeled on aviation safety reporting ([FireEye CEO prepared statement](https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-os-kmandia-022321.pdf)).
- **Executive Order 14028 (May 12, 2021).** It does not name SolarWinds, but its Cyber Safety Review Board section refers to the activity that prompted a coordination group in December 2020 ([EO text](https://bidenwhitehouse.archives.gov/briefing-room/presidential-actions/2021/05/12/executive-order-on-improving-the-nations-cybersecurity/)). It directed:
  - federal moves toward zero trust architecture, plus MFA and encryption at rest and in transit (Sec. 3);
  - software supply chain security guidance and Software Bills of Materials (SBOMs) from vendors (Sec. 4);
  - a Cyber Safety Review Board (Sec. 5);
  - endpoint detection and response (EDR) across federal civilian agencies (Sec. 7);
  - logging requirements with cryptographically protected logs (Sec. 8).
- **Executive accountability, tested and dropped.** The SEC's case argued SolarWinds' public filings described only generic risks while internal presentations flagged serious weaknesses, including one saying the security state left the company in "a very vulnerable state for our critical assets" ([SEC](https://www.sec.gov/newsroom/press-releases/2023-227)). A July 2024 court ruling had already dismissed most of the case, including the internal accounting controls claim, leaving narrower claims about pre-incident statements on access controls and passwords ([Jones Day summary](https://www.jonesday.com/en/insights/2025/12/sec-dismisses-remaining-solarwinds-claims), a law firm, not an SEC document). The SEC then dismissed the rest in November 2025 ([SEC LR-26423](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26423)).

**Interpretation:** SolarWinds changed what "trusted software" means. Code signing proves who built a file, not that the build was clean. The modern push for isolated, monitored build systems and verifiable build provenance comes from this exact problem. The detection story also teaches something simple: FireEye caught a nation-state through a boring MFA enrollment alert that a human bothered to check. Device-enrollment alerts are noisy, since real employees get new phones all the time, and noisy alerts are exactly where a careful attacker hides.

### Unknowns

- **How many victims, exactly.** Numbers differ by source and by what is being counted. FireEye's CEO said "over 17,000" were compromised by the implant; Microsoft's president referred to distribution to 18,000 organizations; the government was "aware of about 100" for follow-on activity; Microsoft saw 60 customers with follow-on activity ([hearing record](https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm)). The White House said the compromise gave the SVR the ability to spy on or disrupt "more than 16,000 computer systems worldwide" ([White House](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/15/fact-sheet-imposing-costs-for-harmful-foreign-activities-by-the-russian-government/)). Read each number with its definition.
- **The dormancy period.** FireEye's analysis says 12 to 14 days ([Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)); the FireEye CEO's hearing testimony said it slept "for the first 11 days" ([hearing record](https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm)). The written technical analysis is more precise.
- **How the attackers first got into SolarWinds.** SolarWinds' January 2021 update gives a September 2019 start date but the sources used here do not settle the initial access method ([SolarWinds](https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst)).
- **What was taken.** The sources describe targeting and access, but a full public inventory of stolen data does not exist.
- **Scale of the attacker's effort.** Microsoft's president said Microsoft estimated "at least 1,000 very skilled, capable engineers" worked on the operation ([hearing record](https://www.govinfo.gov/content/pkg/CHRG-117shrg45485/html/CHRG-117shrg45485.htm)). That is Microsoft's estimate, not a confirmed count.

### Security+ SY0-701 tie-in

- **Domain 2.0 Threats, vulnerabilities, and mitigations**: supply chain threat vectors and supply chain vulnerabilities; nation-state actors with espionage motivation ([CompTIA](https://www.comptia.org/en-us/certifications/security/v7/)).
- **Domain 5.0 Security program management and oversight**: third-party risk (vendor assessment and monitoring) and security compliance (the SEC case is a real example of disclosure consequences being argued in court).
- **Domain 4.0 Security operations**: incident response (containment, threat hunting, forensics), identity and access management (MFA, privileged access), alerting and monitoring, and EDR.
- **Domain 1.0 General security concepts**: zero trust and PKI. The signing certificate and the SAML signing certificate are both "keys to trust" that the attacker turned around.
- **Exam hook**: "signed update from a trusted vendor contained malware" is a supply chain attack. "Forged SAML tokens after stealing the signing certificate" is an identity provider compromise.

---

## 4. Colonial Pipeline (2021)

### The short version

Colonial Pipeline moves gasoline, diesel and jet fuel from Gulf Coast refineries to New York Harbor and carries nearly half the fuel used on the East Coast. On May 7, 2021, an employee found a ransom note on an IT system just before 5:00 a.m. By 6:10 a.m. the company had shut down the entire 5,500-mile pipeline (the shutdown itself took about fifteen minutes) to keep the ransomware from reaching the systems that actually run the pipeline ([Colonial CEO testimony, June 8, 2021](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)). The way in was a single old VPN account protected only by a password ([House hearing record](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)).

The plant analogy: a burglar walks in through a side door the building forgot it had, locks up the front office, and the factory floor stops anyway because management can't see what's happening.

### Timeline (Facts)

- **April 29, 2021**: earliest evidence of compromise found by Mandiant. The attacker logged into a VPN appliance with a legacy VPN profile and an employee's username and password ([Mandiant CTO, House testimony](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)).
- **May 7, 2021, just before 5:00 a.m. EDT**: an employee finds the ransom note on an IT system. The Control Center issues a stop-work order. Shutdown starts around 5:55 a.m. and all 5,500 miles are confirmed shut down by 6:10 a.m. ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)).
- **May 7, 2021**: Colonial contacts the FBI that morning and briefs the FBI and CISA within hours ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)).
- **May 8, 2021**: Colonial pays a ransom of about 75 bitcoins to DarkSide ([DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)).
- **May 11, 2021**: CISA and the FBI publish a joint advisory on DarkSide ransomware ([CISA AA21-131A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a)).
- **May 12, 2021, evening**: Colonial begins returning all pipelines to service ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)).
- **May 26, 2021**: TSA issues Security Directive Pipeline-2021-01, effective May 28 ([Federal Register](https://www.govinfo.gov/content/pkg/FR-2021-09-24/html/2021-20738.htm)).
- **June 7, 2021**: DOJ announces it seized 63.7 bitcoins, then about $2.3 million, traced from the ransom payment ([DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)).
- **June 8 and 9, 2021**: Colonial's CEO testifies to the Senate Homeland Security committee and the House Homeland Security committee ([Senate testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf), [House record](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)).
- **July 19, 2021**: TSA issues a second directive, Pipeline-2021-02, requiring specific mitigations, a contingency and response plan, and an annual third-party architecture review ([Federal Register](https://www.govinfo.gov/content/pkg/FR-2021-09-24/html/2021-20738.htm)).
- **March 2022**: the Cyber Incident Reporting for Critical Infrastructure Act (CIRCIA) is signed into law ([CISA](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/cyber-incident-reporting-critical-infrastructure-act-2022-circia)).

### How it worked, in plain terms (Facts)

**The door.** A VPN lets employees reach the company network from outside. Colonial normally used an RSA token (a second factor) for remote access, but this legacy profile "did only have single-factor authentication," as Colonial's CEO told a senator ([HSGAC release](https://www.hsgac.senate.gov/media/reps/portman-presses-president-and-ceo-of-colonial-pipeline-on-gaps-in-cybersecurity-practices/)). Colonial's CEO said the profile "was not intended to be in use" ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)). With a valid username and password, the attacker walked in.

**The business model.** DarkSide was ransomware-as-a-service: developers rent the malware to "affiliates" who carry out attacks and share the proceeds. It used double extortion, encrypting data and also stealing it to threaten a leak ([CISA AA21-131A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a)).

**Why the pipeline stopped even though the attack hit IT.** Colonial's CEO testified that the company believed the attackers encrypted its IT systems. The shutdown was a choice to make sure the malware did not spread to the operational technology (OT) network that controls the pipeline, because at that moment Colonial did not know where the attack started or how far it reached ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)). At the House hearing, Colonial's CEO said that as the Mandiant investigation went on, "we see no indications of compromise in the OT system" ([House record](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)). That is the company's statement a month in, not a final forensic report.

### How it was found (Facts)

The attackers announced themselves. An employee found the ransom note just before 5:00 a.m. on May 7 ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)). The "how did they get in" answer came later from Mandiant's forensics, which traced activity back to April 29 ([House record](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)). That gap of about eight days between entry and detection is a key number.

### The response, including the hard calls (Facts)

- **Stop-work authority.** Colonial's CEO said everyone in the company, from the CEO to field operators, has stop-work authority if safety is at risk, and stood by the shutdown decision ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)).
- **Manual operations.** While the OT network was not visible, employees drove more than 29,000 miles inspecting the line and manually collected pipeline data ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)).
- **Paying.** Colonial's CEO reported deciding to pay "to have every tool available to us" to restart quickly, called it one of the toughest decisions of their life, and said the company followed regulatory guidance before paying ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)). CISA and the FBI do not encourage paying ransoms ([CISA AA21-131A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a)).
- **Getting money back.** Investigators followed transfers on the public Bitcoin ledger to an address for which the FBI had the private key, and seized 63.7 bitcoins under a warrant from a federal magistrate judge in Northern California ([DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)). The Deputy Attorney General credited Colonial for "quickly notifying the FBI" ([DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)).

### What defenders changed afterward

**Facts:**

- **Colonial itself** shut down the legacy VPN profile, added more layers of protection, and brought in outside OT and security specialists ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)).
- **TSA pipeline rules.** TSA used its emergency authority to issue binding security directives. Directive 2021-01 required pipeline operators to report cyber incidents to CISA within 12 hours, name a 24/7 cybersecurity coordinator, and do a self-assessment with a remediation plan. Directive 2021-02 added required mitigations, a response plan and annual third-party architecture reviews ([Federal Register](https://www.govinfo.gov/content/pkg/FR-2021-09-24/html/2021-20738.htm)). Later revisions changed the reporting window: Security Directive Pipeline-2021-01D (effective May 29, 2024, expiring May 29, 2025) requires reporting to CISA "as soon as practicable, but no later than 24 hours" after an incident is identified ([TSA SD Pipeline-2021-01D](https://www.tsa.gov/sites/default/files/sd-pipeline-2021-01d.pdf)). The current revision, Pipeline-2021-01G (effective January 16, 2026 through January 15, 2027), gives operators more time: "no later than 72 hours" ([TSA SD Pipeline-2021-01G](https://www.tsa.gov/sites/default/files/signed_security-directive-pipeline-2021-01g-and-transmittal-memo_508c.pdf), [TSA list](https://www.tsa.gov/sd-and-ea)).
- **CISA and FBI guidance** for critical infrastructure emphasized MFA for remote access to IT and OT, segmenting IT and OT with a DMZ, preparing and testing manual controls, and offline tested backups ([CISA AA21-131A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a)).
- **National incident reporting.** CIRCIA (March 2022) will require covered entities to report covered cyber incidents within 72 hours and ransom payments within 24 hours once the final rule takes effect. As of 2026-12-19, CISA says it is still working on the final rule, after a proposed rule in April 2024 and town halls in June 2026; reporting is voluntary until then ([CISA CIRCIA page](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/cyber-incident-reporting-critical-infrastructure-act-2022-circia)).
- **Following the money.** DOJ coordinated the seizure through its Ransomware and Digital Extortion Task Force ([DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)).

**Interpretation:** Colonial is the clearest case in this guide of a small, boring failure with a huge result. The attack itself was ordinary criminal ransomware. What made it historic was the target and the shutdown. Two lessons stand out. First, asset inventory includes accounts: an access path "not intended to be in use" is still an access path. Second, IT/OT dependency matters. If the business side (billing, scheduling, monitoring) goes down and you can't run the physical side without it, then IT ransomware becomes an OT outage even if OT was never touched. Colonial's shutdown was arguably the correct safety call made in the dark; better visibility would have made it a more informed call.

### Unknowns

- **How the password was obtained.** Colonial's CEO said the company was still trying to determine how the attackers got the credentials ([Colonial CEO testimony](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/Testimony-Blount-2021-06-08.pdf)). Mandiant's CTO said it was "a possibility" the employee reused the password on another site that had been breached, presented as a possibility, not a finding ([House record](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)).
- **Dates can look inconsistent.** The CEO's testimony puts the shutdown on the morning of May 7. The Federal Register notice says that "On May 8, 2021, the Colonial Pipeline Company announced" it had halted operations ([Federal Register](https://www.govinfo.gov/content/pkg/FR-2021-09-24/html/2021-20738.htm)). Those are the shutdown date and the announcement date, not a conflict, but secondary sources sometimes blur them.
- **Who the individuals were.** The sources used here identify the group (DarkSide) but no indicted individuals for this attack.
- **Where the rest of the ransom went.** DOJ recovered 63.7 of about 75 bitcoins ([DOJ](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)). The sources here do not account for the remainder.
- **The ransom in dollars.** DOJ gives the payment in bitcoin only. At the House hearing a member's question referred to "the $4.4 million ransom payment," and the CEO answered without disputing the figure ([House record](https://www.govinfo.gov/content/pkg/CHRG-117hhrg45085/html/CHRG-117hhrg45085.htm)). That is a figure from a question, not an official finding.

### Security+ SY0-701 tie-in

- **Domain 4.0 Security operations**: identity and access management (MFA), asset management (an unused account and VPN profile is an unmanaged asset), incident response (a real stop-work, contain, recover sequence) ([CompTIA](https://www.comptia.org/en-us/certifications/security/v7/)).
- **Domain 2.0 Threats, vulnerabilities, and mitigations**: organized crime actors with financial motivation, password attacks (credential reuse), segmentation as a mitigation.
- **Domain 3.0 Security architecture**: ICS and enterprise infrastructure (IT/OT boundary), resilience and recovery (manual operations as continuity of operations).
- **Domain 5.0 Security program management and oversight**: security compliance (TSA directives, CIRCIA reporting), risk management and business impact analysis.
- **Exam hook**: "legacy VPN, no MFA, valid stolen credentials" points to MFA as the control that would have stopped it. "Ransomware plus data theft threat" is double extortion.

---

## 5. Log4Shell (2021)

### The short version

Log4j is a free Java library that programs use to write log messages, like a diary of what the software did. A feature added in 2013 let Log4j look things up while writing a log line, including fetching data from a remote server through a Java system called JNDI. That meant if an attacker could get a specially formatted string into anything that got logged (a username, a chat message, a web header), the server might reach out to the attacker's server and load code from it ([CSRB report, July 2022](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf); [NVD CVE-2021-44228](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228)). It scored 10.0 out of 10, the highest severity possible.

Analogy: a receptionist who writes down everything visitors say, and who will also follow any instructions written in the visitor's name tag. Type "go fetch a package from my house and open it" as your name, and the receptionist does it.

### Timeline (Facts)

Mostly from the U.S. Cyber Safety Review Board's first report, published July 2022 ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).

- **2013**: the Log4j team accepts a community-submitted "JNDI Lookup plugin support" feature, through a standard process, before Log4j 2's general release in 2014.
- **November 24, 2021**: a security engineer from Alibaba Cloud's security team privately reports the flaw to the Apache Software Foundation (ASF), with a proof of concept. Apache credits Alibaba Cloud Security Team ([Apache Log4j security page](https://logging.apache.org/security.html)).
- **November 29 to December 6, 2021**: ASF reviews fix code, commits a fix December 5, and tags a release candidate December 6, without a public advisory yet.
- **December 1, 2021**: the earliest activity the CSRB identified, which one company assessed as consistent with testing of the Alibaba engineer's proof of concept. The Board found no evidence of other exploitation before public disclosure.
- **December 9, 2021**: the Alibaba engineer tells ASF the flaw is being discussed on WeChat, where a Chinese security company posted a redacted screenshot of a proof of concept. Public reports of exploitation follow on Twitter.
- **December 10, 2021**: ASF releases Log4j 2.15.0 and the CVE becomes public. NVD publishes CVE-2021-44228 with a CVSS score of 10.0, and CISA adds it to its Known Exploited Vulnerabilities (KEV) catalog the same day ([NVD](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228); [CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).
- **December 13, 2021**: per the PRC government, Alibaba notifies China's Ministry of Industry and Information Technology (MIIT).
- **December 14 to 28, 2021**: more Log4j flaws are found and fixed: CVE-2021-45046 (the first fix was incomplete in some configurations), CVE-2021-45105 (a denial-of-service), and CVE-2021-44832 (a riskier configuration path) ([Apache](https://logging.apache.org/security.html); dates per NVD entries cited in the [CSRB report](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).
- **December 17, 2021**: CISA issues Emergency Directive 22-02 for federal agencies ([CISA ED 22-02](https://www.cisa.gov/emergency-directive-22-02)).
- **April 8, 2022**: CISA closes ED 22-02 and folds the requirements into Binding Operational Directive 22-01 ([CISA](https://www.cisa.gov/emergency-directive-22-02)).
- **July 2022**: the CSRB publishes its review.

### How it worked, in plain terms (Facts)

Per [NVD](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228) and [Apache](https://logging.apache.org/security.html):

- Log4j versions 2.0-beta9 through 2.15.0 (excluding certain security releases) supported "message lookup substitution": special tokens inside a log message got replaced with looked-up values.
- One kind of lookup used JNDI, which can reach out to directory services like LDAP on other machines.
- Log4j did not protect against attacker-controlled LDAP and other JNDI endpoints. An attacker who could control any logged text could make the application load and run code from a server the attacker controlled.
- Only the `log4j-core` part was affected. Version 2.15.0 disabled the behavior by default and 2.16.0 removed the message lookup feature.

The CSRB explained why it scored so high: exploitation required low complexity, no privileges and no user interaction ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). It cites SANS describing exploitation as "unbelievably simple."

### How it was found (Facts)

A researcher found it and reported it privately, the way coordinated disclosure is supposed to work ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). The problem was what came next: a Chinese security company, BoundaryX, posted about it on WeChat before the official fix was out, starting a race. The Board could not confirm where BoundaryX learned of it, though it called discovery from the public release candidate a reasonable hypothesis. Five days after disclosure, Cloudflare observed 400 exploitation attempts per second, and defenders struggled to tell researchers' scans from attackers' ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).

### What made response so hard (Facts)

The CSRB's central finding is about inventory. There was no "customer list" for Log4j, or even a list of where it was embedded, so organizations scrambled to discover where they used it ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). Other problems the Board named:

- Rapid follow-on vulnerabilities caused confusion and "patching fatigue."
- It was hard to find authoritative guidance.
- Upgrading was itself a risk decision, trading possible disruption against speed.
- One federal cabinet department reported spending 33,000 hours on Log4j response.
- Defender burnout may have long-term effects on the cybersecurity workforce.

Organizations that responded best "understood their use of Log4j and had technical resources and mature processes to manage assets, assess risk, and mobilize" ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).

### What defenders changed afterward

**Facts:**

- **Federal deadlines.** ED 22-02 required agencies by December 23, 2021 to find every internet-facing solution stack, check for vulnerable Log4j, patch or mitigate or remove, and assume compromise and hunt on affected stacks. Reporting was due December 28 ([CISA ED 22-02](https://www.cisa.gov/emergency-directive-22-02)).
- **KEV catalog as a priority list.** BOD 22-01 (November 3, 2021) had just created CISA's KEV catalog ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)), and CVE-2021-44228 was added to it December 10, 2021 ([NVD](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228)), which put federal agencies under a remediation requirement.
- **Regulator pressure.** The FTC posted that it would use its full legal authority against companies that failed to take reasonable steps to protect consumer data from Log4j exposure, which the Board says drove significant mitigation activity ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).
- **19 recommendations** in four groups: address ongoing Log4j risk; drive basic hygiene (identify vulnerable systems, maintain accurate asset and application inventories, documented vulnerability response and disclosure programs, secure software practices); build a better software ecosystem (training developers, improving SBOM tooling, investing in open source security); and long-term investments such as exploring a software transparency baseline for federal vendors ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).

**Interpretation:** Log4Shell is the argument for SBOMs in one sentence: you cannot patch what you don't know you have. The CSRB's most important line may be that Log4j is an "endemic vulnerability" that will remain in systems "perhaps a decade or longer" ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). It also shows that "everyone did the right thing" is not enough: Apache had a real process, the researcher disclosed responsibly, and organizations still struggled. The bottleneck was the defenders' own visibility.

### Unknowns

- **How much damage it actually caused.** The CSRB said exploitation occurred at lower levels than many experts predicted, but stressed that "no authoritative source exists to understand exploitation trends," much reporting is voluntary, and many organizations do not collect the data ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). At the time of writing, the Board knew of no significant Log4j-based attacks on critical infrastructure.
- **Vulnerable instances still out there.** The Board's "decade or longer" estimate means the answer is still changing as of 2026-12-19. I found no authoritative current count.
- **The PRC disclosure question.** The Board could not find an official explanation of reported sanctions against Alibaba and raised concerns that China's mandatory vulnerability reporting rules could give the government early access to unpatched flaws ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). This stays an open question in the sources used here.

### Security+ SY0-701 tie-in

- **Domain 4.0 Security operations**: vulnerability management (identify, analyze, remediate, validate, report), asset management (software inventory), alerting and monitoring ([CompTIA](https://www.comptia.org/en-us/certifications/security/v7/)).
- **Domain 2.0 Threats, vulnerabilities, and mitigations**: application and web-based vulnerabilities, supply chain vulnerabilities (a library deep in the dependency tree), application attacks (injection leading to remote code execution).
- **Domain 1.0 General security concepts**: change management. The upgrade itself was a risk decision with possible operational disruption.
- **Exam hook**: CVSS 10.0, no auth, network reachable, no user interaction. If a question mentions "JNDI," "LDAP lookup in a log message," or "a vulnerable library inside many products," that is Log4Shell. SBOM is the control that answers "where are we affected?"

---

## 6. XZ Utils backdoor (2021 to 2024)

### The short version

XZ Utils is a compression tool and library (liblzma) found in most Linux systems. A contributor called "Jia Tan" spent over two years becoming a trusted co-maintainer of the volunteer-run project, then in early 2024 shipped official releases that contained a hidden backdoor aimed at SSH, the service used to log into Linux servers remotely ([original disclosure, oss-security, March 29, 2024](https://www.openwall.com/lists/oss-security/2024/03/29/4); [project page, tukaani.org](https://tukaani.org/xz-backdoor/)). A software developer noticed SSH logins getting about half a second slower, dug in, and found it before it reached most stable Linux distributions.

Analogy: someone volunteers at a small-town library for two years, becomes trusted with the keys, and then quietly adds a hidden door to the new building plans. A visitor notices the front door takes slightly longer to open than it should.

### Timeline (Facts)

The long-con dates come from a timeline compiled by a well-known software engineer, which links to the original mailing list posts and commits ([research.swtch.com](https://research.swtch.com/xz-timeline)). This is a secondary compilation, so key moments are also cited to primary sources where I opened them.

- **October 29, 2021**: "Jia Tan" sends a first harmless patch to the xz-devel mailing list.
- **April to June 2022**: accounts named "Jigar Kumar" and "Dennis Ens" send repeated emails complaining about slow progress and pushing for a new maintainer.
- **June 8, 2022**: the original maintainer replies that their capacity is limited, that the project is an unpaid hobby, and that "perhaps he will have a bigger role in the future, we'll see" ([xz-devel archive](https://www.mail-archive.com/xz-devel@tukaani.org/msg00567.html)).
- **Late 2022 to March 2023**: Jia Tan gets commit access and is added to the project's GitHub organization. Jia Tan tags the first release under their name, 5.4.2, on March 18, 2023 ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **July 7, 2023**: Jia Tan disables a feature (ifunc) in the project's OSS-Fuzz builds. The timeline says this "may well be innocuous on its own" but also looks like groundwork for the later attack ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **February 23 to 24, 2024**: binary test files containing the hidden payload are committed, and version 5.6.0 is released with a malicious build script in the release tarball ([research.swtch.com](https://research.swtch.com/xz-timeline); [original disclosure](https://www.openwall.com/lists/oss-security/2024/03/29/4)).
- **February to March 2024**: 5.6.0 lands in Debian unstable; Jia Tan emails a Fedora developer about updating Fedora 40 ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **March 9, 2024**: version 5.6.1 is released with a changed version of the backdoor ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **March 25 to 28, 2024**: more requests to update distributions to 5.6.1, including a Debian bug filed by a "Hans Jansen" and an Ubuntu bug filed by Jia Tan ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **March 28, 2024**: the developer who found it privately notifies Debian and the distros security list ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **March 29, 2024**: the developer posts publicly to oss-security ([original disclosure](https://www.openwall.com/lists/oss-security/2024/03/29/4)). CVE-2024-3094 is published with a CVSS score of 10.0 ([NVD](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2024-3094)). CISA tells developers and users to downgrade to an uncompromised version such as 5.4.6 ([CISA alert](https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094)). Red Hat warns Fedora Rawhide and Fedora 40 users and says no version of RHEL is affected ([Red Hat](https://www.redhat.com/en/blog/urgent-security-alert-fedora-41-and-rawhide-users)).
- **March 30 to April 9, 2024**: the project email stops forwarding to Jia Tan; GitHub suspends both maintainers' accounts and disables the repositories; the original maintainer's account is reinstated April 2; repositories return April 9 ([tukaani.org](https://tukaani.org/xz-backdoor/)).
- **April 15, 2024**: OpenSSF and the OpenJS Foundation warn that a similar takeover attempt targeted a popular JavaScript project ([OpenSSF](https://openssf.org/blog/2024/04/15/open-source-security-openssf-and-openjs-foundations-issue-alert-for-social-engineering-takeovers-of-open-source-projects/)).
- **May 29, 2024**: clean XZ Utils releases and review notes are published ([tukaani.org](https://tukaani.org/xz-backdoor/)).

### How it worked, in plain terms (Facts)

The original disclosure post is the primary technical source ([oss-security](https://www.openwall.com/lists/oss-security/2024/03/29/4)), with NVD's summary ([CVE-2024-3094](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2024-3094)).

**Hidden in plain sight.** The payload was not in readable source code. It was hidden inside two files that looked like test data for the compression tests (fake "corrupt" and "good" compressed files). Test files are binary blobs that nobody reads line by line.

**Triggered only in the release tarball.** Open source projects publish both a git repository and "release tarballs," zip-like bundles that distributions often build from. The 5.6.0 and 5.6.1 tarballs contained one extra line in a build script that was not in the git repository. That line ran an obfuscated script at the end of the build's configure step, which pulled the payload out of the test files and wove it into liblzma. The original maintainer later noted that the trigger code was never in the git repository, so the malicious files there are harmless without it ([tukaani.org](https://tukaani.org/xz-backdoor/)).

**Picky about where it activated.** The script only modified the build on x86-64 Linux with glibc and GCC, during Debian or RPM package builds. That kept it out of many developers' local builds and made it harder to reproduce.

**How it reached SSH.** OpenSSH does not use liblzma directly. But Debian and some other distributions patch SSH to talk to systemd, and libsystemd depends on liblzma. So loading SSH loaded liblzma. At startup the backdoored code hooked into the function SSH uses to check RSA keys, so its own code ran during public key authentication, before the user is logged in. NVD summarizes the effect: the modified library "can be used by any software linked against this library, intercepting and modifying the data interaction with this library."

**Who was affected.** CISA and NVD name versions 5.6.0 and 5.6.1 ([CISA](https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094)). The original disclosure noted that most distributions had not shipped these versions yet, and where they had it was mostly in pre-release or development builds ([oss-security](https://www.openwall.com/lists/oss-security/2024/03/29/4)).

### How it was found (Facts)

This is the luckiest catch in the guide. The developer who found it, by their own account "not a security researcher," noticed odd symptoms on Debian unstable systems over several weeks: SSH logins used a lot of CPU, and the memory debugging tool valgrind reported errors ([oss-security](https://www.openwall.com/lists/oss-security/2024/03/29/4)). They measured a login attempt going from about 0.3 seconds to about 0.8 seconds, traced it to liblzma, and kept pulling the thread until they found the injected build step. They notified distributions privately on March 28 and posted publicly on March 29.

### What defenders changed afterward

**Facts:**

- **Immediate rollback.** CISA said downgrade to a clean version (such as 5.4.6), hunt for malicious activity, and report findings ([CISA](https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094)). Red Hat told Fedora Rawhide users to stop using it immediately ([Red Hat](https://www.redhat.com/en/blog/urgent-security-alert-fedora-41-and-rawhide-users)). Debian rolled back to 5.4.5-based code on March 28 ([research.swtch.com](https://research.swtch.com/xz-timeline)).
- **Project cleanup.** GitHub disabled the repositories, the project email stopped forwarding to Jia Tan, the original maintainer's account was reinstated, and they published review notes and clean releases on May 29, 2024 ([tukaani.org](https://tukaani.org/xz-backdoor/)).
- **Social engineering warnings for maintainers.** OpenSSF and OpenJS published red flags: friendly but pushy outreach from unknown community members, requests for maintainer status from new people, endorsements from other unknown accounts that may be sock puppets, pull requests with binary blobs, deliberately obfuscated code, changes to normal build practices, and false urgency to skip review. They recommended MFA, signed commits, branch protection, a second reviewer even for maintainer changes, minimizing opaque binaries, periodically reviewing who has maintainer access, and more funding for maintainers ([OpenSSF](https://openssf.org/blog/2024/04/15/open-source-security-openssf-and-openjs-foundations-issue-alert-for-social-engineering-takeovers-of-open-source-projects/)).

**Interpretation:** XZ is SolarWinds without a company. In SolarWinds the attacker broke into a vendor's build server. Here the attacker became the vendor, one patient email at a time. The pressure campaign is the part to study: the "Jigar Kumar" style emails look like ordinary user frustration, and they landed on an overworked volunteer who had said publicly that they were struggling ([xz-devel](https://www.mail-archive.com/xz-devel@tukaani.org/msg00567.html)). The technical lesson is that what you build from (the tarball) should match what was reviewed (the git repository). The human lesson is that critical infrastructure often depends on a few unpaid volunteers, close to what the CSRB said about the "thinly-resourced, volunteer-based open source community" after Log4j ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)).

It was caught by accident, by someone curious about half a second. I think that should make you less confident, not more, about how many similar attempts were not caught.

### Unknowns

- **Who "Jia Tan" is.** The sources used here identify an account and its actions, not a person, group or government. Any attribution is speculation as far as this guide is concerned.
- **Whether "Jigar Kumar," "Dennis Ens" and "Hans Jansen" were the same actor.** OpenSSF warns about sock puppet endorsements as a pattern ([OpenSSF](https://openssf.org/blog/2024/04/15/open-source-security-openssf-and-openjs-foundations-issue-alert-for-social-engineering-takeovers-of-open-source-projects/)), but I found no official finding that these specific accounts were linked.
- **The backdoor's full capability.** The developer said they had not fully analyzed what the backdoor checks for ([oss-security](https://www.openwall.com/lists/oss-security/2024/03/29/4)). Deeper analyses exist from other researchers, but I did not open them for this guide, so I don't make claims about the payload's exact behavior beyond the original disclosure and NVD.
- **Whether it was ever used.** I found no official report of the backdoor being exploited against a real system.

### Security+ SY0-701 tie-in

- **Domain 2.0 Threats, vulnerabilities, and mitigations**: supply chain threat vectors, social engineering, insider threat (a trusted maintainer is effectively an insider) ([CompTIA](https://www.comptia.org/en-us/certifications/security/v7/)).
- **Domain 1.0 General security concepts**: change management and version control (the tarball did not match the repository), obfuscation (CompTIA files it under cryptographic solutions), hashing and digital signatures (signed releases only prove who signed them; Jia Tan signed these, per [tukaani.org](https://tukaani.org/xz-backdoor/)).
- **Domain 4.0 Security operations**: alerting and monitoring (a performance anomaly as a security signal), application security, and secure baselines.
- **Domain 5.0 Security program management and oversight**: third-party risk. Open source dependencies are third parties with no contract.
- **Exam hook**: "a long-trusted contributor introduced malicious code" mixes social engineering, insider threat and supply chain. "Code in the release differs from source control" is a supply chain integrity problem.

---

## Patterns across all six

These are my interpretations, built on the facts above.

**1. Trust is the attack surface.** Five of the six abused something the victim had good reason to trust: signed drivers (Stuxnet), a vendor update (NotPetya), a signed vendor build (SolarWinds), a real employee's credentials (Colonial), a long-standing maintainer (XZ). Log4Shell is the exception, and even there the trust was in a popular, well-run library.

**2. Supply chain keeps moving upstream.** NotPetya hit a vendor's update server. SolarWinds hit a vendor's build server. XZ hit the people who write the code. Log4Shell showed that even with no attacker in the supply chain, a single bug in a shared component lands everywhere at once.

**3. Detection is usually a human noticing something small.** A strange MFA enrollment (SolarWinds). Half a second of extra login time (XZ). A shortcut-file trick a small AV company flagged (Stuxnet). The loud ones (NotPetya, Colonial) were "found" by the damage. None was found by a fancy tool alone.

**4. Inventory is the boring superpower.** The CSRB said the organizations that handled Log4j best understood where they used it ([CSRB](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)). Colonial's entry was an account "not intended to be in use." You can't defend what you can't list.

**5. Policy arrives after the crisis.** SolarWinds fed into EO 14028 and the Cyber Safety Review Board. Colonial produced TSA's emergency pipeline cyber directives, and CIRCIA passed the next spring. Log4Shell became the CSRB's first report. XZ produced community guidance rather than law. If you want to predict the next rule, look at the last big incident.

**6. Attribution and accountability are slow and partial.** NotPetya's indictment came three years later. SolarWinds' formal attribution came four months later; the SEC case against the company ran two years and was dropped. Stuxnet and Jia Tan remain officially unclaimed in the sources used here.

## Security+ SY0-701 map

CompTIA's summary page lists five domains with these weights: General security concepts 12%, Threats, vulnerabilities, and mitigations 22%, Security architecture 18%, Security operations 28%, Security program management and oversight 20% ([CompTIA Security+ V7](https://www.comptia.org/en-us/certifications/security/v7/)).

**Date check (as of 2026-12-19):** CompTIA lists V7 (SY0-701) as the "retiring version," with the English exam retiring June 11, 2027 and translated exams August 13, 2027, and names Security+ V8 as the recommended version ([CompTIA V7](https://www.comptia.org/en-us/certifications/security/v7/), [CompTIA Security+](https://www.comptia.org/en-us/certifications/security/)). If you are scheduling an exam, check whether V8's objectives fit you better. The incidents still map cleanly; only the objective labels may change.

The objective numbers below (for example 2.2) follow the order in which CompTIA lists topics on its summary page. I did not open the full objectives PDF, so treat the numbers as a convenience and the topic names as authoritative.

| Topic (CompTIA wording) | Stuxnet | NotPetya | SolarWinds | Colonial | Log4Shell | XZ |
|---|---|---|---|---|---|---|
| 1.2 Fundamental concepts (zero trust, AAA) | | | X | X | | |
| 1.3 Change management, version control | | | | | X | X |
| 1.4 Cryptographic solutions (PKI, signatures) | X | | X | | | X |
| 2.1 Threat actors and motivations | X nation-state | X nation-state | X nation-state, espionage | X organized crime, financial | | X unknown |
| 2.2 Threat vectors (supply chain, social engineering, file-based) | X file-based (USB drives) | X supply chain | X supply chain | X remote access | X vulnerable software | X supply chain, social engineering |
| 2.3 Vulnerabilities (application, supply chain, OS) | X OS zero-days | X OS (SMBv1) | X supply chain | | X application | X supply chain |
| 2.4 Malicious activity (malware, password attacks) | X worm, rootkit | X wiper, credential theft | X backdoor | X ransomware, password | X application attack | X backdoor |
| 2.5 Mitigations (segmentation, isolation, patching) | X | X | X | X | X | X |
| 3.1 Architecture models (ICS) | X | | | X | | |
| 3.4 Resilience and recovery (backups, continuity) | | X | | X | | |
| 4.2 Asset management | | | | X | X | |
| 4.3 Vulnerability management | X | X | | | X | |
| 4.4 Alerting and monitoring | | | X | | | X |
| 4.6 Identity and access management (MFA) | | X | X | X | | |
| 4.8 Incident response | | X | X | X | X | X |
| 5.3 Third-party risk | | X | X | | X | X |
| 5.4 Security compliance | | | X | X | X | |

## Study drills

Use these to turn the cases into exam muscle. Answer in one or two sentences, then check against the section.

1. Stuxnet used four Windows zero-days. Which single control from Domain 2.5 would have stopped the most of its spread on a truly isolated engineering laptop, and why is "patch it" harder in a plant than in an office?
2. NotPetya spread on fully patched machines. What did it use instead of exploits, and which IAM practice limits that?
3. Explain to a friend why a valid code signature on SolarWinds' update did not mean the update was safe.
4. FireEye caught a nation-state through an MFA enrollment alert. Write the alert rule you would want, in plain English.
5. Colonial's attack never touched OT, yet the pipeline stopped. What does a business impact analysis need to capture to avoid that?
6. A new critical CVE drops in a library. List, in order, the first four things the CSRB implies you need to already have.
7. Name three of the OpenSSF red flags in the XZ case and the code review practice that counters each.
8. For each case, which one Security+ domain would you file it under first? Defend your pick.

## Gaps in this guide

Things I could not source to the standard of this repo, or deliberately left out:

- **Stuxnet attribution and damage.** No official government claim was opened. The centrifuge link rests on a think tank analysis that itself hedges.
- **NotPetya costs.** I used DOJ's "nearly $1 billion to three victims" and the White House's "billions." I did not open company filings (for example Maersk or FedEx annual reports) for per-company numbers. The Merck figure and appeals ruling come from trade press because the court PDF copy I found was no longer available.
- **Colonial ransom in dollars.** DOJ gives about 75 bitcoins paid and 63.7 seized (about $2.3 million at seizure). The only dollar figure for the full ransom in the sources here is the $4.4 million a House member cited in a question, which is not an official finding.
- **TSA directive current version.** Resolved on 2026-12-22. The 24-hour window was in revision 01D (expired May 29, 2025). Revision 01G, in force through January 15, 2027, says 72 hours.
- **XZ payload internals.** Limited to what the original disclosure and NVD state. Detailed reverse engineering by other researchers was not opened.
- **The XZ long-con timeline** relies on one engineer's compiled timeline, which links to primary sources; I verified the June 2022 maintainer email directly but not every entry.
- **SolarWinds' initial access** and the reasoning behind the SEC's dismissal are not established by the sources here.
- **Security+ objective numbers** are inferred from the order on CompTIA's page; the full objectives PDF was not opened.
