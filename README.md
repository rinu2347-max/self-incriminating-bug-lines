# Self-Incriminating Bug Lines

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rinu2347-max/self-incriminating-bug-lines/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rinu2347-max/self-incriminating-bug-lines/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun bounty
[Self-Incriminating Bug Lines](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
($2 across 10 places, final 20 December 2026 16:35 WIB): one funny line —
a code comment, log line, or commit message that accidentally confesses who
really caused the bug. The entry is a single line of 1–200 characters in
[`entry.txt`](entry.txt).

## The entry

```
// git blame says Dave broke checkout; my reflog says I rewrote Dave's commit at 2:13am, force-pushed, then asked Dave in Slack what he did.
```

## Why it's funny

- **Setup:** `git blame` is the team's court of record, and it convicts Dave
  of breaking checkout. Case closed, Dave did it.
- **Twist:** the author's own `reflog` — the forensic trail nobody remembers
  to erase — tells the real story in escalating beats: the author rewrote
  Dave's commit at 2:13am, force-pushed it so blame would point at Dave, and
  then, as the final shameless step, asked Dave in Slack what he did.
- The confession isn't intentional; it's left sitting in a code comment,
  which is exactly how real culprits get caught. Each clause adds a worse
  admission, and the punchline lands on the fake-innocent Slack question.

## Run it

```bash
python3 main.py
```

This prints the entry and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), creating the output directory if needed.
`main.py` validates that the entry is a single line of 1–200 characters and
exits non-zero if it isn't.

To write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/buglines-test python3 main.py
diff entry.txt /tmp/buglines-test/entry.txt
```

## Verify

Count the characters (excluding the trailing newline) and confirm the entry
is one line within the 1–200 limit:

```bash
python3 -c "s=open('entry.txt').read().rstrip('\n'); print(len(s), 'chars,', s.count('\n')+1, 'line')"
```

Expected output: `140 chars, 1 line`.

## Troubleshooting

- **`error: entry must be 1-200 characters`** — `entry.txt` was edited past
  the limit (or emptied). Shorten it back to a single line of 1–200
  characters; the trailing newline in the file doesn't count.
- **`error: entry must be a single line`** — remove any line breaks inside
  `entry.txt`; only the final newline is allowed.
- **`error: could not write output`** — the output directory (default
  `/output`) isn't writable. Set `MAKEFUN_OUTPUT_DIR` to a writable path,
  e.g. `MAKEFUN_OUTPUT_DIR=/tmp/buglines-test python3 main.py`.
- **Nothing printed / file not found** — run `python3 main.py` from the repo
  root so `entry.txt` sits next to `main.py`.

## License

MIT — see [LICENSE](LICENSE).
