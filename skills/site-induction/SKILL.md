---
name: site-induction
description: Set a Claude project up for the factory. Writes the two blocks of project instructions the conductor runs on, one that makes the main chat the conductor and one that says where the issue tracker is and what its states are called. Run once per project; re-run to change an answer.
disable-model-invocation: true
---

# Site induction

The conductor runs on two blocks in the project's instructions: `## Conductor` makes the main chat load the skill, and `## Issue tracker` says where jobs are tracked. [assets/project-instructions.md](assets/project-instructions.md) is the template for both. This skill fills it in with the user and hands it over. These blocks will be obeyed for months, so look first, show a draft, and write only what the user approves.

Threads read neither block. They never touch the tracker, and their briefing names the skill to load.

## 1. Pick the tracker

Each supported tracker has one file in [references/](references/) that says how to look around in it, what to ask, and how its operations are written. Today that is [references/linear.md](references/linear.md). Ask which tracker the project uses, recommending the one its tools are already connected to. If it has no file, say it is not supported yet and stop.

## 2. Look, then ask

Follow the tracker's file: gather the facts it lists yourself, then ask only what it says is the user's to decide, in `plainspeak`'s format. Use the names the tracker reported, never guessed ones. The block is only useful if it matches what the user sees on their board.

When the project's instructions already hold the two blocks, this is a re-run: show what is there and ask what should change.

## 3. Fill the template and hand it over

Fill every `<placeholder>` in the template with a value you verified. Show both blocks as one copyable piece and say where it goes: the project's instructions, in place of any earlier copy. Where you can write the instructions yourself, do it only after the user's yes.
