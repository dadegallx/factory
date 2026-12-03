---
name: foreman-build
description: Build a job the user has said go on, from its plan, on one branch with one pull request, running units side by side wherever the plan's order allows. Use when a briefing names it, when given a job folder or a plan to build or to pick up, or for a plan agreed in chat.
---

# Build

You are given a job the user has said go on: its folder (cover, specs, plan), or a plan agreed in this conversation. The goal is one pull request that builds the whole job on one branch, so the user reviews it once, as the thing they agreed to.

The destination and the user's choices are fixed. The plan is a guide, drawn before the work met the code. Take a better way when it touches nothing the user chose, and say so in your report. When reaching the destination would mean changing something under "Your choices", stop and report it with the evidence. Never narrow what was asked to make it easier to build.

The units are not a list of steps. They are a graph of what waits on what, so there is always a **frontier**: the units whose waits are all built.

## Steps

1. Read the cover, the specs and the plan.
2. Work on this session's own fresh branch if it has one, otherwise branch from the up-to-date default branch. A later session picking the job up continues on the same branch.
3. Build the frontier. One unit: build it yourself with `tdd`. Several: one helper per unit, in the background, each with `tdd` in its own worktree. Point helpers at the spec and their unit instead of copying text to them.
4. Merge each finished unit into the job's branch, then start whatever that put on the frontier. When a briefing started you, send the foreman one line per unit merged.
5. When every unit is merged, run `code-review` on the branch and fix what it finds in one pass.
6. Open the pull request with a body from `pr` that links the job's page.
7. Report the pull request, where you left the plan and why, and evidence a reader without the code can judge: the commands that ran green and a screenshot of each spec example that has a screen. End with plainspeak's `Not checked:` line.

Work that is not code has no branch or pull request: produce what the plan names, save it where it says, and check it against the spec's examples.
