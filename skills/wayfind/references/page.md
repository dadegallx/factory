# The page

The page is the job's spec and plan in one place, read by the user and by the agents who build from it. Start from [../assets/page.html](../assets/page.html) and keep its structure.

## What goes on it

Only what is settled. A reader should be able to build from any line without wondering whether it still holds, so open questions, topics and their status live in the issue body or the map file, never here.

- **Goal**: the destination in one line, the one the user agreed.
- **What**: requirements (`R1`, `R2`…) and acceptance examples (`AE1`…) that say which requirements each one covers. An example is a concrete moment someone would recognise ("at 6:01 pm the page says orders reopen tomorrow"), because that is what the builder tests against.
- **How**: the key decisions (`KTD1`…), each with why and who settled it (the user's choice, a research finding, an experiment, your call). The why is what lets a builder tell when a decision has stopped applying.
- **Units**: added once, when the fog is gone (see the build path). Each unit is a card showing its full text, with what it waits on and what it covers. Waits between units go on the card; blocking between tickets stays in the tracker, so the page never names another ticket as a blocker.
- **Out of scope**: what was ruled out, so nobody builds it by accident.

Fog still open when the units are cut goes on the unit that will settle it, as a "Settles during the build" note, so nothing open is left floating.

## How it is kept

- One self-contained HTML file. You are its only writer: topics hand back their results and you fold them in, so the page never holds two versions of a choice.
- Publish it as an artifact where the host can, so one link opens it, and republish to the same link after each change. With no artifact tool, the file itself is what the user opens.
- IDs show as visible text and as anchors (`id="r1"`), and section headings keep these names, because agents find items by searching the source.
- When a decision changes something already on the page, edit the page in the same turn. A stale line here gets built.
- The footer says when and from what the page was composed, so a reader can judge whether it is current.
