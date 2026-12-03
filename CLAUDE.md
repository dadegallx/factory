# Working on the factory

These skills are Davide's. Every session that edits them follows this file.

## The rule for what goes in a skill

Agents are smart. Write a line in a skill only when it states one of Davide's preferences or corrects something models get wrong without it. Everything else stays out, because each extra line is something the model weighs instead of the task, and the skills stay short enough that Davide can stand behind every line.

Before adding a line, ask which of the two it is. If it is neither, cut it. Keep templates and logic lean too: prefer one shape that serves both the tracker and the no-tracker case over two shapes.

## The flow comes from the board

The approved board is the source for how the skills fit together: https://whimsical.com/NfiDFDnKtvz2T8192inZh6. Each box is something a skill must make happen. When a change to a skill would change the flow, change the board with Davide first; do not let the skills drift from it quietly.

## How skills are written

- Load the skill-creator skill before writing or editing a skill, and follow it. Explain why an instruction matters instead of shouting MUST; formats and examples go in reference files next to the skill, loaded when needed.
- When rewriting a skill, read the skills it comes from in full (Matt Pocock's skills, Compound Engineering's ce-brainstorm, ce-plan and ce-work), not notes about them. Notes lose exactly the phrasing that made the original work.
- Examples in a skill are broad, everyday tasks, not Davide's own projects. His real tasks are the eval cases, and a skill that shows one as its worked example passes that case by copying.
- Written files never cite conversation question numbers (`Q12`). A reader of the repo cannot see the conversation.
- `grilling`, `research`, `prototype`, `tdd`, `code-review` and `pr` stay verbatim copies of Pocock's (see `PROVENANCE.md`). A skill of ours never shares a name with one of his.

## Evals

The eval cases live in the private repo `dadegallx/factory-evals`, because they are built from Davide's real tasks; its CLAUDE.md has their rules. No skill is tuned to a draft case or to a judge rule that changed without Davide's yes.

## When something can be tried

An experiment beats research when the question can be answered by trying it live. Reading the docs said no host lets a model start an interactive session; a ten-minute experiment showed the desktop app can.
