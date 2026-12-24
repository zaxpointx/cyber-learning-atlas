# Studies: we ran it and measured something

A study takes one real project or dataset, asks one concrete question, writes predictions down first, runs it, and reports what happened, including the predictions that were wrong.

**Key takeaway:** a wrong prediction is a result. In the first study below, two of four predictions failed, and both failures taught more than the two that held. [KNOWN]

| Study | Question | Status |
|---|---|---|
| [BOD 26-04 and SSVC](bod-26-04-ssvc/README.md) | Can you rebuild CISA's federal patch deadlines from public data, and which input matters most? | Run 2026-11-24 on pinned data; raw output in [results.json](bod-26-04-ssvc/results.json) |

## What a study needs

1. One question you can answer with a number or a yes/no.
2. Pinned inputs (commit hashes, catalog versions).
3. Predictions written before the run.
4. A script or exact commands someone else can repeat.
5. Results with [KNOWN] or [INFERRED] tags, and a limits section.
6. Practice steps so the reader can redo it.

Studies read public data and run only on your own machine. Same rules as [labs/SAFETY.md](../labs/SAFETY.md).
