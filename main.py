import os

TEXT = "3pm. your mug here. empty since that meeting that could've been an email. refill me and i'll pretend your spreadsheet makes sense."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
