from pathlib import Path

LINE = "I'm late — a stranger handed me a baby, I brought my plus-one."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
