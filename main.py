import os

LINE = "3:00 PM. it's your mug. empty since lunch, and you've peered in 4x like coffee respawns. i'm ceramic, not a loot drop. refill me."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
