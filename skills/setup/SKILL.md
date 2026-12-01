---
name: setup
description: Configure where the factory's skills keep their work: the issue tracker (Linear by default), the state mapping, and how issues and sub-tickets are expressed there. Writes the configuration wherever the user points: a Claude project's instructions, an AGENTS.md or a CLAUDE.md. Run once per project before wayfind or implement; re-run to fill sections added since.
disable-model-invocation: true
---

# Setup

The other skills read one block of configuration, `## Factory`, and nothing else about the project's process. This skill writes that block. It is standing configuration that skills will obey for months, so explore first, show the user a draft, and write only what they approve.

## 1. Find where it goes

Ask the user where the configuration should live, recommending the file the agent already loads for this work:

- a Claude project's instructions (the user pastes the block in; you show it ready to copy);
- the run root's `AGENTS.md` (`~/Projects/<project>/AGENTS.md`) when the work spans several repos or has no repo;
- a repo's `CLAUDE.md` or `AGENTS.md` when the work lives in one repo. Edit whichever exists; when both are absent, ask which to create.

Read the target. If it already has a `## Factory` block, this is a re-run: keep every existing answer exactly as written and ask only about sections it lacks. A block written by an older setup may still use Foggy and Ready states, a `type:map` label or a Map view section; propose replacing those with this version's, since the other skills no longer read them.

## 2. Explore

Gather the facts yourself before asking anything:

- `git remote -v` and the README, for the host and any tracker already named;
- for Linear: the teams (`list_teams`), the team's workflow states (`list_issue_statuses`) and labels (`list_issue_labels`). Note the state names exactly as Linear spells them;
- any existing tracker instructions in the target file.

## 3. Ask, one section at a time

Ask in the `voice` skill's question format: numbered questions, each with its recommended answer.

**A. Tracker.** Linear is the default. Confirm the team and, if the user keeps one, the project. Mention once that a shared team makes every job visible to coworkers. Other trackers: ask the user to describe the workflow in a paragraph and write the block from it, keeping the same headings.

**B. States.** Propose the mapping from the team's real states: Todo → `Todo`, In Progress → `In Progress`, In Review → the team's own review state, Done → `Done`. Use names Linear reported, never guessed ones; teams name the review state differently ("In Review", "Human Review"), and the block is only useful if it matches what the user sees on their board. If the team has no review state, recommend adding one in Linear's team settings before writing the block.

Say what the states mean, because agents otherwise leave issues In Progress long after they stopped: In Progress means an agent is working on the issue right now; when work pauses, waits on the user or stops, the issue moves out (Todo if unfinished, In Review if there is something to review). In Review means finished and waiting for the user; for code, the pull request is open. The user moves an issue to Done. Sub-tickets for topics and units go straight to Done when answered or built.

**C. Type labels.** Each sub-ticket carries exactly one type: research, experiment, prototype or grill for a topic, implement for the implement ticket, unit for a unit of work. Recommend a Linear label group named `type` so one type per issue is enforced. If the labels do not exist, list them and create them only after the user approves.

## 4. Draft, confirm, write

Show the whole block before writing it. Start from [references/factory-block-linear.md](references/factory-block-linear.md) and fill every `<placeholder>` with a verified value. Let the user edit it. Then write it to the target, replacing an existing `## Factory` block in place rather than appending a second one, and leaving the rest of the file untouched. For a Claude project, show it as one copyable block and tell the user where to paste it.

## 5. Done

Tell the user which file holds the configuration and that the factory skills now read it. They can edit the block by hand later; re-running setup fills only what is missing.
