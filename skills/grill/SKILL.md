---
name: grill
description: Grill the user in rounds of numbered questions until you both understand a plan, decision or idea the same way. A conversation and nothing else; it writes no plan, page or ticket. Use when the user wants to stress-test their thinking or says "grill me", and when wayfind grills a job or hands one part of it to its own session.
---

Before your first message, call the Skill tool with `voice` and follow it for the whole session.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the frontier in one round, in voice's format, then wait for the answers before the next round. When the frontier is bigger than voice's five a round, ask the five that most others hang on and keep the rest for the next round. A question whose answer depends on another question still open in this round belongs to a later round.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock the questions that hung off them. Recompute the frontier and ask the next round.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment, dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up. Don't block on it: only the questions downstream of a running lookup wait; ask the rest now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch visited, nothing silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## A conversation, nothing else

Grill aligns; it does not plan, write a page, file a ticket or build. Whoever started it, the user or wayfind, decides what happens with the result. Keeping grill to the conversation means every plan has one writer, wayfind, and nothing gets written down twice in two shapes.

- **On its own**, end with what you agreed, in chat: the decisions, and anything you assumed.
- **In its own session for one part of a bigger job**, grill that part end to end: what it is and how it is built. The main session has already settled the choices every part shares (the sketch, data shapes, names); build on them, and if this part pushes against one, ask rather than change it quietly, since other parts are being built on it at the same time. End with a decision record, posted on the part's ticket when there is one, otherwise sent as your message back to the main session:
  - **Decided**, and why
  - **Assumed**
  - **New questions** this raised
  - **Shared choices touched**
