---
name: experiment
description: Answer a question by trying it live instead of reading about it, and report what happened. Use when a question can be settled by running something small (a command, an API call, a dry run, a scratch copy, a free trial) rather than by docs or memory, when docs and reality might disagree, or when wayfind opens an experiment topic. Research reads, experiment runs, prototype shows.
---

# Experiment

An experiment answers a question by running the smallest live try that settles it, then reports exactly what happened. Docs lag behind the product, and an answer from memory is a guess; a ten-minute try is evidence. Reach for it before research whenever the question can be tried: "does the photo export keep the original dates?", "does this formula break on blank cells?", "does the API return results in a stable order?".

## Run it

1. **Write down the question, what result would answer it, and your guess.** Writing the guess first is what makes a surprise visible; without it, any result reads as "what I expected".
2. **Pick the smallest safe try.** A dry run, a scratch copy, a test account, a sandbox, a throwaway folder. Real data, money, and anything that leaves the project (an email, a post, a purchase) need the user's go first, because an experiment is meant to be cheap to throw away and those are not.
3. **Run it and keep what came back.** The exact command or steps, and the output verbatim, not a paraphrase. A result someone else can rerun is worth more than a confident summary.
4. **Stop when it is answered.** One clear result is enough. If the first try is inconclusive, change one thing and try again; after three tries without an answer, stop and report what you saw.

When the try needs nothing from the user, run it in a background agent so the conversation goes on. When it needs them (a sign-in, a click on their device, their real account), say exactly what you need and wait.

## Report

Keep it short, so the session that asked can fold it in without rereading your work:

- **Question** and your guess
- **What I ran**: the command or steps
- **What happened**: the output that matters, verbatim
- **Answer**, and what it does not cover (one version, one account type, one file)

With a tracker, the experiment has its own sub-ticket under the job's issue, so the user can see it ran: open one if the session that asked did not, post the report on it, and move it straight to Done. Without a tracker, the report is your message back to the session that asked, or your reply in chat.
