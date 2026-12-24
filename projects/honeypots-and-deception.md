# Honeypots and deception

Fake systems that waste attackers' time and teach defenders.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Cowrie (SSH and Telnet honeypot)](#cowrie-ssh-and-telnet-honeypot) | beginner | free | A Python honeypot that fakes an SSH shell and records everything an intruder types. |

### Cowrie (SSH and Telnet honeypot)

`proj-cowrie` | **Who:** Cowrie open source project | **Level:** beginner | **Cost:** free | **License:** BSD-3-Clause | **Runs on your Mac or Linux laptop:** yes

**Topics:** honeypots, deception, ssh, logging

- **What it is:** A medium-to-high interaction honeypot that emulates a UNIX shell in Python with a fake filesystem, or proxies to real QEMU systems, and logs events such as logins and commands as JSON while saving replayable TTY sessions and downloaded files [KNOWN]. It has an experimental mode that uses a language model to answer intruders' commands [KNOWN].
- **What makes it unusual:** A good honeypot must be believable enough to keep an intruder typing while being safe enough that nothing they do escapes, which is a deception and containment problem at once [INFERRED]. Its outputs plug into ELK, Splunk, Graylog, Sentinel and others [KNOWN], so it doubles as a detection data source [INFERRED].
- **What you learn:** You learn SSH internals, how automated brute-force bots behave, and how to turn raw logs into detections [INFERRED]. It is a gentle first step into deception technology [INFERRED].
- **Start here:** Run 'docker run -p 2222:2222 cowrie/cowrie' on your own laptop, SSH to localhost yourself, type a few commands, then replay your own session with playlog and read cowrie.json. Do not expose it to the internet until you understand the risks and your network owner agrees.
- **Activity:** 6.8k stars; last push 2026-12-17 (GitHub API for cowrie/cowrie, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://docs.cowrie.org/en/stable/README.html>, <https://github.com/cowrie/Cowrie>, <https://github.com/cowrie/cowrie>
