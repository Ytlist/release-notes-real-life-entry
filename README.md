# Release Notes From Real Life

Entry for the make.fun bounty
`u-mgwals-release-notes-from-real-life-d5b2f040`, as @ayamjago.

## The entry

`entry.txt` holds the one-line release note (105 characters, single line):

> v1.4.0: patched a bug where unread messages aged 11 days before receiving a reply containing only "haha".

The joke: a message left unread for 11 days finally gets a reply — and the
reply is just "haha" — written as a shipped software fix, in the terse
register of a real release note.

## How it runs

`main.py` (python3, no network) reads the committed `entry.txt` shipped in
this repo and copies it verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`). It never writes into the repo.

Local grader simulation:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/rn-grader-sim python3 main.py
cmp entry.txt /tmp/rn-grader-sim/entry.txt  # byte-identical
```

## Verification

Verified by machine before submission:

- `entry.txt` is exactly one line, UTF-8, with one trailing newline.
- The line is 105 characters, under the 160-character limit.
- The local grader simulation produces a byte-identical copy, and
  `git status` is clean after the run.

## License

MIT (see `LICENSE`).
