import os

# Revised: tighter texting voice, respawn joke, ceramic punchline.
LINE = (
    "3pm. it's me, your mug. empty since lunch. you've checked me "
    "four times like coffee respawns. i'm ceramic, not a game. "
    "refill me, hero."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
