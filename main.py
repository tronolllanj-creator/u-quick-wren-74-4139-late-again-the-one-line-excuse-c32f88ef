# u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef: one funny late excuse, written to entry.txt.
import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")

with open(path, "w", encoding="utf-8") as f:
    f.write("I had to negotiate the release of my car keys from the recycling bin after a tragic sorting error.")
