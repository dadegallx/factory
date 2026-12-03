---
name: foreman-slice
description: Cut a whole job into units of work, once, from all of its specs together, and check that the job adds up before the user is asked for the go. Use when a briefing names it, when every spec of a job is agreed, or as the second step of a small job done in one thread.
---

# Slice

The specs say what the user gets. The plan says how it gets built: which units, in what order, and how each is checked. The order is what lets the builder run units side by side without them clashing. It decides nothing about what the user gets. It is a guide for the builder, the best route anyone can draw before the work meets the code, and the user reads it before saying go.

## Read the whole job

Read the cover and every spec in full, and the code the job touches. This is the first time one reader holds the whole job, which is why the units are cut here and not inside each spec.

## Cut the units

Each unit is a vertical slice: a narrow path through everything it touches that can be checked on its own, sized for one fresh session.

- Any tidying the job needs before it can start is its own unit, first.
- A wide mechanical change that would break everything at once (renaming something used everywhere) is three units: add the new form beside the old, move the users over, remove the old.
- Something that can only be known while building goes on its unit as a "Settles during the build" note, so nothing open is left floating.

A small job is often one unit. Do not cut one into steps to make it look planned.

## Order them

The units are not a list of steps. They are a graph: each unit names the units that must be finished before it can start, and a unit that names none can start at once. A unit waits on another only when that one really gates it:

- it builds on what the other produces, or
- both will change the same files, so built side by side they would collide.

Anything else is not a wait. Every wait you add that is not real makes the build slower, and every real one you miss makes two builders overwrite each other.

Then write the order out as rounds: the units that start together first, then what each round frees. This is what the user reads to see how the build will run, and what the builder follows.

## Check that it adds up

The specs were settled in separate threads, each seeing one part, so this is where two parts that quietly disagree get caught. [references/adds-up.md](references/adds-up.md) has the check. A disagreement about what the user gets is theirs to settle: put it to them here, in `plainspeak`'s format, before you report.

## Write it

Write `plan.md` in the job folder from [assets/plan.md](assets/plan.md); [references/units.md](references/units.md) shows units written well. Then send the foreman one line: the number of units and the link.

A small job done in one thread has no file: show the plan in the thread with what you assumed, and ask for the go there. Never in the same message as an open question, since a go given beside one is a go on something still changing.
