# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/muherilobak-web/csv-dedupe-sprint-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/muherilobak-web/csv-dedupe-sprint-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty of the same name. `main.py` (stdlib only)
writes the judged Node program, `main.mjs`, as text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`, mode 0644).
The program text is 713 characters, inside the 1–1000 gate.

Run the wrapper:

```sh
python3 main.py            # writes /output/entry.txt
```

Run the program itself (save the entry text as `main.mjs`):

```sh
node main.mjs              # /input/<id>.in -> /output/<id>.out
```

## How it works

- Scans `/input` and processes every `*.in` file, so any `<id>` (or
  several at once) works; non-`.in` files are ignored.
- One pass per file: read whole, split on `\n`, keep a line only the
  first time a `Set` sees it (O(1) lookup, single `add` per line —
  the set's size grows only for a new line), join once, write once.
- Rows compare as exact whole lines: no CSV field parsing, so quoted
  commas need no special handling and spacing/case differences count
  as different rows.
- The header is the first line into the set, so it prints exactly
  once, unchanged — a data row identical to the header is dropped.
- One trailing empty line is ignored; blank interior lines are
  ordinary rows and dedupe like any other. CRLF endings ride along
  inside each line and are preserved. An empty input yields an empty
  output; every non-empty output line ends with a newline.

## Verification (local, Node v24)

Extracted the program from the generated `entry.txt` and ran it
(paths pointed at a sandbox dir) on: scattered duplicates,
header-only, trailing empty line, duplicated interior blank lines,
header repeated as data, missing final newline, empty file,
spacing/case variants, quoted-comma rows, CRLF input — all passed.

Benchmark, 1,000,000 rows drawn from 50,000 unique rows: **0.67–1.56 s**
across runs end to end (50,001 output lines). A naive `array.includes` version
needed 21.4 s for just 50,000 rows where this program needed
0.11 s (~190x faster at that size; the gap grows quadratically).

## License

MIT — see `LICENSE`.
