# Seed: the `## Factory` block for Linear

Copy everything below the line into the target file, filling each `<placeholder>` with a value you verified against Linear.

---

## Factory

Configuration read by the factory skills. Written by `/factory:setup`.

### Tracker

Linear, team **<TEAM>**<, project **<PROJECT>**>, through the Linear MCP tools. The tracker is for people to see where things stand: titles and bodies stay short, and the plan lives on the page attached to the job's issue.

### States

| Factory | Linear state | Means |
|---|---|---|
| Todo | <Todo> | not started, or paused |
| In Progress | <In Progress> | an agent is working on it right now |
| In Review | <the team's review state, e.g. In Review or Human Review> | finished and waiting for the user; for code, the PR is open |
| Done | <Done> | the user moved it here |

An issue is In Progress only while an agent is working on it. When work pauses, waits on the user or stops, move it out: to Todo if unfinished, to In Review if there is something to review. Only the user moves an issue from In Review to Done. Sub-tickets for topics and units go straight to Done when answered or built.

### Types

One label from the `type` group on every sub-ticket: `type:research`, `type:experiment`, `type:prototype` or `type:grill` on a topic, `type:implement` on the implement ticket, `type:unit` on a unit. Sub-issues do not inherit labels, so always pass the label when creating one.

### Operations

- **Create an issue:** `save_issue` with `team`, `title`, `description`, state Todo. A sub-ticket adds `parentId` and `labels: ["type:<kind>"]`. Create all units first, then wire edges in a second pass, since an edge needs both ids.
- **Wire an edge:** `save_issue {id, blockedBy: [...]}`. Remove one with `removeBlockedBy`. A rewire passes both in one call. These lists append; they never replace.
- **Find the frontier:** `list_issues {parentId: <implement ticket>}` (follow the cursor), keep the open, unassigned children, then `get_issue {id, fields: ["relations"]}` for each. A unit is on the frontier when every issue in its `blockedBy` is Done or Canceled. Linear keeps finished blockers in the list, so an empty list is not the test.
- **Claim an issue:** `save_issue {id, assignee: "me"}`, then re-read the assignee. If someone else holds it, release it and take the next one.
- **Move a state:** `save_issue {id, state: "<state name>"}`, using the names in the table above.
- **Edit a body:** read with `get_issue {id, fields: ["description"]}`, then `save_issue {id, patch: [...]}` anchored on a line that occurs once. Rewrite the whole description only when restructuring.
- **Record an answer:** `save_comment` on the sub-ticket, then move it to Done.
- **Attach the page:** `save_issue {id: <job issue>, links: [{url, title: "Plan page"}]}` once. The URL stays the same when the page is republished.
