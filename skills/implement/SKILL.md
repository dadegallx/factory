---
name: implement
description: Build what a wayfind page or an agreed plan says, test-first and reviewed, on one branch with one pull request however many units and sessions it takes. Use when the user says go on a wayfind plan (wayfind calls it with the page), when given a page or its implement ticket to build or to pick up, or for a plan agreed in chat. Non-code work produces its deliverable instead of a pull request.
---

# Implement

You are given a plan the user has read and said go on: a wayfind page, its implement ticket, or a plan agreed in this conversation. The `## Factory` block, when there is one, says where tickets live and how to move them; without it, skip every tracker step and let the pull request carry the plan.

**Build what the plan says and change none of it.** Every decision on it was made with the user, and you were not in the room. If building shows a decision cannot work (an API that does not exist, two decisions that contradict each other), stop and report it with the evidence: the error, the doc line, the failing run. Never narrow what was asked to make it easier to build. The page belongs to wayfind; a change to it goes back there.

**One branch and one pull request for the whole plan**, however many units and sessions it takes, so the user reviews the job once, as the thing they agreed to. If this session already sits on a fresh branch of its own (a cloud thread starts on one), that is the branch; otherwise branch from the up-to-date default branch. A later session picking the plan up continues on the same branch.

Talk to sub-agents through pointers (the page, a unit's id, a ticket, a commit), not copies, so nothing drifts from the page.

## Pick the units

The units on the page are not a list of steps but a graph of what waits on what, so there is always a **frontier**: units whose waits are all built. With a tracker, the unit sub-tickets under the implement ticket show it; claim a unit before building it, so a parallel session skips it. A plan agreed in chat is one unit.

Move the job's issue and the implement ticket to In Progress when you start, and each unit's ticket as you take it. In Progress means an agent is on it right now: when you stop or wait on the user, move what you hold out of it (Todo if unfinished).

## Build

- **One unit at a time** (a single unit, or a chain where each waits on the last): build it yourself by calling the Skill tool with `tdd`, following the unit's text and its acceptance examples.
- **Two or more on the frontier:** start one implementer sub-agent per unit, in the background, each in its own git worktree on a branch cut from the plan's branch. Each confirms its worktree is based on the plan's branch, builds its unit with `tdd`, and merges the plan's branch tip into its own before reporting done. Merge each finished one into the plan's branch with a merger sub-agent, move its unit ticket to Done, and start whatever the merge put on the frontier.

If the units need exploring first (unfamiliar code, external docs), one exploration sub-agent saves notes outside the repo for the implementers to read. A unit with a "Settles during the build" note settles it in the build and reports what was chosen.

## Finish

When every unit is merged, call the Skill tool with `code-review` on the branch, from its base commit, and fix what it finds in one pass. Open the pull request with a body from the `pr` skill: the page link (or, for a chat plan, its requirements and acceptance examples, so the pull request is its record), and a closing line for each ticket. Move the job's issue and the implement ticket to In Review; the user moves them to Done.

Non-code work has no branch or pull request: produce the deliverable the plan names, save it where it says, check it against the acceptance examples, and say how you checked.

Report the pull request or the deliverable, the commands that ran green, and end with voice's `Not checked:` line.
