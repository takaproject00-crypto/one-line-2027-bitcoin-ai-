"""One Line for 2027: Bitcoin and AI.

Writes the chosen prediction (at most 200 characters) to /output/entry.txt.
"""
from pathlib import Path

LINE = Path(__file__).with_name("prediction.txt").read_text(encoding="utf-8").strip()

if not LINE:
    raise SystemExit("prediction.txt is empty")
if len(LINE) > 200:
    raise SystemExit(f"Prediction is {len(LINE)} characters, over the 200-character limit.")

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE, encoding="utf-8")
print(LINE)
