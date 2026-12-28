import sys

line = (
    "You taped 'Kevin — eat tomorrow!!' on the leftover noodles like a pet, "
    "then left him three weeks till he grew fur, a smell, and abandonment "
    "issues. I'm not a fridge, I'm Kevin's unpaid foster parent."
)

out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(line + "\n")
