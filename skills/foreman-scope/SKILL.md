---
name: foreman-scope
description: Write the spec for one part of a job, what it is, the choices the user made and how it will work, by looking first and then questioning the user. Use when a briefing names it, when the user wants one part of a job thought through before it is built, or as the first step of a small job done in one thread.
---

# Scope

A spec says, for one part of a job, what will exist and how it will work, clearly enough that someone who was not in the conversation can plan and build from it. It is done when the user has made every choice that is theirs.

The destination is given, by the briefing or by the user. If what you find says it cannot be reached, report that with the evidence; never narrow it to fit.

## Look first

Read the job's cover (the destination, what is in and out, the shared choices), the code or material this part touches, and what any find-out thread left. What these settle is settled ground: state it, never ask it.

## Settle it with the user

Load `plainspeak`, then `grilling`, and grill this part: what it is first, then how, in the order the decisions depend on each other. `plainspeak` says which decisions go to the user and which you make and list.

Two kinds of question are not for this conversation:

- **One that can be tried or looked up.** Load `research`, `test-pit` or `prototype` here when it is small. A long one goes to the foreman as a question this spec waits on, so it runs beside you instead of filling your context.
- **One that another part also depends on** (a name, the data passed between parts, a rule both obey). Send it to the foreman and build on the answer. Settled here, it gets settled differently next door.

## Write it

Write to the file the briefing names; you are its only writer. Put down only what is settled, as it settles, so the user can open the page at any point and trust every line. Start from [assets/spec.md](assets/spec.md) and keep its headings, since the page is stitched from these files by heading. [references/example.md](references/example.md) shows a finished one.

Cut no units of work. They are cut once for the whole job by `foreman-slice`, which can see every part.

While a choice is still with the user, the file's `open:` line says which. When the user has made the last one, remove the line and send the foreman one line with the link to your section.

A small job done in one thread has no file: show the spec in the thread and carry on to `foreman-slice`.
