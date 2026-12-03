import os

LINE = "I tracked one grain onto your pillow and stared; you blamed the wind."

# Gate: the entry must be 1-120 characters of non-whitespace UTF-8 text.
assert 1 <= len(LINE.strip()) <= 120, "line fails the 1-120 char gate"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
