---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file. Picks the depth from the question, from a quick fact lookup to a full survey of an open field (via deep-research when installed). Use when the user wants a topic researched, docs or API facts gathered, a landscape mapped, or reading legwork delegated to a background agent.
---

Spin up a **background agent** to do the research, so you keep working while it reads. Start it with a fresh context window.

When the question can be answered by trying it (running a command, calling the API, a dry run), use the `experiment` skill instead: docs lag behind the product, and a short live try beats a careful read of them.

First pick the depth from the question:

- **Lookup**: one fact a decision waits on ("can the payments API refund part of an order, and for how long after?"). The agent does the steps below.
- **Survey**: an open field to map and weigh ("which hosted database fits a small app that has to stay under 20 dollars a month?"). If the `deep-research` skill is installed, the agent calls it with the question and the context that shaped it, then saves its report as below. Otherwise it does the steps below, breadth first, and ends with a recommendation. A survey is written for a person to read and decide from.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible and say where. With no repo, save it where the caller says.
4. Report back in a few lines: the answer, how sure it is, and the file's path. The session that asked folds the answer in without reading the whole report, which is the point of handing the reading off.

With a tracker, the research has its own sub-ticket under the job's issue, so the user can see it: open one if the session that asked did not, post the short answer and the file on it, and move it straight to Done. Without a tracker, the short answer is the message back.
