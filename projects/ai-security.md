# AI security

Testing your own AI models for safety and robustness.

Part of the [cyber projects atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [garak (LLM vulnerability scanner for your own models)](#garak-llm-vulnerability-scanner-for-your-own-models) | intermediate | free | NVIDIA's open scanner that tests your own language models for injection, leakage and other weaknesses. |

### garak (LLM vulnerability scanner for your own models)

`proj-garak` | **Who:** NVIDIA | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** llm-security, red-teaming, evaluation, ai-safety | **Most students don't know this one**

- **What it is:** An open source framework that probes language models and chat systems for weaknesses such as prompt injection, data leakage, false claims, toxicity and package hallucination [KNOWN]. Its parts are generators (the model under test), probes, detectors that score answers, buffs that transform prompts, and a harness that ties them together [KNOWN].
- **What makes it unusual:** It treats an AI model like a network service to be scanned, borrowing the structure of tools like Nmap and vulnerability scanners for a target whose 'bugs' are behaviors, not crashes [INFERRED]. Judging whether an answer is a failure is itself hard, so detectors range from keyword matching to trained classifiers [KNOWN].
- **What you learn:** You learn the main categories of LLM risk and how to build a repeatable evaluation harness, which maps closely onto a self-owned local-model robustness lab [INFERRED]. It shows why AI security testing needs aggregate rates, not single anecdotes [INFERRED].
- **Start here:** pip install garak, point it at a small local model you own (a Hugging Face or GGUF model on your own machine), run one low-risk probe family such as package hallucination, and read the HTML report.
- **Activity:** 10.5k stars; last push 2026-12-17 (GitHub API for NVIDIA/garak, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://arxiv.org/html/2406.11036v1>, <https://github.com/NVIDIA/garak>
