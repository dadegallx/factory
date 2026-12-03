# Does it add up

Run this with a fresh sub-agent that never saw the conversation, because you remember what was meant and will read past what was written. Give it the job folder and ask for pass or fail on each, naming the units and spec lines involved:

1. **Everything is covered.** Every example and "How" line in every spec is covered by a unit, or listed under that spec's Out.
2. **Nothing is invented.** No unit builds behaviour the specs do not state.
3. **No contradictions.** No two specs, and no unit and spec, give two shapes for the same data or two names for one thing. The cover's shared choices win over a spec, and a spec wins over a unit.
4. **The waits are sound.** No loop, every unit that builds on another's output waits on it, and two units that will change the same files wait one on the other.
5. **No wait is invented.** Every wait names the output or the files it is about. One that cannot is removed.
6. **The order matches the waits.** No unit sits in a round before something it waits on.
7. **Nothing is open.** No spec has an `open:` line, and anything still unknown sits on a unit as a "Settles during the build" note.

Fix what is mechanical in `plan.md` (a missing wait, a missing "covers"). You never edit a spec: a contradiction between specs that the cover does not settle goes to the user.
