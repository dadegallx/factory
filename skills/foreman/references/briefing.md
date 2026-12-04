# Briefing a thread

A thread knows only what the briefing tells it. It has the code, the tools and the other factory skills, but none of the conversation. Point to things instead of copying them: a copy drifts from its source, and both sides pay to read it twice.

A briefing carries:

- **The destination line**, word for word. It is what the thread's work is judged against.
- **Pointers**: the job's page and the section or file this thread owns, and anything a find-out thread already produced.
- **What is settled**, with the alternative that was turned down, so the thread builds on it and does not survey it again. Add: "If you find evidence that a settled choice cannot work, report it."
- **Limits in the user's own words**: what not to touch, what needs their go.
- **Which skill to load**: `research`, `test-pit`, `prototype`, `shape`, `plan` or `build`.
- **What to send back**: one line and a link. When the work produced something to keep, add a closing record the foreman will put on the issue as written: what exists now and where (a link for anything the user should open, so publish it; a folder path for the rest), what was decided and by whom, and what was dropped. A short answer is its own record, and a build unit has its pull request. The thread does not touch the tracker.

Choices that belong to the user are put to the user by the thread, in the thread, so the answer lands where the work is.

## Example

```text
Destination: a customer can move their own booking to a free slot without writing to the shop.

You own the spec for the reschedule page. Load the spec skill.
Job folder: /mnt/project-files/jobs/self-service-rescheduling/ (read cover.md first; your section is specs/1-reschedule-page.md).
Settled: bookings can be moved up to 24 hours before they start (chosen over "any time"). A booking keeps its id when it moves (test pit result, linked on the cover).
The user said: "don't touch the checkout flow".
When your section is written and the user has made its choices, send me one line and the link to your section.
```
