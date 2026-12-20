"""Writes a single toddler bedtime-negotiation line to /output/entry.txt."""

import os

LINE = "I closed one eye. That's half bedtime, and I'll do the other half after breakfast."

output_dir = os.environ.get("TODDLER_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(LINE + "\n")
