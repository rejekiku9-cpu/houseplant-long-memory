from pathlib import Path

note = "I watered myself with the last of my condensation, so you get to keep your Saturday."

Path("/output/entry.txt").write_text(note, encoding="utf-8")
print(note)
