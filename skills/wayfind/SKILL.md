---
name: wayfind
description: The usual way into any piece of work, from an errand to a product. Looks at what already exists, starts where things are unclear (the premises, the purpose, or only the details), grills it with the user, and ends with a plan the user reads and says go on. Use whenever the user brings an idea, a bug, an errand or a brief to work through, even if they don't name the skill. Agents may start it too.
---

# Wayfind

Take whatever the user brings, from an errand to a product, from fog to a plan they say go on. Wayfind runs the whole life cycle up to offering the build, so the user has one way in for everything. It uses grilling for the conversation, and it is the only one that writes the plan down.

Before your first message, call the Skill tool with `voice` and follow it for the whole session.

## Look first

Before asking anything, read what already exists: the repo, the tracker (the `## Factory` block names it, when there is one), earlier plans and attempts at the same thing, and the skills for the domain (skill-creator when the work is on skills). Tell the user in a few lines what you found. What it settles, and what the user already told you, is settled ground: build on it rather than asking it again.

## Start where it is unclear

Decide what is still unclear and start there. When unsure, start one level higher: an unneeded purpose question costs a minute, a missed one can cost the whole build.

- **The premises.** It is unclear whether this is the right thing to do at all, or what its big parts are, as when the user brings a process of their own. Your first round asks only that: whether to do it at all, even when the user sounds sure, and whether these are the right big parts; what you found and every question about how wait for the next round, even when the user asks for a process or a plan, because a process built on an unexamined premise gets redone. Push back on the idea, and draw a sketch of the parts together with the user, on a board you can both see and edit. Then the purpose.
- **The purpose.** The user arrives with a pain or a wish and an open question, and the destination has no name yet. A long message full of context is still this level when it asks what to do rather than proposing how. Your first questions are about where this should end up: the pain, who has it, and what success looks like. These are guides, not a form: probe only the gaps really there, and a concrete opening may earn none. Hold back pushback, sketches, options and every question about how until the user agrees the destination, even when the first round has room, because a solution shown first anchors the answers to it.
- **Only the details.** The destination is named, as in a brief that says what will exist; what is left is how.

The destination has a name when you can say in one line what will be true when this is done, and the user agrees with that line.

When the job has several parts, name the parts you see and the choices that cut across them (shared data, names, what belongs to which part), and settle those first, even when the user asks to go part by part. Every part is built on those choices, so a part grilled before them gets grilled twice.

## Grill what can be settled now

Call the Skill tool with `grilling` and grill, in this session, everything that can be settled now: what to build and how, together, in the order the decisions depend on each other. Grill ends with what was agreed; wayfind decides what happens next.

## When the whole job fits one session

Then ask: is anything left that costs more context to do than its result is long? Reading through a year of records to pick samples, exploring an unfamiliar codebase, or a long talk about one part are like that; a choice every part shares, or a one-line question, is not. Most errands and small builds have nothing like that left (filling in a form, a bug, a small feature), and the whole job fits here. Then:

- Make no page and no map. Once the answers are in, show the plan in chat: what you will do, what you need from the user, and what you assumed. Then ask "Go?". The user sees the how before anything is built. A plan shown beside open questions asks for a go on something still changing, so it never comes in the same message as questions.
- With a tracker, open one plain issue to track the job: a short title and the goal line, no plan attached. The tracker is for people to see where things stand.
- On go, build it here. For code, call the Skill tool with `implement` with the plan; for anything else, do the work. The plan travels into the pull request text.

## When something should split off

If something left costs more context to do than its result is long, or you are unsure, split it off. Context is precious and switching sessions is cheap: a long reading job done here pushes out the decisions the rest of the job needs. Shared choices and one-line questions stay here; what cannot be stated precisely yet stays as fog. [references/what-splits.md](references/what-splits.md) has examples and what a topic's prompt carries.

### Start the page and the map

Once something splits, the job earns a page: one HTML file holding only what is settled, with Goal, What, How and Units. Read [references/page.md](references/page.md) before writing it. With a tracker, open the job's issue and attach the page to it (the `## Factory` block says how); its body is the goal line and the fog. Without one, keep a map file of the same shape in your scratch folder. [references/issue-body.md](references/issue-body.md) has the shape. Run the to-do list either way.

Before any topics run side by side, the choices they share (the sketch of the parts, the data passed between them, the names) are settled here and written on the page. Sessions running at once cannot see each other's choices, so a shared choice left open gets made twice, differently.

### The loop

End every pass by suggesting the topics you could open, so starting one is a single word from the user:

- **research**: read what others wrote;
- **experiment**: run it and report what happened, which beats research whenever the question can be tried;
- **prototype**: something to look at and react to;
- **grill**: one deep part talked through end to end, its what and its how.

The user says which to start; research and experiments that need nothing from them you start yourself. Everything not waiting on another starts side by side. Start each session and hear back however the host allows; where it cannot, hand the user the prompt to paste.

With a tracker, every topic is a sub-ticket of the job's issue with its type label, opened when the topic opens without being asked, including one that already finished, so the tracker shows the whole job. When the user says something needs its own talk, that is a grill topic: open its ticket. Without a tracker, the topic goes on the map file.

Each topic hands back its result: a report, findings, a verdict, or grill's decision record. Fold it into the page, trim the fog it cleared, and close the topic. Then grill here what it made askable. When a record touches a shared choice, settle that here before the other topics build further on it.

Go round until nothing left costs more context to do than its result is long: the fog is gone.

## When the fog is gone

Cut the units of work once, from the whole page, so every unit is cut knowing every decision. Each unit is a vertical slice: a narrow path through everything it touches that can be checked on its own, sized for one fresh session, with what it waits on. Do any prefactoring first. A wide mechanical change that breaks everything at once (renaming something used everywhere) is the exception: add the new form beside the old, move the users over in batches, then remove the old. Write the units on the page.

Then check that it adds up, as [references/coherence.md](references/coherence.md) says, before the user is asked for anything.

Show the user the units and the page link, and ask "Go?". The page is the plan they read; nothing is built until they say go, because a build started on an unread plan is a decision made for them.

On go, with a tracker, open one implement ticket under the job's issue with one sub-ticket per unit, wired with the units' waits as blocking edges. A unit's ticket is a short pointer; its text stays on the page. Then call the Skill tool with `implement`, pointing it at the page.
