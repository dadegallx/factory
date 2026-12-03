# factory

Davide's software factory: the agent skills that take an idea to a merged pull request, or to a finished deliverable when the work is not code.

## The flow

The approved board is the map of how the skills fit together: [Factory flow, big picture](https://whimsical.com/F86W8DmmEzkEfiFjUbJ9yx).

In short: the `foreman` runs in a Claude project's main chat and hands the work to threads. It shapes the destination with you, starts whatever can run side by side (`research`, `test-pit`, `prototype`, and one `foreman-scope` thread per part of the job), then one `foreman-slice` thread cuts the whole job into units with their order. You read the job's page and say go once; `foreman-build` builds it on one branch with one pull request, and the foreman checks the result against the destination. `grilling` also runs on its own whenever you want to be grilled.

How the skills are written is in [CLAUDE.md](CLAUDE.md).

## Skills

| Skill | What it does | Origin |
|---|---|---|
| `site-induction` | Run once per project: writes the Foreman and Issue tracker blocks into the project's instructions | own |
| `foreman` | Manages a job from an idea to the accepted result, from the project's main chat, by handing work to threads | own, from Pocock's wayfinder + CE's brainstorm |
| `foreman-scope` | The spec for one part of a job: what it is, your choices, how it will work | own, from Pocock's to-spec + CE's brainstorm |
| `foreman-slice` | Cuts the whole job into units of work, once, with their order | own, from Pocock's to-tickets + CE's plan |
| `foreman-build` | Builds the job on one branch with one pull request, units side by side | own, from Pocock's implement-spec |
| `plainspeak` | How a choice is put to you: plain words, ✅ / ❌ per option, a completeness score, a "Not checked" close | own, with gstack's question format |
| `test-pit` | Tries it live instead of reading about it, and reports what happened | own |
| `grilling` | Relentless rounds of numbered questions until you both see the work the same way | Pocock, verbatim |
| `research` | Background research against primary sources, saved as a file | Pocock, verbatim |
| `prototype` | Throwaway prototype that answers one question | Pocock, verbatim |
| `tdd` | Red, green, refactor | Pocock, verbatim |
| `code-review` | Two-axis review of a branch: standards and spec | Pocock, verbatim |
| `pr` | The pull-request body | Pocock, verbatim |

## Install

```bash
claude plugin marketplace add dadegallx/factory
```

```bash
claude plugin install factory@factory
```

Then run `/factory:site-induction` once per project.

## Working on this repo

- [CLAUDE.md](CLAUDE.md) is the rule for what goes in a skill; every session that edits the skills follows it.
- The eval cases live in the private `dadegallx/factory-evals` repo, because they are built from Davide's real tasks.
- `PROVENANCE.md` pins the verbatim copies.
