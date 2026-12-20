"""Writes a single toddler vegetable-negotiation line to /output/entry.txt."""

import os

LINE = "You said 'three more bites,' so I took three bites of one pea. You're welcome."

output_dir = os.environ.get("TODDLER_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(LINE + "\n")
