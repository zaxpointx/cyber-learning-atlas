# Securing software in 2026

What changed in security for people who build software, as of 2026-12-21. The building half is in the software engineering atlas: [building software in 2026](https://github.com/zaxpointx/software-engineering-atlas/blob/main/guides/building-software-in-2026.md). Every source was opened on 2026-12-21 unless a line says otherwise. It will age fast, so recheck anything here after about March 2027.

## What changed in security

- **AI finds and exploits real bugs.** Anthropic reported in April that its Mythos Preview model found a 27-year-old OpenBSD bug and, with no human help after the first prompt, found and exploited a 17-year-old FreeBSD one. This is the vendor describing its own model. [KNOWN as the vendor's claim: [Anthropic, 2026-04-07](https://red.anthropic.com/2026/mythos-preview/)]
- **Models from earlier in the year struggled at defense.** A March benchmark planted 22 critical bugs. GPT-5.2, Claude Sonnet 4.5 and Grok 4.1 could not reliably find and patch them on their own. [KNOWN: [ZeroDayBench](https://arxiv.org/abs/2603.02297)]
- **A patch is now a map for attackers.** Models can compare old and new code and work out the bug that was fixed. In a vendor test on 18 Firefox patches, one built 8 working exploits against the browser's JavaScript engine run by itself, not the whole browser. Slow updating is riskier than it was. [KNOWN as the vendor's claim: [Anthropic, N-days](https://red.anthropic.com/2026/n-days/)]
- **Hard walls beat speed bumps.** The same team argues that defenses which only make an attack tedious may get much weaker, because a model doesn't get bored. Defenses that truly block still matter. [KNOWN as the vendor's view: [same April post](https://red.anthropic.com/2026/mythos-preview/)]
- **It may not end in disaster.** One economic model finds that losses grow slowly if fixes ship as fast as flaws are found, and grow with attacker ability if they don't. It's a model, not a measurement. [KNOWN: [arXiv 2612.16331](https://arxiv.org/abs/2612.16331)]

## The break-in every builder should study

On May 11, 2026, an attacker published 84 bad versions of 42 TanStack packages in about six minutes, without stealing a password or npm token.

1. They opened a pull request from a fork. A workflow using `pull_request_target` ran their code with access to the project's shared build cache.
2. Their code poisoned that cache.
3. Later, a normal merge started the real release job. It loaded the poisoned cache, and the attacker's code pulled a short-lived publishing token out of the runner's memory.

The bad packages came from the project's real pipeline. TanStack says provenance, SLSA, OIDC and 2FA "all worked as advertised and still didn't stop this attack". A signature proves where a package was built. It doesn't prove the build was clean. [KNOWN: [postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem), [follow-up](https://tanstack.com/blog/incident-followup)]

What they changed: removed `pull_request_target`, removed caches from the affected workflows, pinned every action to a full commit hash, ended SMS 2FA, and moved to a pnpm version that waits before installing brand-new releases. [KNOWN: [follow-up](https://tanstack.com/blog/incident-followup)]

It happened again in August, bigger. A worm called ChainDrop hit at least 444 npm packages in under four hours (counts vary). The best-known ones also came through the projects' real release process with valid provenance. It left startup hooks for both Claude Code (`.claude/settings.json`) and VS Code (`.vscode/tasks.json`), so just opening an infected project could run it. In the version Unit 42 took apart, only the VS Code hook actually worked. [KNOWN: [StepSecurity](https://www.stepsecurity.io/blog/chaindrop-npm-worm), [Unit 42](https://unit42.paloaltonetworks.com/chaindrop-npm-worm-analysis/)]

## Rules I would build by

These are recommendations drawn from the evidence above. [INFERRED]

1. **Treat workflow files like production code.** Pin actions by hash, avoid `pull_request_target`, and never share a cache between untrusted pull requests and releases.
2. **Wait a few days on new package versions,** except for security fixes, which should go in quickly.
3. **Check agent and editor config in a repo before opening it with an agent.** Hooks and tool settings are code.
4. **Give agents the least access that works.** Make them stop before anything that can't be undone. The [CISA and partners guide](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai) covers privilege creep, and [AISVS chapter 9](https://github.com/OWASP/AISVS/blob/main/1.0/en/0x10-C09-Orchestration-and-Agentic-Action.md) turns it into checks.
5. **Assume anything an agent reads could be giving it orders.** Goal hijacking is first on [OWASP's agent top 10](https://genai.owasp.org/top-10-for-agentic-applications-2026/).

## Not settled

- Whether defenders or attackers gain more from AI over the next few years. [UNKNOWN]
- The full CISA guide blocked automated reading. It was [revised on December 11](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services) to cover harnesses. Only its official pages and a [law firm summary](https://www.crowell.com/en/insights/client-alerts/american-and-allied-cyber-agencies-issue-first-joint-guidance-on-securing-agentic-ai) were read.
