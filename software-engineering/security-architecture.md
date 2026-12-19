# Security architecture

Designs that limit the damage when code is wrong.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Chromium Site Isolation and security architecture](#chromium-site-isolation-and-security-architecture) | advanced | free | How Chrome re-architected around one process per site after Spectre, with public design docs and a USENIX paper. |

### Chromium Site Isolation and security architecture

`se-chromium-site-isolation` | **Who:** Google Chrome team | **Level:** advanced | **Cost:** free | **License:** BSD-3-Clause (Chromium) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** browser-security, sandboxing, spectre, design-docs | **Most students don't know this one**

- **What it is:** Site Isolation puts pages from different sites, including cross-site iframes, into separate sandboxed renderer processes and blocks cross-site HTML, XML and JSON from reaching them [KNOWN]. It was enabled for all sites on desktop in Chrome 67 to mitigate Spectre-style data reads [KNOWN].
- **What makes it hard:** Spectre meant a web page could read its own process memory without any Chrome bug, so the browser had to re-architect around processes as the security boundary [KNOWN]. That required out-of-process iframes composited into one page and a new unit, the SiteInstance [KNOWN]. A USENIX Security 2019 paper describes the work [KNOWN].
- **What you learn:** You learn defense in depth, threat modeling and how a security change can force a deep architecture change in a huge codebase [INFERRED]. The public design docs are a model of how to write a design doc [INFERRED].
- **Start here:** Read the Site Isolation design doc and draw the browser process, two renderer processes and one cross-site iframe on paper, marking which process can see which data.
- **Sources (opened 2026-12-19):** <https://www.chromium.org/Home/chromium-security/site-isolation/>, <https://www.chromium.org/developers/design-documents/site-isolation>
