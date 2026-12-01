# Does it add up

The one moment the whole page is read at once. Topics were settled in separate sessions, each seeing one part, so this is where two parts that quietly disagree get caught. It is a check, never a rewrite.

Run it with a fresh-context sub-agent that never saw the conversation, because you remember what was meant and will read past what was written. Give it the page and ask it to report each check as pass or fail, naming the IDs involved:

1. **Every requirement is covered** by a unit, or is listed out of scope.
2. **Every unit is grounded.** It says which requirements it covers and invents no behaviour the page does not state.
3. **No contradictions.** No unit contradicts a key decision or another unit (two shapes for the same data, two names for one thing). Requirements win on behaviour, key decisions on mechanism; a unit overrides neither.
4. **The waits are sound.** No unit waits on itself through a loop, and every unit that builds on another's output waits on it.
5. **No hidden overlap.** Two units that will change the same files wait one on the other, so builders running side by side never collide.
6. **Nothing is open.** No topic is still running, the fog list is empty, and anything still unknown sits on its unit as a "Settles during the build" note.

Fix what is mechanical in place (a missing "covers", a missing wait). Anything that would choose behaviour or scope goes to the user as a question, and the check runs again on what it touched.
