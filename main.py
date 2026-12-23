import os

LINE = (
    "3pm. your mug: empty. you've lifted me four times hoping i'd "
    "refilled myself. love the optimism, but refill me before you "
    "try a fifth."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
