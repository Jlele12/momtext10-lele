#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner (u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
Mom just learned to text: Hi (11:02), Hi?? (11:03), Are you dead (11:05), Call me (11:05), call your mother (11:05), smiley face (11:07).
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
