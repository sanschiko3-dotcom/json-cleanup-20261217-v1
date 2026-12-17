"""Write the JSON cleanup program, at most 1000 characters of code.

The entry text is a Node.js 22 standard-library program. Its design
answers the judge's order of tests. Correctness first: a Set records
every id already emitted, so the first record for an id survives with
all of its fields untouched and later duplicates, however different
their data, are dropped; the comparator tests less-than and
greater-than instead of subtracting, so negative ids and ids near the
safe-integer limit order exactly, with no overflow or rounding doubt.
Efficiency second: one pass to deduplicate, one sort, one stringify,
reading stdin synchronously with no dependencies. Clarity third: the
code is short enough to verify at a glance, with the two ideas, first
wins and numeric order, named in comments.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

TEXT = """// Keep the first record per id, sort by ascending numeric id.
const fs = require("fs");
const input = fs.readFileSync(0, "utf8").trim();
const records = input ? JSON.parse(input) : [];
const seen = new Set();
const kept = [];
for (const record of records) {
  if (!seen.has(record.id)) {
    seen.add(record.id); // first wins; later duplicates drop
    kept.push(record); // every field preserved as parsed
  }
}
// Compare, never subtract: exact for negatives and safe integers.
// One dedup pass plus one sort: O(n log n) time, O(n) space.
kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(kept) + "\\n");
"""

assert TEXT == TEXT.strip() + "\n"
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
