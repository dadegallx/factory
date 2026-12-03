# Linear

## Look

- `list_teams`, then for the team the project uses: `list_issue_statuses` and `list_issue_labels`.
- Note every state name exactly as Linear spells it. Teams name the review state differently ("In Review", "Human Review").

## Ask

- **Team, and project if they keep one.** Mention once that a shared team makes every job visible to coworkers.
- **The four states.** Propose the mapping from the team's real states. If the team has no review state, recommend adding one in Linear's team settings first, because without it finished work and running work look the same.
- **Type labels.** Recommend a label group named `type`, which makes Linear allow one per issue. List the labels that are missing and create them only after the user approves.

## Fill the template with

**Tracker**

```markdown
Linear, team **<TEAM>**<, project **<PROJECT>**>, through the Linear tools.
```

**Types**

```markdown
One label from the `type` group: `type:research`, `type:test-pit`, `type:prototype`, `type:scope`, `type:slice` or `type:unit`. Sub-issues do not inherit labels, so pass the label when creating one.
```

**Operations**

```markdown
- **Create an issue:** `save_issue` with `team`, `title`, `description`, state Todo. A sub-issue adds `parentId` and `labels: ["type:<kind>"]`.
- **Link what waits on what:** create the issues first, then `save_issue {id, blockedBy: [...]}` in a second pass, since a link needs both ids. The list appends; remove one with `removeBlockedBy`.
- **Find the frontier:** `list_issues {parentId: <job issue>}`, then `get_issue {id, fields: ["relations"]}` for each open one. It is on the frontier when every issue in its `blockedBy` is Done or Canceled. Linear keeps finished blockers in the list, so an empty list is not the test.
- **Move a state:** `save_issue {id, state: "<name from the States table>"}`.
- **Attach the page:** `save_issue {id: <job issue>, links: [{url, title: "Job page"}]}` once. The link stays the same when the page is republished.
```
