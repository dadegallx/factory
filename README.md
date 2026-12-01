# factory

Davide's software factory: the agent skills that take an idea to a merged pull request, or to a finished deliverable when the work is not code.

## The flow

The approved board is the map of how the skills fit together: [Factory flow, big picture](https://whimsical.com/NfiDFDnKtvz2T8192inZh6).

In short: `wayfind` is the usual way in for anything, from an errand to a product. It looks at what exists, starts where things are unclear (the premises, the purpose, or only the details) and grills what can be settled. A job that fits one session ends with a plan in chat; a bigger one splits into topics (research, experiment, prototype, or a grill of one part) and a plan page. You read the plan and say go; `implement` builds it. `grill` also runs on its own whenever you want to be grilled.

How the skills are written is in [CLAUDE.md](CLAUDE.md).

## Skills

| Skill | What it does | Origin |
|---|---|---|
| `setup` | Writes the `## Factory` block (tracker, states, types, operations) wherever you point it | own |
| `grill` | Rounds of numbered questions until you both see the work the same way; a conversation, it writes nothing | own, Pocock's grilling plus `voice` |
| `wayfind` | The usual way in: looks first, starts where it is unclear, grills, and ends with a plan you say go on | own, from Pocock's wayfinder + CE's brainstorm |
| `implement` | Builds what the page or the agreed plan says, test-first and reviewed, on one branch with one PR | own, from Pocock's implement-spec + CE's work |
| `voice` | How questions look and sound: numbered question rounds with a recommendation, builder voice, a plain "Not checked" close | own, from Pocock's grilling and gstack's preamble |
| `research` | Background research against primary sources, saved as a file | Pocock, edited |
| `experiment` | Tries it live instead of reading about it, and reports what happened | own |
| `prototype` | Throwaway prototype that answers one question | Pocock, edited |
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

Then run `/factory:setup` once per project.

## Working on this repo

- [CLAUDE.md](CLAUDE.md) is the rule for what goes in a skill; every session that edits the skills follows it.
- The eval cases live in the private `dadegallx/factory-evals` repo, because they are built from Davide's real tasks.
- `PROVENANCE.md` pins the verbatim copies.
