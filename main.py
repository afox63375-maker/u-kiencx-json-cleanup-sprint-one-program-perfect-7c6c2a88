"""Emit the Node.js JSON-cleanup program as entry.txt.

The embedded program reads a JSON array of records from stdin, keeps the
first record seen for each numeric id, sorts the survivors by id in
ascending numeric order, and writes the resulting JSON array to stdout.
"""

import os

PROGRAM = """// JSON cleanup: first record per id wins, then sort by numeric id.
const fs = require("fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// Keep only the first record for each id; later duplicates are ignored
// even if their data differs. Map keys treat -0 and 0 as one id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric comparison orders negative and large safe-integer ids
// correctly. Records pass through untouched, preserving all fields.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
