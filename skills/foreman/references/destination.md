# Agreeing the destination

This agrees what should exist and where its edges are, before anyone decides how to build it. It ends with a brief the user said go on.

## How much to ask

Read the ask and look up what you can (a short lookup of your own, or a find-out thread when it needs the code) before deciding. Then ask only for the gaps really there. A concrete, well-framed ask may earn no question at all.

- **Is the need real?** The ask says someone wants this but shows nothing they already do about it. Ask for the most concrete thing someone has done: time spent, a workaround built.
- **Who is it for?** The beneficiary is too vague to design for without inventing them. Ask for one specific person and what changes for them.
- **What happens today?** Nothing says what people do now when the problem comes up. Ask for the current workaround and what it costs.
- **Is the solution the point?** The ask names a solution as the thing to build. Ask what the smallest version that still delivers the value would look like. A reschedule page may turn out to be a "reply to change" line in an email.

Put the gaps you found to the user through `grilling`, in `plainspeak`'s format. Questions about how it will be built wait for the spec thread.

A choice the user made after seeing the alternative is settled: build on it and never ask it again. A choice the user only asserted gets one challenge, here, and then stands.

When the ask holds several outcomes that would each be worth having alone, name them and ask which one this job is. The others are noted in the brief as later, not planned now.

## When it goes to a thread

The chat is the place for it unless one of these holds:

- good questions cannot be asked without reading the code or the data;
- it will take many rounds, which fills your context and blocks the chat for the user's other jobs;
- the job has several parts that each need their own "what"; those are settled side by side inside their `shape` threads.

Then agree only the job's destination and how much it is worth in chat, and hand the rest over.

## The brief

The labels are for chat, where the user checks each part. The issue is written differently (below).

```markdown
**Destination:** <one line: what will be true when this is done>
**In:** <what this job covers>
**Out:** <what it does not, and what is left for later>
**Assumed:** <what you decided without asking; the user can overturn any of it>
```

## The job's issue

Prose, without the brief's labels: a reader of the tracker wants the job, not a form. Three parts:

- **A sentence or two on what will be true when it is done.**
- **One line pointing to where the detail lives**: the page once it exists; before that, the spec or the brief, by path if it has no link yet.
- **Fog**: what nobody knows yet, each item with the fact that makes it a real problem. A bare "auth TBD" tells the reader nothing; why it is hard does. Fog is not what you assumed: the brief's assumptions are decided, Fog is what is still open.

Attach every source the job leans on as a named link (the brief, the repo, a prototype, the page once it is published), so the issue is the way into all of it.

```markdown
A customer moves their own booking to a free slot without writing to the shop, and the shop stops spending its mornings on reschedule emails.

The spec is on the attached job page.

## Fog

- Whether the booking system lets an outside app move a booking. Its API docs only show creating and cancelling.
- What happens to a deposit when a booking moves to a cheaper slot. The shop has no written rule, and staff decide case by case.
- Who gets told when a slot moves. Some bookings are made by an assistant on someone else's behalf.
```
