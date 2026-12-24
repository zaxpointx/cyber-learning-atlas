# CISA President's Cup challenge archive

**What it is:** seven seasons (2019 to 2026) of challenges from the President's Cup, CISA's yearly cyber competition for federal employees and military members, plus 19 guided "Skilling Continuation Labs". Seasons 1 to 5, Season 6 round 1 and the labs are copyright Carnegie Mellon University. [KNOWN: repo README and LICENSE]
**Repo:** https://github.com/cisagov/prescup-challenges, pinned at `360b47abcbc88456862c38f6b73a53f96dc9b37a` (2026-07-16). 209 stars on 2026-11-24.
**License:** it changes by season, so check before you reuse anything. `LICENSE.md` gives MIT or MIT (SEI) terms for Seasons 1 to 5, Season 6 round 1 and the labs, and its Season 5 part also has a CC BY-NC 4.0 notice. The rest of Season 6 (`pc6/LICENSE.md`) and Season 7 (`pc7/LICENSE.md`) are CC0 for government-made parts and Apache-2.0 for most of the rest. [KNOWN]
**Level:** beginner to advanced. **Mac fit:** mixed; read the guides anywhere, but many challenges assume hosted VMs. **Lanes:** cyber, Linux, software.

## Why it's special

You can't enter the competition (it's for federal staff), but everything that could be released is here: challenge descriptions, files, and `solution/` folders with step-by-step guides (for example `pc2/demo/team-effort/solution/`). [KNOWN: repo tree] It's a free, professionally built practice set that maps to the NICE work roles federal hiring uses, and it rarely shows up on beginner resource lists. [INFERRED]

## How it works (how it's organized)

- `pc1` to `pc7`: one folder per season (Season 6 is split into `pc6-round1` and `pc6`), then tracks such as `individual` and `team`, then one folder per challenge, usually with the round in its name. The repo holds over 1,100 README files in total. [KNOWN: our tree count]
- `conversions/`: older challenges converted to a newer platform format.
- `skilling-continuation-labs/`: 19 guided labs. Topics include log management with Logging Made Easy, incident response with Velociraptor, intro to SCADA with Modbus and BACnet, living-off-the-land attacks, fast-flux DNS, weaponized SVG and archive files, Kubernetes pod security, secure programming in Rust, and an XZ Utils supply chain case study. [KNOWN: folder list]
- Each lab README lists learning objectives, expected time, and the NICE work roles and tasks it maps to. [KNOWN: xz-utils lab README]

## What you learn

Real competition-grade problems in forensics, network analysis, reverse engineering, web and crypto, with official solutions to check your thinking. [INFERRED] The skilling labs teach one topic at a time and take from 30 minutes to 2 hours each. [KNOWN: the time given in all 19 lab READMEs]

## Try it

1. Read the [XZ Utils lab](https://github.com/cisagov/prescup-challenges/tree/main/skilling-continuation-labs/xz-utils-a-case-study-of-supply-chain-trust) next to this repo's [xz-utils incident](../incidents/xz-utils-2024.md). Its hands-on parts assume CISA's hosted lab, so do the reading and SBOM parts, and skip anything that needs their VMs. [KNOWN: lab text references the hosted environment and a completion certificate]
2. Pick one `pc1` or `pc2` challenge in forensics or network analysis that ships its files in the repo. Solve it in your Parrot VM before opening the solution guide.
3. Write it up with [WRITEUP-TEMPLATE.md](../labs/WRITEUP-TEMPLATE.md), naming the NICE task it covers.

## Watch out

- Some challenges have large files hosted elsewhere; the README says so per challenge. [KNOWN: repo README]
- Challenge files can include deliberately vulnerable or malicious-looking samples. Open them only inside your isolated lab VM. See [labs/SAFETY.md](../labs/SAFETY.md).
- Two official pages disagree on who can use the online practice area at presidentscup.cisa.gov. The repo README names federal civilian employees and military personnel. [CISA's competition page](https://www.cisa.gov/topics/cybersecurity-best-practices/presidents-cup-cybersecurity-competition) says it is "Open to the public". [KNOWN: both pages, checked 2026-12-22] We couldn't open the practice area itself to settle it. [UNKNOWN]

## Sources

- https://github.com/cisagov/prescup-challenges
- https://www.cisa.gov/topics/cybersecurity-best-practices/presidents-cup-cybersecurity-competition
