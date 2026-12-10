"""Write a poetic entry about watering plants to /output/entry.txt."""
from pathlib import Path
Path('/output/entry.txt').parent.mkdir(parents=True, exist_ok=True)
Path('/output/entry.txt').write_text('I watered myself with the last of my condensation, so you get to keep your Saturday.', encoding='utf-8')