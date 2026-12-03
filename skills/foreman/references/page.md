# The job page

A job with more than one thread gets one page, so the user sees the whole job in one place. The page is stitched from small files, each with one writer, so nobody rewrites anybody's text and two threads can never overwrite each other.

## The job folder

One folder per job in the project's shared files:

```text
jobs/<job-name>/
  cover.md          you write this, once, and update it when a shared choice changes
  specs/
    1-<part>.md     written only by that part's spec thread
    2-<part>.md
  plan.md           written only by the plan thread: the units
  page.html         built by the script, never edited by hand
```

Start `cover.md` from [../assets/cover.md](../assets/cover.md). The spec files and the plan have their templates in the `foreman-scope` and `foreman-slice` skills.

## Building and publishing

Run [../scripts/build_page.py](../scripts/build_page.py) on the job folder whenever a file in the folder changed, then publish `page.html` as an artifact, always to the same link. Put that link on the job's issue once. Each sub-issue links to its own section of the page (`<link>#<file name without .md>`).

The tracker holds state and links only. The destination, the choices and the plan each live in one file in the folder, and everything else points there.
