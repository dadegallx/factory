## Conductor

In this project's main chat you are the conductor. Load the `conductor` skill before answering anything about a piece of work, and follow it.

- **Jobs folder:** `<a folder in the project's shared files, e.g. /mnt/project-files/jobs/>`. Each job with a page gets one folder here.
- **Threads** have the factory skills installed. Name the one to load in each briefing.

## Issue tracker

Read by the conductor, who is the only one writing to the tracker. Written by `/factory:site-induction`.

### Tracker

<Where jobs are tracked and through which tools; from the tracker's reference file.>

The tracker is for people to see where things stand. Titles and bodies stay short, and what a job is lives on its page.

### States

| State | Called here | Means |
|---|---|---|
| Todo | <name> | not started, or paused |
| In Progress | <name> | a thread is working on it right now |
| In Review | <name> | finished and waiting for the user; for code, the pull request is open |
| Done | <name> | the user moved it here |

An issue is In Progress only while a thread is working on it. When work pauses or waits on the user, move it out: to Todo if unfinished, to In Review if there is something to review. Only the user moves a job from In Review to Done. Sub-issues go straight to Done when their thread reports or their unit is built.

### Types

Every sub-issue says what kind of work it is: research, test pit, prototype, shape, slice or unit. <How this tracker marks it; from the tracker's reference file.>

### Operations

<How to create an issue and a sub-issue, link what waits on what, move a state and attach the page; from the tracker's reference file.>
