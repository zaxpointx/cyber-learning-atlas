# CISA President's Cup challenge archive

**What it is:** seven seasons (2019 to 2026) of challenges from the President's Cup, CISA's yearly cyber competition for federal employees and military members, plus 19 guided "Skilling Continuation Labs". The challenge content is copyright Carnegie Mellon University. [KNOWN: repo README and LICENSE]
**Repo:** https://github.com/cisagov/prescup-challenges, pinned at `360b47abcbc88456862c38f6b73a53f96dc9b37a` (2026-07-16). 209 stars on 2026-11-24.
**License:** MIT (SEI) terms per season in `LICENSE.md`, copyright Carnegie Mellon University. [KNOWN]
**Level:** beginner to advanced. **Mac fit:** mixed; read the guides anywhere, but many challenges assume hosted VMs. **Lanes:** cyber, Linux, software.

## Why it's special

You can't enter the competition (it's for federal staff), but everything that could be released is here: challenge descriptions, files, and `solution/` folders with step-by-step guides (for example `pc2/demo/team-effort/solution/`). [KNOWN: repo tree] It's a free, professionally built practice set that maps to the NICE work roles federal hiring uses, and it rarely shows up on beginner resource lists. [INFERRED]

## How it works (how it's organized)

- `pc1` to `pc7`: one folder per season, then rounds, then one folder per challenge. The repo holds over 1,100 README files in total. [KNOWN: our tree count]
- `conversions/`: older challenges converted to a newer platform format.
- `skilling-continuation-labs/`: 19 guided labs. Topics include log management with Logging Made Easy, incident response with Velociraptor, intro to SCADA with Modbus and BACnet, living-off-the-land attacks, fast-flux DNS, weaponized SVG and archive files, Kubernetes pod security, secure programming in Rust, and an XZ Utils supply chain case study. [KNOWN: folder list]
- Each lab README lists learning objectives, expected time, and the NICE work roles and tasks it maps to. [KNOWN: xz-utils lab README]

## What you learn

Real competition-grade problems in forensics, network analysis, reverse engineering, web and crypto, with official solutions to check your thinking. The skilling labs teach one defensive topic at a time in about 30 minutes each. [KNOWN: xz-utils lab says 30 minutes]

## Try it

1. Read the [XZ Utils lab](https://github.com/cisagov/prescup-challenges/tree/main/skilling-continuation-labs/xz-utils-a-case-study-of-supply-chain-trust) next to this repo's [xz-utils incident](../incidents/xz-utils-2024.md). Its hands-on parts assume CISA's hosted lab, so do the reading and SBOM parts, and skip anything that needs their VMs. [KNOWN: lab text references the hosted environment and a completion certificate]
2. Pick one `pc1` or `pc2` challenge in forensics or network analysis that ships its files in the repo. Solve it in your Parrot VM before opening the solution guide.
3. Write it up with [WRITEUP-TEMPLATE.md](../labs/WRITEUP-TEMPLATE.md), naming the NICE task it covers.

## Watch out

- Some challenges have large files hosted elsewhere; the README says so per challenge. [KNOWN: repo README]
- Challenge files can include deliberately vulnerable or malicious-looking samples. Open them only inside your isolated lab VM. See [labs/SAFETY.md](../labs/SAFETY.md).
- The online practice area at presidentscup.cisa.gov is for federal and military users only. [KNOWN: repo README]

## Sources

- https://github.com/cisagov/prescup-challenges
- https://www.cisa.gov/topics/cybersecurity-best-practices/presidents-cup-cybersecurity-competition
