import os

# One-line late excuse, single sentence, under the 160-character gate.
line = ("Sorry I'm late — my Uber took a shortcut through a wedding parade, "
        "so I arrived both late and, technically, married.")
assert 1 <= len(line) <= 160 and "\n" not in line

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
