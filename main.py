from pathlib import Path

LINE = "I'm late — mistaken for a substitute, I taught volcanoes."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
