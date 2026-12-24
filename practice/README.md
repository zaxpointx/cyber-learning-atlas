# Practice platforms

Legal places to practice hacking and defending. These are the **only** places outside your own lab where attacking things is allowed, and only within each platform's rules.

- Cost and level are as shown on each site's public pages on 2026-11-22. Prices change, so check before paying. [KNOWN for the free/paid split, INFERRED for level] On 2026-12-22 we rechecked the split, except for CTFtime (its pages don't mention cost) and Cisco Networking Academy (its page wouldn't load for us). [UNKNOWN for those two]
- Signing up is your call. Agents working on this repo don't create accounts for you.

**Key takeaway:** start with **OverTheWire Bandit** (Linux basics, no account), then **CyLab Security Academy (formerly picoCTF)** for CTF puzzles, then pick one of **TryHackMe** or **Hack The Box** and stick with it. For the blue team side, **Blue Team Labs Online** and **CyberDefenders** are the closest to real SOC work.

## The list

| Platform | What you do there | Side | Cost | Level | Good for you because |
|---|---|---|---|---|---|
| [OverTheWire wargames](https://overthewire.org/wargames/) | SSH into a server and solve levels. Start with [Bandit](https://overthewire.org/wargames/bandit/). | Both | Free, no account | Beginner | Pure Linux command line practice, the base of everything. |
| [CyLab Security Academy (was picoCTF)](https://learn.cylabacademy.org/) | CTF puzzles in crypto, web, forensics, reverse engineering. Hosts the yearly picoCTF competition. | Both | Free | Beginner to intermediate | Built by Carnegie Mellon for students. picoCTF.org is now CyLab Security Academy, and picoCTF logins made before May 8, 2026 still work. [KNOWN: picoctf.org notice] |
| [TryHackMe](https://tryhackme.com/) | Guided rooms with a browser-based attack machine. Learning paths for SOC analyst and pentesting. | Both | Free rooms plus paid subscription | Beginner to intermediate | Very guided. Good while you study for Security+. |
| [Hack The Box](https://www.hackthebox.com/) and [HTB Academy](https://academy.hackthebox.com/) | Hack realistic machines; Academy has structured modules. | Mostly offense, some defense | Free tier plus paid | Intermediate to advanced | Harder and closer to real pentesting. Good after TryHackMe. |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Free web hacking labs from the makers of Burp Suite. | Offense (web) | Free with account | Beginner to advanced | The best free web security course. Pairs with Lab 9. |
| [pwn.college](https://pwn.college/) | University-style modules on Linux, binaries and exploitation. | Offense | Free | Intermediate to advanced | Deep fundamentals. Great later on. |
| [Blue Team Labs Online](https://blueteamlabs.online/) | Investigations with real logs and pcaps. | Defense | Free tier plus paid | Beginner to intermediate | Practices exactly what a SOC analyst does. |
| [CyberDefenders](https://cyberdefenders.org/) | Blue team challenges: forensics, network analysis, threat hunting. | Defense | Free labs plus paid | Intermediate | Real SOC-style puzzles. |
| [SANS Holiday Hack Challenge](https://www.sans.org/mlp/holiday-hack-challenge/) | A yearly free story-based CTF around the winter holidays (the 2024 one opened in November). The 2026 one is open now, with reports due January 5, 2027. | Both | Free | Beginner to advanced | Fun, well made, and in season. [KNOWN: SANS page, checked 2026-12-22] |
| [CTFtime](https://ctftime.org/) | Calendar of CTF competitions around the world. | Both | Free | All | Find beginner-friendly CTFs to join with friends. |
| [CyberPatriot](https://www.uscyberpatriot.org/) | National youth cyber defense competition with school teams and a coach. | Defense | 2026 season: $225 per high school team, $175 per middle school team, less if early; waivers exist ([fees](https://www.uscyberpatriot.org/competition/competition-fees)) | Beginner to intermediate | Made for middle and high schoolers. Ask your school or TCAT if there's a team. |
| [National Cyber League](https://www.nationalcyberleague.org/) | Seasonal individual and team CTF for students. | Both | $45 for Spring 2027, registration January 25 to March 26 ($55 late) | Beginner to intermediate | Gives you a scouting report on your skills. |
| [US Cyber Games](https://www.uscybergames.com/) | National program and competitions that build the U.S. Cyber Team. | Both | Free to compete (check eligibility rules) | Intermediate to advanced | Check age and eligibility rules first. The last published FAQ (2025 season) says the open is for ages 18 to 24 and team members must be U.S. citizens. [KNOWN: that FAQ] The 2026 season has already run, and the pages we opened for it gave no age rule. [UNKNOWN: the current rule] |

## Study resources for your certs

| Resource | What | Cost |
|---|---|---|
| [Professor Messer Security+ course](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/sy0-701-comptia-security-plus-course/) | Free full video course for Security+ SY0-701 | Free |
| [Professor Messer Network+ course](https://www.professormesser.com/network-plus/n10-009/n10-009-video/n10-009-training-course/) | Free full video course for Network+ N10-009 | Free |
| [CompTIA Security+ V8 (SY0-801)](https://www.comptia.org/en-us/certifications/security/v8/) | The new Security+ version launched on November 17, 2026, with a new objective on AI security risks. Security operations is still the biggest part, at 27% (28% in the older version). [KNOWN: CompTIA V8 and [V7](https://www.comptia.org/en-us/certifications/security/v7/) pages] | Exam fee |
| [Cisco Networking Academy](https://www.netacad.com/) and [Packet Tracer](https://www.netacad.com/cisco-packet-tracer) | Free networking courses and Cisco's network simulator | Free with account |

**Heads-up on Security+ versions:** CompTIA launched Security+ V8 (SY0-801) on November 17, 2026. The older SY0-701 exam in English retires on June 11, 2027 (other languages August 13, 2027), so you can still finish it if you book before then. Ask your TCAT instructor which version they're teaching. [KNOWN: [CompTIA V7 page](https://www.comptia.org/en-us/certifications/security/v7/) for the retirement dates, [V8 page](https://www.comptia.org/en-us/certifications/security/v8/) for the launch]

## Rules that still apply

- Only attack the targets each platform gives you, using their VPN or browser machine.
- Don't share flags or full solutions for live competitions.
- Write-ups for retired boxes and old challenges are fine and make great portfolio pieces.
