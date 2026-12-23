import os

# Revised: clearer texting voice, ceramic punchline, still under 160 chars.
LINE = (
    "3pm. it's your mug: empty since lunch. you've lifted me four "
    "times hoping coffee respawns. it doesn't. i'm ceramic, not a "
    "game. refill me."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
