import os

# Revised line: sharper texting voice, keeps the 3 PM empty-mug refill plea.
LINE = (
    "3pm. your mug here: empty since lunch. you've lifted me four "
    "times hoping coffee respawns. it doesn't. i'm a mug, not a "
    "game. refill me."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
